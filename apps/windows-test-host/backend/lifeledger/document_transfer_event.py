"""Authenticated v2 document metadata, payload and block-transfer envelopes."""

from __future__ import annotations

import base64
import binascii
import hashlib
import json
import re
import uuid
from typing import Any

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PrivateKey,
    Ed25519PublicKey,
)

DOMAIN = b"LifeLedger synthetic document transfer v2\x00"
KIND = "lifeledger.document.v2"
CHUNK_KIND = "lifeledger.document.chunk.v2"
MISSING_KIND = "lifeledger.document.missing.v2"
KEY = re.compile(r"^[0-9a-f]{64}$")
SIGNATURE = re.compile(r"^[0-9a-f]{128}$")
DIGEST = re.compile(r"^[0-9a-f]{64}$")
RAW_CHUNK_BYTES = 512 * 1024
MAX_SERIALIZED_EVENT_BYTES = 1024 * 1024
MAX_CHUNK_COUNT = 256
COMMON_FIELDS = {
    "version", "kind", "event_id", "device_id", "device_epoch",
    "document_id", "document_version", "patient_id", "resource", "object_id",
    "size", "sha256", "content_status", "source_limit_bytes", "synthetic",
}
CONTENT_FIELDS = {"transfer_key", "ciphertext", "chunk_manifest"}
OPTIONAL_FIELDS = {"created_at", "request_id", "recipient_device_id"}
CHUNK_FIELDS = {
    "version", "kind", "event_id", "device_id", "device_epoch",
    "document_id", "document_version", "transfer_id", "chunk_index",
    "chunk_count", "chunk_bytes", "chunk_sha256", "total_size",
    "document_sha256", "ciphertext", "created_at", "synthetic",
}
CHUNK_OPTIONAL_FIELDS = {"request_id", "recipient_device_id"}
MISSING_FIELDS = {
    "version", "kind", "request_id", "requester_device_id",
    "requester_device_epoch", "source_device_id", "source_device_epoch",
    "document_id", "document_version", "transfer_id", "size", "sha256",
    "chunk_count", "missing_chunks", "requester_limit_bytes", "created_at",
    "synthetic",
}


def _uuid(value: Any) -> bool:
    try:
        parsed = uuid.UUID(value)
    except (ValueError, TypeError, AttributeError):
        return False
    return parsed.version in (4, 5) and str(parsed) == value


