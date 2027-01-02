"""Authorized, signed v2 requests for a missing document payload."""

from __future__ import annotations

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

DOMAIN = b"LifeLedger synthetic document request v2\x00"
KIND = "lifeledger.document.request.v2"
KEY = re.compile(r"^[0-9a-f]{64}$")
SIGNATURE = re.compile(r"^[0-9a-f]{128}$")
DIGEST = re.compile(r"^[0-9a-f]{64}$")
FIELDS = {
    "version", "kind", "request_id", "requester_device_id",
    "requester_device_epoch", "source_device_id", "source_device_epoch",
    "document_id", "document_version", "object_id", "size", "sha256",
    "requester_limit_bytes", "created_at", "synthetic",
}


def _uuid(value: Any) -> bool:
    try:
        parsed = uuid.UUID(value)
    except (ValueError, TypeError, AttributeError):
        return False
    return parsed.version in (4, 5) and str(parsed) == value


def canonical_event(event: Any) -> bytes:
    if not isinstance(event, dict) or set(event) != FIELDS:
        raise ValueError("invalid document request")
    if (
        event["version"] != 2
        or event["kind"] != KIND
        or event["synthetic"] is not True
    ):
        raise ValueError("unsupported document request")
    if not all(
        _uuid(event[name])
        for name in (
            "request_id", "requester_device_epoch", "source_device_epoch",
            "document_id", "document_version", "object_id",
        )
    ):
        raise ValueError("invalid document request identifier")
    if (
        not isinstance(event["requester_device_id"], str)
        or not KEY.fullmatch(event["requester_device_id"])
        or not isinstance(event["source_device_id"], str)
        or not KEY.fullmatch(event["source_device_id"])
        or type(event["size"]) is not int
        or not 0 < event["size"] <= 100 * 1024 * 1024
        or type(event["requester_limit_bytes"]) is not int
        or not 0 < event["requester_limit_bytes"] <= 100 * 1024 * 1024
        or not isinstance(event["sha256"], str)
        or not DIGEST.fullmatch(event["sha256"])
        or not isinstance(event["created_at"], str)
        or len(event["created_at"]) > 64
    ):
        raise ValueError("invalid document request fields")
    return json.dumps(
        event,
        ensure_ascii=True,
        sort_keys=True,
        separators=(",", ":"),
        allow_nan=False,
    ).encode("ascii")


def sign(event: dict[str, Any], private_key: Ed25519PrivateKey) -> dict[str, Any]:
    public = private_key.public_key().public_bytes(
        serialization.Encoding.Raw, serialization.PublicFormat.Raw
    ).hex()
    if event.get("requester_device_id") != public:
        raise ValueError("requester key mismatch")
    encoded = canonical_event(event)
    return {
        "event": json.loads(encoded),
        "signature": private_key.sign(DOMAIN + encoded).hex(),
    }


def verify(envelope: Any) -> dict[str, Any]:
    if not isinstance(envelope, dict) or set(envelope) != {"event", "signature"}:
        raise ValueError("invalid document request envelope")
    signature = envelope["signature"]
    if not isinstance(signature, str) or not SIGNATURE.fullmatch(signature):
        raise ValueError("invalid document request signature")
    encoded = canonical_event(envelope["event"])
    try:
        Ed25519PublicKey.from_public_bytes(
            bytes.fromhex(envelope["event"]["requester_device_id"])
        ).verify(bytes.fromhex(signature), DOMAIN + encoded)
    except InvalidSignature as exc:
        raise ValueError("invalid document request signature") from exc
    return envelope["event"]
