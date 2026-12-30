#!/usr/bin/env python3
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
import urllib.request
import xml.etree.ElementTree as ElementTree
from pathlib import Path

from preflight import PreflightError, load_toolchain


ROOT = Path(__file__).resolve().parents[1]
IDENTITY_MANIFEST = ROOT / "docs/testing/identity-regression-manifest.json"
NOSTR_MANIFEST = ROOT / "docs/testing/nostr-lifecycle-regression-manifest.json"

SQLCIPHER_SMOKE = r"""
import sqlite3
import tempfile
from pathlib import Path

from lifeledger.sqlcipher_driver import sqlite as dbapi2

standard_connection = sqlite3.connect(":memory:")
try:
    assert standard_connection.execute("SELECT sqlite_version()").fetchone()[0]
finally:
    standard_connection.close()

key = "x'1010101010101010101010101010101010101010101010101010101010101010'"
wrong_key = "x'2020202020202020202020202020202020202020202020202020202020202020'"
with tempfile.TemporaryDirectory() as directory:
    database = Path(directory) / "probe.db"
    connection = dbapi2.connect(database)
    connection.execute(f"PRAGMA key = \"{key}\"")
    assert connection.execute("PRAGMA cipher_version").fetchone()[0] == "4.17.0 community"
    assert connection.execute("PRAGMA cipher_provider").fetchone()[0] == "openssl"
    assert connection.execute("PRAGMA cipher_provider_version").fetchone()[0].startswith("OpenSSL 3.0.13")
    connection.execute("CREATE TABLE probe(value TEXT)")
    connection.execute("INSERT INTO probe VALUES ('synthetic')")
    connection.commit()
    connection.close()

    for candidate in (None, wrong_key):
        rejected = dbapi2.connect(database)
        try:
            if candidate:
                rejected.execute(f"PRAGMA key = \"{candidate}\"")
            rejected.execute("SELECT value FROM probe").fetchone()
        except dbapi2.DatabaseError:
            pass
        else:
            raise AssertionError("Die Datenbank war mit fehlendem oder falschem Schlüssel lesbar.")
        finally:
            rejected.close()
print("SQLCIPHER: PASS (SQLite, Version, Provider, Verschlüsselung und Falschschlüssel)")
"""


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def verify_archive(archive: Path, expected_sha256: str) -> None:
    if not archive.is_file():
        raise PreflightError(f"Legacy-Quellarchiv fehlt: {archive}", 20)
    actual = sha256(archive)
    if actual != expected_sha256:
        raise PreflightError(
            "Legacy-Quellarchiv verletzt den gepinnten SHA-256-Wert "
            f"(erwartet {expected_sha256}, gefunden {actual}).",
            21,
        )


def fetch_archive(destination: Path, url: str, expected_sha256: str) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.exists():
        verify_archive(destination, expected_sha256)
        print(f"Legacy-Archiv wiederverwendet: {destination}")
        return
    temporary = destination.with_suffix(destination.suffix + ".part")
    try:
        urllib.request.urlretrieve(url, temporary)
        verify_archive(temporary, expected_sha256)
        temporary.replace(destination)
    finally:
        temporary.unlink(missing_ok=True)


def extract_archive(archive: Path, source: Path, expected_sha256: str) -> Path:
    verify_archive(archive, expected_sha256)
    if source.exists():
        shutil.rmtree(source)
    source.mkdir(parents=True)
    with tarfile.open(archive, "r:gz") as stream:
        stream.extractall(source, filter="data")
    roots = [entry for entry in source.iterdir() if entry.is_dir()]
    if len(roots) != 1:
        raise PreflightError("Legacy-Archiv besitzt ein unerwartetes Layout.", 21)
    return roots[0]


def run(command: list[str], cwd: Path, label: str, env: dict[str, str] | None = None) -> None:
    print(f"\n==> {label}", flush=True)
    subprocess.run(command, cwd=cwd, env=env, check=True)


def venv_python(venv: Path) -> Path:
    if sys.platform == "win32":
        return venv / "Scripts" / "python.exe"
    return venv / "bin" / "python"