def canonical_event(event: Any) -> bytes:
    if (
        not isinstance(event, dict)
        or not set(event).issuperset(COMMON_FIELDS)
        or not set(event).issubset(COMMON_FIELDS | CONTENT_FIELDS | OPTIONAL_FIELDS)
    ):
        raise ValueError("invalid document event")
    if (
        event["version"] != 2
        or event["kind"] != KIND
        or event["synthetic"] is not True
        or event["content_status"] not in {
            "complete", "size_limited", "chunked"
        }
    ):
        raise ValueError("unsupported document event")
    if not all(
        _uuid(event[name])
        for name in (
            "event_id", "device_epoch", "document_id", "document_version",
            "patient_id", "object_id",
        )
    ):
        raise ValueError("invalid document identifier")
    if (
        not isinstance(event["device_id"], str)
        or not KEY.fullmatch(event["device_id"])
    ):
        raise ValueError("invalid device id")
    if (
        type(event["size"]) is not int
        or not 0 < event["size"] <= 100 * 1024 * 1024
        or type(event["source_limit_bytes"]) is not int
        or not 0 < event["source_limit_bytes"] <= 100 * 1024 * 1024
        or not isinstance(event["sha256"], str)
        or not DIGEST.fullmatch(event["sha256"])
    ):
        raise ValueError("invalid document metadata")
    resource = event["resource"]
    if (
        not isinstance(resource, dict)
        or resource.get("resourceType") != "DocumentReference"
        or resource.get("id") != event["document_id"]
        or resource.get("subject") != {"reference": f"Patient/{event['patient_id']}"}
        or not isinstance(resource.get("content"), list)
        or resource.get("extension") != [
            {"url": "urn:lifeledger:synthetic-data", "valueBoolean": True}
        ]
    ):
        raise ValueError("invalid document reference")
    attachment = (
        resource["content"][0].get("attachment")
        if len(resource["content"]) == 1
        else None
    )
    if (
        not isinstance(attachment, dict)
        or "data" in attachment
        or "url" in attachment
        or attachment.get("size") != event["size"]
        or not isinstance(attachment.get("title"), str)
        or not attachment["title"]
        or attachment.get("hash") is None
        or resource.get("status") != "current"
        or attachment.get("contentType")
        not in ("text/plain", "application/pdf", "image/png")
    ):
        raise ValueError("invalid document attachment")
    created_at = event.get("created_at")
    if created_at is not None and (
        not isinstance(created_at, str) or len(created_at) > 64
    ):
        raise ValueError("invalid document timestamp")
    request_id = event.get("request_id")
    recipient_device_id = event.get("recipient_device_id")
    if (request_id is None) != (recipient_device_id is None):
        raise ValueError("invalid backfill recipient binding")
    if request_id is not None and (
        not _uuid(request_id)
        or not isinstance(recipient_device_id, str)
        or not KEY.fullmatch(recipient_device_id)
    ):
        raise ValueError("invalid backfill recipient binding")
    try:
        if base64.b64decode(
            attachment["hash"], validate=True
        ) != bytes.fromhex(event["sha256"]):
            raise ValueError("document hash mismatch")
    except (ValueError, TypeError, binascii.Error) as exc:
        raise ValueError("invalid document hash") from exc

    if event["content_status"] == "size_limited":
        if CONTENT_FIELDS.intersection(event):
            raise ValueError("size-limited event contains content")
        if event["size"] <= event["source_limit_bytes"]:
            raise ValueError("size-limited event is within the limit")
    elif event["content_status"] == "complete":
        if event["size"] > event["source_limit_bytes"]:
            raise ValueError("complete event exceeds source limit")
        if "chunk_manifest" in event:
            raise ValueError("complete event contains chunk manifest")
        try:
            key = base64.b64decode(event["transfer_key"], validate=True)
            ciphertext = base64.b64decode(event["ciphertext"], validate=True)
        except (KeyError, ValueError, TypeError, binascii.Error) as exc:
            raise ValueError("invalid document encoding") from exc
        if len(key) != 32 or len(ciphertext) != event["size"] + 61:
            raise ValueError("invalid encrypted document")
    else:
        if event["size"] > event["source_limit_bytes"]:
            raise ValueError("chunked event exceeds source limit")
        if "ciphertext" in event:
            raise ValueError("chunked event contains inline content")
        try:
            key = base64.b64decode(event["transfer_key"], validate=True)
        except (KeyError, ValueError, TypeError, binascii.Error) as exc:
            raise ValueError("invalid document encoding") from exc
        if len(key) != 32:
            raise ValueError("invalid encrypted document")
        manifest = event.get("chunk_manifest")
        if not isinstance(manifest, dict) or set(manifest) != {
            "transfer_id", "chunk_count", "total_size", "sha256",
            "ciphertext_size", "chunk_bytes", "compression",
        }:
            raise ValueError("invalid chunk manifest")
        if (
            not _uuid(manifest["transfer_id"])
            or manifest["transfer_id"] != event["object_id"]
            or type(manifest["chunk_count"]) is not int
            or not 0 < manifest["chunk_count"] <= MAX_CHUNK_COUNT
            or manifest["total_size"] != event["size"]
            or manifest["sha256"] != event["sha256"]
            or manifest["ciphertext_size"] != event["size"] + 61
            or manifest["chunk_bytes"] != RAW_CHUNK_BYTES
            or manifest["compression"] != "none"
            or manifest["chunk_count"]
            != (manifest["ciphertext_size"] + RAW_CHUNK_BYTES - 1)
            // RAW_CHUNK_BYTES
        ):
            raise ValueError("invalid chunk manifest")
    return json.dumps(
        event,
        ensure_ascii=True,
        sort_keys=True,
        separators=(",", ":"),
        allow_nan=False,
    ).encode("ascii")


def public_id(private_key: Ed25519PrivateKey) -> str:
    return private_key.public_key().public_bytes(
        serialization.Encoding.Raw, serialization.PublicFormat.Raw
    ).hex()


def sign(event: dict[str, Any], private_key: Ed25519PrivateKey) -> dict[str, Any]:
    if event.get("device_id") != public_id(private_key):
        raise ValueError("device key mismatch")
    canonical = canonical_event(event)
    envelope = {
        "event": json.loads(canonical),
        "signature": private_key.sign(DOMAIN + canonical).hex(),
    }
    if event["content_status"] == "chunked":
        check_serialized_size(envelope)
    return envelope


