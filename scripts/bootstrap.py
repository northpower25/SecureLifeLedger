#!/usr/bin/env python3
from __future__ import annotations

import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def run(command: list[str], label: str) -> None:
    print(f"\n==> {label}", flush=True)
    subprocess.run(command, cwd=ROOT, check=True)


def main() -> int:
    try:
        run(
            [sys.executable, str(ROOT / "scripts" / "preflight.py"), "--mode", "r0"],
            "Toolchain-Preflight",
        )
        run(
            [sys.executable, str(ROOT / "scripts" / "validate_repository.py")],
            "Repository-Struktur",
        )
        lockfile = ROOT / "package-lock.json"
        lock_bytes = lockfile.read_bytes()
        run(["npm", "ci"], "Node-Abhängigkeiten aus package-lock.json")
        if lockfile.read_bytes() != lock_bytes:
            raise RuntimeError("npm ci hat package-lock.json unerwartet verändert.")
        run(
            ["npm", "run", "test:bootstrap"],
            "Negative Bootstrap-Tests",
        )
        run(
            ["npm", "run", "test:mermaid-validation"],
            "Mermaid-Validator-Tests",
        )
        run(
            ["npm", "run", "test:link-validation"],
            "Markdown-Link-Validator-Tests",
        )
        run(["npm", "run", "validate:links"], "Interne Markdown-Links")
        run(["npm", "run", "validate:mermaid"], "Mermaid-Diagramme")
        run(
            ["cargo", "metadata", "--format-version", "1", "--no-deps"],
            "Cargo-Metadaten",
        )
    except subprocess.CalledProcessError as exc:
        print(
            f"\nBOOTSTRAP: FEHLER [{exc.returncode}]: {exc.cmd!r}",
            file=sys.stderr,
        )
        return exc.returncode or 1
    except RuntimeError as exc:
        print(f"\nBOOTSTRAP: FEHLER [8]: {exc}", file=sys.stderr)
        return 8

    print("\nBOOTSTRAP: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