def sanitized_environment() -> dict[str, str]:
    environment = os.environ.copy()
    environment.pop("VIRTUAL_ENV", None)
    for variable in tuple(environment):
        if variable.startswith(("PYTHON", "PIP_")):
            environment.pop(variable, None)
    return environment


def junit_summary(path: Path) -> dict[str, float | int]:
    root = ElementTree.parse(path).getroot()
    suites = [root] if root.tag == "testsuite" else list(root.iter("testsuite"))

    def total(attribute: str) -> float:
        return sum(float(suite.attrib.get(attribute, 0)) for suite in suites)

    return {
        "tests": int(total("tests")),
        "failures": int(total("failures")),
        "errors": int(total("errors")),
        "skipped": int(total("skipped")),
        "duration_seconds": round(total("time"), 3),
    }


def load_identity_manifest(path: Path = IDENTITY_MANIFEST) -> dict:
    manifest = json.loads(path.read_text(encoding="utf-8"))
    cases = manifest.get("cases", [])
    ids = [case.get("id") for case in cases]
    expected = {
        "AUTH-001", "AUTH-002", "AUTH-003", "AUTH-004",
        "PASSKEY-001", "PASSKEY-002", "PASSKEY-003",
        "TOTP-001", "TOTP-002", "TOTP-003",
        "DPAPI-001", "DPAPI-002", "DPAPI-003",
        "HELLO-001", "HELLO-002", "REC-001", "REC-002",
    }
    if set(ids) != expected or len(ids) != len(expected):
        raise PreflightError(
            "Identity-Matrix enthält nicht genau die verbindlichen Test-IDs.", 11
        )
    return manifest


def load_nostr_manifest(path: Path = NOSTR_MANIFEST) -> dict:
    manifest = json.loads(path.read_text(encoding="utf-8"))
    cases = manifest.get("cases", [])
    expected = {
        *(f"SYNC-{number:03d}" for number in range(1, 9)),
        *(f"DEV-{number:03d}" for number in range(1, 9)),
    }
    ids = [case.get("id") for case in cases]
    if set(ids) != expected or len(ids) != len(expected):
        raise PreflightError(
            "Nostr-/Lifecycle-Matrix enthält nicht genau die verbindlichen Test-IDs.",
            11,
        )
    return manifest


def nostr_matrix_report(
    manifest: dict, junit_path: Path, platform: str, legacy_commit: str
) -> dict:
    root = ElementTree.parse(junit_path).getroot()
    testcases = list(root.iter("testcase"))
    cases = []
    for definition in manifest["cases"]:
        matches = [
            testcase
            for testcase in testcases
            if any(
                re.search(
                    pattern,
                    f"{testcase.attrib.get('classname', '')}."
                    f"{testcase.attrib.get('name', '')}",
                )
                for pattern in definition.get("test_patterns", [])
            )
        ]
        failed = sum(
            testcase.find("failure") is not None
            or testcase.find("error") is not None
            for testcase in matches
        )
        skipped = sum(testcase.find("skipped") is not None for testcase in matches)
        if failed:
            status = "FAIL"
        elif skipped:
            status = "SKIP"
        elif matches:
            status = definition.get("observed_status", "PASS")
        else:
            status = "NOT_RUN"
        cases.append(
            {
                **{key: value for key, value in definition.items() if key != "test_patterns"},
                "status": status,
                "platform": platform,
                "matched_tests": len(matches),
                "failed_tests": failed,
                "skipped_tests": skipped,
            }
        )
    repository = os.environ.get("GITHUB_REPOSITORY")
    run_id = os.environ.get("GITHUB_RUN_ID")
    run_url = None
    if repository and run_id:
        server = os.environ.get("GITHUB_SERVER_URL", "https://github.com")
        run_url = f"{server}/{repository}/actions/runs/{run_id}"
    return {
        "schema_version": 1,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "legacy_commit": legacy_commit,
        "repository_commit": os.environ.get("GITHUB_SHA", "LOCAL"),
        "platform": platform,
        "workflow_run_url": run_url,
        "cases": cases,
    }