def verify(envelope: Any) -> dict[str, Any]:
    if not isinstance(envelope, dict) or set(envelope) != {"event", "signature"}:
        raise ValueError("invalid document envelope")
    signature = envelope["signature"]
    if not isinstance(signature, str) or not SIGNATURE.fullmatch(signature):
        raise ValueError("invalid signature")
    canonical = canonical_event(envelope["event"])
    try:
        Ed25519PublicKey.from_public_bytes(
            bytes.fromhex(envelope["event"]["device_id"])
        ).verify(bytes.fromhex(signature), DOMAIN + canonical)
    except InvalidSignature as exc:
        raise ValueError("invalid document signature") from exc
    if envelope["event"]["content_status"] == "chunked":
        check_serialized_size(envelope)
    return envelope["event"]


def serialized_envelope(envelope: dict[str, Any]) -> bytes:
    """Return the actual compact JSON bytes published to Marmot."""
    return json.dumps(
        envelope, ensure_ascii=True, sort_keys=True, separators=(",", ":"),
        allow_nan=False,
    ).encode("utf-8")


def check_serialized_size(envelope: dict[str, Any]) -> bytes:
    encoded = serialized_envelope(envelope)
    if len(encoded) > MAX_SERIALIZED_EVENT_BYTES:
        raise ValueError("document_event_exceeds_serialized_limit")
    return encoded


def _canonical_chunk(event: Any) -> bytes:
    if (
        not isinstance(event, dict)
        or not set(event).issuperset(CHUNK_FIELDS)
        or not set(event).issubset(CHUNK_FIELDS | CHUNK_OPTIONAL_FIELDS)
    ):
        raise ValueError("invalid document chunk")
    if (
        event["version"] != 2
        or event["kind"] != CHUNK_KIND
        or event["synthetic"] is not True
    ):
        raise ValueError("unsupported document chunk")
    if not all(
        _uuid(event[name])
        for name in (
            "event_id", "device_epoch", "document_id",
            "document_version", "transfer_id",
        )
    ):
        raise ValueError("invalid document chunk identifier")
    if (
        not isinstance(event["device_id"], str)
        or not KEY.fullmatch(event["device_id"])
        or type(event["chunk_index"]) is not int
        or type(event["chunk_count"]) is not int
        or not 0 <= event["chunk_index"] < event["chunk_count"]
        or not 0 < event["chunk_count"] <= MAX_CHUNK_COUNT
        or type(event["chunk_bytes"]) is not int
        or not 0 < event["chunk_bytes"] <= RAW_CHUNK_BYTES
        or type(event["total_size"]) is not int
        or not 0 < event["total_size"] <= 100 * 1024 * 1024
        or not isinstance(event["chunk_sha256"], str)
        or not DIGEST.fullmatch(event["chunk_sha256"])
        or not isinstance(event["document_sha256"], str)
        or not DIGEST.fullmatch(event["document_sha256"])
        or not isinstance(event["created_at"], str)
        or len(event["created_at"]) > 64
    ):
        raise ValueError("invalid document chunk fields")
    request_id = event.get("request_id")
    recipient_device_id = event.get("recipient_device_id")
    if (request_id is None) != (recipient_device_id is None):
        raise ValueError("invalid chunk recipient binding")
    if request_id is not None and (
        not _uuid(request_id)
        or not isinstance(recipient_device_id, str)
        or not KEY.fullmatch(recipient_device_id)
    ):
        raise ValueError("invalid chunk recipient binding")
    try:
        ciphertext = base64.b64decode(event["ciphertext"], validate=True)
    except (ValueError, TypeError, binascii.Error) as exc:
        raise ValueError("invalid document chunk encoding") from exc
    if (
        len(ciphertext) != event["chunk_bytes"]
        or hashlib.sha256(ciphertext).hexdigest() != event["chunk_sha256"]
    ):
        raise ValueError("invalid document chunk content")
    encoded = json.dumps(
        event, ensure_ascii=True, sort_keys=True, separators=(",", ":"),
        allow_nan=False,
    ).encode("ascii")
    if len(encoded) > MAX_SERIALIZED_EVENT_BYTES:
        raise ValueError("document_chunk_too_large")
    return encoded


