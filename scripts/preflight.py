#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import os
import platform
import re
import shutil
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class PreflightError(Exception):
    exit_code = 10

    def __init__(self, message: str, exit_code: int = 10) -> None:
        super().__init__(message)
        self.exit_code = exit_code


def load_toolchain(path: Path) -> dict:
    if not path.is_file():
        raise PreflightError(f"Toolchain-Datei fehlt: {path}", 11)
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise PreflightError(f"Toolchain-Datei ist ungültig: {exc}", 11) from exc
    if value.get("schema_version") != 1:
        raise PreflightError("Unbekannte Toolchain-Schemaversion.", 11)
    return value


def command_output(command: list[str], label: str) -> str:
    executable = shutil.which(command[0])
    if executable is None:
        raise PreflightError(f"Pflichtwerkzeug fehlt: {command[0]}", 10)
    try:
        result = subprocess.run(
            [executable, *command[1:]],
            check=True,
            capture_output=True,
            text=True,
        )
    except (OSError, subprocess.CalledProcessError) as exc:
        raise PreflightError(f"{label} konnte nicht ermittelt werden: {exc}", 10) from exc
    return (result.stdout or result.stderr).strip()


def version_command(command: list[str], expected: str, label: str) -> None:
    output = command_output(command, label)
    match = re.search(r"\d+\.\d+\.\d+", output)
    if match is None or match.group(0) != expected:
        raise PreflightError(
            f"{label} {expected} ist erforderlich, gefunden: {output!r}.",
            10,
        )


def platform_name() -> str:
    if sys.platform == "linux":
        return "linux"
    if sys.platform == "win32":
        return "windows"
    return sys.platform


def check_platform(toolchain: dict) -> tuple[str, str]:
    name = platform_name()
    architecture = platform.machine()
    supported = toolchain.get("platforms", {}).get(name)
    if supported is None:
        raise PreflightError(f"Nicht unterstütztes Betriebssystem: {name}", 12)
    if architecture not in supported.get("architectures", []):
        raise PreflightError(
            f"Nicht unterstützte Architektur für {name}: {architecture}", 12
        )
    print(f"Platform: {name} / {architecture}")
    return name, architecture


def check_files(root: Path) -> None:
    required = [
        ".nvmrc",
        ".node-version",
        "Cargo.toml",
        "Cargo.lock",
        "package.json",
        "package-lock.json",
        "rust-toolchain.toml",
        "toolchain.json",
    ]
    missing = [path for path in required if not (root / path).is_file()]
    if missing:
        raise PreflightError(
            f"Pflichtdateien oder Lockfiles fehlen: {', '.join(missing)}", 11
        )


def check_r0(toolchain: dict) -> None:
    expected = toolchain["r0"]
    version_command(["node", "--version"], expected["node"], "Node.js")
    version_command(["npm", "--version"], expected["npm"], "npm")
    version_command(["python", "--version"], expected["python"], "Python")
    version_command(["rustc", "--version"], expected["rust"], "Rust")
    version_command(["cargo", "--version"], expected["rust"], "Cargo")


def check_legacy(toolchain: dict, system: str) -> None:
    legacy = toolchain["legacy"]
    version_command(["python", "--version"], legacy["python"], "Python")
    for field in ("commit", "archive_url", "archive_sha256"):
        if not legacy.get(field):
            raise PreflightError(f"Legacy-Herkunftsfeld fehlt: {field}", 11)
    if not re.fullmatch(r"[0-9a-f]{40}", legacy["commit"]):
        raise PreflightError("Legacy-Commit ist kein vollständiger Git-SHA.", 11)
    if not re.fullmatch(r"[0-9a-f]{64}", legacy["archive_sha256"]):
        raise PreflightError("Legacy-Archiv besitzt keinen SHA-256-Wert.", 11)
    for executable in toolchain["platforms"][system]["native_commands"]:
        if shutil.which(executable) is None:
            raise PreflightError(
                f"Native Build-Abhängigkeit fehlt: {executable}",
                13,
            )
    if system == "windows":
        program_files = Path(
            os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)")
        )
        vswhere = (
            program_files / "Microsoft Visual Studio" / "Installer" / "vswhere.exe"
        )
        if not vswhere.is_file():
            raise PreflightError(
                "Visual Studio Installer bzw. vswhere.exe fehlt.",
                13,
            )
    elif toolchain["platforms"][system].get("gcc"):
        version_command(
            ["gcc", "--version"],
            toolchain["platforms"][system]["gcc"],
            "GCC",
        )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Prüft die verbindlich gepinnte R0-/Legacy-Toolchain."
    )
    parser.add_argument(
        "--mode", choices=("r0", "legacy"), default="r0", help="Prüfumfang."
    )
    parser.add_argument(
        "--root", type=Path, default=ROOT, help="Repository-Stammverzeichnis."
    )
    parser.add_argument(
        "--toolchain-file",
        type=Path,
        default=ROOT / "toolchain.json",
        help="Alternative Toolchain-Datei für isolierte Negativtests.",
    )
    args = parser.parse_args(argv)

    try:
        toolchain = load_toolchain(args.toolchain_file.resolve())
        check_files(args.root.resolve())
        system, _ = check_platform(toolchain)
        check_r0(toolchain)
        if args.mode == "legacy":
            check_legacy(toolchain, system)
    except PreflightError as exc:
        print(f"PREFLIGHT: FEHLER [{exc.exit_code}]: {exc}", file=sys.stderr)
        return exc.exit_code
    except (KeyError, TypeError) as exc:
        print(f"PREFLIGHT: FEHLER [11]: Toolchain-Schema unvollständig: {exc}", file=sys.stderr)
        return 11

    print(f"PREFLIGHT: PASS ({args.mode})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