def identity_matrix_report(
    manifest: dict, junit_path: Path, platform: str, legacy_commit: str
) -> dict:
    root = ElementTree.parse(junit_path).getroot()
    testcases = list(root.iter("testcase"))
    cases = []
    for definition in manifest["cases"]:
        matches = [
            testcase
            for testcase in testcases
            if any(
                re.search(
                    pattern,
                    f"{testcase.attrib.get('classname', '')}."
                    f"{testcase.attrib.get('name', '')}",
                )
                for pattern in definition.get("test_patterns", [])
            )
        ]
        status = definition.get("forced_status")
        passed = 0
        skipped = 0
        if status is None:
            passed = sum(
                testcase.find("skipped") is None
                and testcase.find("failure") is None
                and testcase.find("error") is None
                for testcase in matches
            )
            failed = sum(
                testcase.find("failure") is not None
                or testcase.find("error") is not None
                for testcase in matches
            )
            skipped = sum(testcase.find("skipped") is not None for testcase in matches)
            if failed:
                status = "FAIL"
            elif skipped:
                status = "SKIP"
            elif passed:
                status = "PASS"
            else:
                status = "NOT_RUN"
        cases.append(
            {
                **{key: value for key, value in definition.items() if key not in {
                    "test_patterns"
                }},
                "status": status,
                "platform": platform,
                "matched_tests": len(matches),
                "passed_tests": passed,
                "skipped_tests": skipped,
            }
        )

    repository = os.environ.get("GITHUB_REPOSITORY")
    run_id = os.environ.get("GITHUB_RUN_ID")
    run_url = None
    if repository and run_id:
        server = os.environ.get("GITHUB_SERVER_URL", "https://github.com")
        run_url = f"{server}/{repository}/actions/runs/{run_id}"
    return {
        "schema_version": 1,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "legacy_commit": legacy_commit,
        "repository_commit": os.environ.get("GITHUB_SHA", "LOCAL"),
        "platform": platform,
        "workflow_run_url": run_url,
        "cases": cases,
    }


def create_environment(venv: Path, env: dict[str, str]) -> Path:
    python = venv_python(venv)
    arguments = [sys.executable, "-m", "venv"]
    if python.exists():
        arguments.append("--clear")
    arguments.append(str(venv))
    run(arguments, ROOT, "Saubere virtuelle Umgebung", env)
    return python


def isolated_environment(python: Path, venv: Path) -> dict[str, str]:
    environment = sanitized_environment()
    scripts = venv / ("Scripts" if sys.platform == "win32" else "bin")
    environment["VIRTUAL_ENV"] = str(venv)
    environment["PATH"] = str(scripts) + os.pathsep + environment.get("PATH", "")
    environment["PYTHONNOUSERSITE"] = "1"
    environment["PIP_CONFIG_FILE"] = os.devnull
    environment["PIP_DISABLE_PIP_VERSION_CHECK"] = "1"
    environment["PIP_REQUIRE_VIRTUALENV"] = "1"
    if not python.is_file():
        raise PreflightError(f"Venv-Python fehlt: {python}", 20)
    return environment


def verify_sqlcipher(python: Path, legacy: Path, env: dict[str, str]) -> None:
    run(
        [str(python), str(legacy / "backend/scripts/sqlcipher_preflight.py")],
        legacy,
        "SQLCipher-Preflight",
        env,
    )
    run(
        [str(python), "-c", SQLCIPHER_SMOKE],
        legacy,
        "SQLCipher-Funktionsnachweis",
        env,
    )