def sign_chunk(
    event: dict[str, Any], private_key: Ed25519PrivateKey
) -> dict[str, Any]:
    if event.get("device_id") != public_id(private_key):
        raise ValueError("device key mismatch")
    canonical = _canonical_chunk(event)
    return {
        "event": json.loads(canonical),
        "signature": private_key.sign(DOMAIN + canonical).hex(),
    }


def verify_chunk(envelope: Any) -> dict[str, Any]:
    if not isinstance(envelope, dict) or set(envelope) != {"event", "signature"}:
        raise ValueError("invalid document chunk envelope")
    signature = envelope["signature"]
    if not isinstance(signature, str) or not SIGNATURE.fullmatch(signature):
        raise ValueError("invalid document chunk signature")
    canonical = _canonical_chunk(envelope["event"])
    try:
        Ed25519PublicKey.from_public_bytes(
            bytes.fromhex(envelope["event"]["device_id"])
        ).verify(bytes.fromhex(signature), DOMAIN + canonical)
    except InvalidSignature as exc:
        raise ValueError("invalid document chunk signature") from exc
    check_serialized_size(envelope)
    return envelope["event"]


def _canonical_missing(event: Any) -> bytes:
    if not isinstance(event, dict) or set(event) != MISSING_FIELDS:
        raise ValueError("invalid missing-chunk request")
    if (
        event["version"] != 2
        or event["kind"] != MISSING_KIND
        or event["synthetic"] is not True
    ):
        raise ValueError("unsupported missing-chunk request")
    if not all(
        _uuid(event[name])
        for name in (
            "request_id", "requester_device_epoch", "source_device_epoch",
            "document_id", "document_version", "transfer_id",
        )
    ):
        raise ValueError("invalid missing-chunk request identifier")
    missing = event["missing_chunks"]
    if (
        not isinstance(event["requester_device_id"], str)
        or not KEY.fullmatch(event["requester_device_id"])
        or not isinstance(event["source_device_id"], str)
        or not KEY.fullmatch(event["source_device_id"])
        or type(event["size"]) is not int
        or not 0 < event["size"] <= 100 * 1024 * 1024
        or type(event["requester_limit_bytes"]) is not int
        or not 0 < event["requester_limit_bytes"] <= 100 * 1024 * 1024
        or type(event["chunk_count"]) is not int
        or not 0 < event["chunk_count"] <= MAX_CHUNK_COUNT
        or not isinstance(event["sha256"], str)
        or not DIGEST.fullmatch(event["sha256"])
        or not isinstance(missing, list)
        or not missing
        or len(missing) > MAX_CHUNK_COUNT
        or any(type(index) is not int for index in missing)
        or missing != sorted(set(missing))
        or missing[-1] >= event["chunk_count"]
        or missing[0] < 0
        or not isinstance(event["created_at"], str)
        or len(event["created_at"]) > 64
    ):
        raise ValueError("invalid missing-chunk request fields")
    return json.dumps(
        event, ensure_ascii=True, sort_keys=True, separators=(",", ":"),
        allow_nan=False,
    ).encode("ascii")


def sign_missing(
    event: dict[str, Any], private_key: Ed25519PrivateKey
) -> dict[str, Any]:
    if event.get("requester_device_id") != public_id(private_key):
        raise ValueError("requester key mismatch")
    canonical = _canonical_missing(event)
    return {
        "event": json.loads(canonical),
        "signature": private_key.sign(DOMAIN + canonical).hex(),
    }


def verify_missing(envelope: Any) -> dict[str, Any]:
    if not isinstance(envelope, dict) or set(envelope) != {"event", "signature"}:
        raise ValueError("invalid missing-chunk envelope")
    signature = envelope["signature"]
    if not isinstance(signature, str) or not SIGNATURE.fullmatch(signature):
        raise ValueError("invalid missing-chunk signature")
    canonical = _canonical_missing(envelope["event"])
    try:
        Ed25519PublicKey.from_public_bytes(
            bytes.fromhex(envelope["event"]["requester_device_id"])
        ).verify(bytes.fromhex(signature), DOMAIN + canonical)
    except InvalidSignature as exc:
        raise ValueError("invalid missing-chunk signature") from exc
    return envelope["event"]