def install_locked_environment(
    python: Path, legacy: Path, venv: Path, env: dict[str, str]
) -> None:
    run(
        [
            str(python),
            "-m",
            "pip",
            "install",
            "--no-cache-dir",
            "--require-hashes",
            "--requirement",
            "backend/requirements-build.lock.txt",
        ],
        legacy,
        "Gepinnte Build-Abhängigkeiten",
        env,
    )
    build_output = legacy / ".bootstrap-sqlcipher"
    shutil.rmtree(build_output, ignore_errors=True)
    build_output.mkdir()
    if sys.platform == "linux":
        run(
            [
                str(python),
                "backend/scripts/build_sqlcipher_linux.py",
                "--output",
                str(build_output),
            ],
            legacy,
            "SQLCipher 4.17.0 und sqlcipher3 0.6.3 bauen",
            env,
        )
        env["LIFELEDGER_SQLCIPHER_CLI"] = str(build_output / "sqlite3")
        env["LIFELEDGER_SQLCIPHER_BUILD_INVENTORY"] = str(
            build_output / "build-inventory.json"
        )
    elif sys.platform == "win32":
        runner_temp = Path(os.environ.get("RUNNER_TEMP", ROOT / ".bootstrap" / "temp"))
        runner_temp.mkdir(parents=True, exist_ok=True)
        env["RUNNER_TEMP"] = str(runner_temp)
        run(
            [
                "pwsh",
                "-NoProfile",
                "-ExecutionPolicy",
                "Bypass",
                "-File",
                str(legacy / "backend/scripts/build_sqlcipher_windows.ps1"),
            ],
            legacy,
            "SQLCipher 4.17.0 und sqlcipher3 0.6.3 bauen",
            env,
        )
        windows_output = runner_temp / "lifeledger-sqlcipher"
        env["LIFELEDGER_SQLCIPHER_CLI"] = str(windows_output / "sqlite3.exe")
        env["LIFELEDGER_SQLCIPHER_CRYPTO_DLL"] = str(
            windows_output / "libcrypto-3-x64.dll"
        )
        env["LIFELEDGER_SQLCIPHER_BUILD_INVENTORY"] = str(
            windows_output / "build-inventory.json"
        )
    else:
        raise PreflightError("Legacy-Build ist nur Linux/Windows unterstützt.", 12)

    run(
        [
            str(python),
            "-m",
            "pip",
            "install",
            "--no-cache-dir",
            "--require-hashes",
            "--requirement",
            "backend/requirements-test.lock.txt",
        ],
        legacy,
        "Gepinnte Legacy-Testabhängigkeiten",
        env,
    )
    run(
        [
            str(python),
            "-m",
            "pip",
            "install",
            "--no-cache-dir",
            "--no-deps",
            "--no-build-isolation",
            "--editable",
            "./backend[test]",
        ],
        legacy,
        "Legacy-Backend isoliert installieren",
        env,
    )
    prefix = subprocess.run(
        [str(python), "-c", "import sys; print(sys.prefix)"],
        check=True,
        capture_output=True,
        text=True,
        env=env,
    ).stdout.strip()
    if Path(prefix).resolve() != venv.resolve():
        raise PreflightError("Abhängigkeiten würden außerhalb der venv installiert.", 22)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Baut und prüft den gepinnten LifeLedger-Stand isoliert."
    )
    parser.add_argument("--toolchain-file", type=Path, default=ROOT / "toolchain.json")
    parser.add_argument("--work-dir", type=Path, default=ROOT / ".bootstrap" / "legacy")
    parser.add_argument(
        "--verify-archive",
        type=Path,
        help="Nur ein bestehendes Quellarchiv gegen die Konfiguration prüfen.",
    )
    parser.add_argument(
        "--verify-sqlcipher-only",
        action="store_true",
        help="Nur die installierte SQLCipher-Laufzeit im aktuellen Python prüfen.",
    )
    args = parser.parse_args(argv)

    work = args.work_dir.resolve()
    try:
        if not args.verify_archive and not args.verify_sqlcipher_only:
            work.mkdir(parents=True, exist_ok=True)
            for obsolete in (
                work / "legacy-summary.json",
                work / "identity-regression.json",
                work / "nostr-lifecycle-regression.json",
                work / "legacy-tests.xml",
                work / "source",
            ):
                if obsolete.is_dir():
                    shutil.rmtree(obsolete)
                else:
                    obsolete.unlink(missing_ok=True)

        toolchain = load_toolchain(args.toolchain_file.resolve())
        legacy_config = toolchain["legacy"]
        if args.verify_archive:
            verify_archive(args.verify_archive.resolve(), legacy_config["archive_sha256"])
            print("LEGACY-ARCHIVE: PASS")
            return 0
        if args.verify_sqlcipher_only:
            probe = r"""
from lifeledger.sqlcipher_preflight import run_preflight

run_preflight()
print("SQLCIPHER-BINDING: PASS")
"""
            subprocess.run([sys.executable, "-c", probe], check=True)
            return 0

        clean_env = sanitized_environment()
        run(
            [
                sys.executable,
                str(ROOT / "scripts/preflight.py"),
                "--mode",
                "legacy",
                "--toolchain-file",
                str(args.toolchain_file.resolve()),
            ],
            ROOT,
            "Legacy-Preflight",
            clean_env,
        )
        archive = work / "source.tar.gz"
        source_root = work / "source"
        venv = work / "venv"
        fetch_archive(
            archive,
            legacy_config["archive_url"],
            legacy_config["archive_sha256"],
        )
        legacy = extract_archive(
            archive, source_root, legacy_config["archive_sha256"]
        )
        python = create_environment(venv, clean_env)
        env = isolated_environment(python, venv)
        install_locked_environment(python, legacy, venv, env)
        verify_sqlcipher(python, legacy, env)
        manifest = load_identity_manifest()
        nostr_manifest = load_nostr_manifest()
        if manifest["legacy_commit"] != legacy_config["commit"]:
            raise PreflightError(
                "Identity-Matrix ist nicht auf den gepinnten Legacy-Commit gebunden.", 11
            )
        if nostr_manifest["legacy_commit"] != legacy_config["commit"]:
            raise PreflightError(
                "Nostr-/Lifecycle-Matrix ist nicht auf den gepinnten Legacy-Commit gebunden.",
                11,
            )
        command = [
            str(python),
            "-m",
            "pytest",
            "-q",
            *manifest["pytest_selections"],
            f"--junitxml={work / 'legacy-tests.xml'}",
        ]
        run(command, legacy, "Priorisierte Legacy-Regressionstests", env)
        identity_report = identity_matrix_report(
            manifest, work / "legacy-tests.xml", sys.platform, legacy_config["commit"]
        )
        nostr_report = nostr_matrix_report(
            nostr_manifest, work / "legacy-tests.xml", sys.platform, legacy_config["commit"]
        )
        (work / "identity-regression.json").write_text(
            json.dumps(identity_report, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        (work / "nostr-lifecycle-regression.json").write_text(
            json.dumps(nostr_report, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        summary = {
            "status": "PASS",
            "legacy_commit": legacy_config["commit"],
            "platform": sys.platform,
            "python": legacy_config["python"],
            "sqlcipher": legacy_config["sqlcipher"],
            "sqlcipher3": legacy_config["sqlcipher3"],
            "openssl": legacy_config["openssl"],
            "junit": str(work / "legacy-tests.xml"),
            "identity_matrix": str(work / "identity-regression.json"),
            "nostr_lifecycle_matrix": str(work / "nostr-lifecycle-regression.json"),
            **junit_summary(work / "legacy-tests.xml"),
        }
        (work / "legacy-summary.json").write_text(
            json.dumps(summary, indent=2) + "\n", encoding="utf-8"
        )
    except PreflightError as exc:
        print(f"LEGACY: FEHLER [{exc.exit_code}]: {exc}", file=sys.stderr)
        return exc.exit_code
    except (KeyError, TypeError) as exc:
        print(f"LEGACY: FEHLER [11]: Toolchain-Schema unvollständig: {exc}", file=sys.stderr)
        return 11
    except subprocess.CalledProcessError as exc:
        print(f"LEGACY: FAIL [{exc.returncode}]: {exc.cmd!r}", file=sys.stderr)
        return exc.returncode or 1

    print("LEGACY: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
