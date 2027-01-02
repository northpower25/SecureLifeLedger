#!/usr/bin/env python3
from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REQUIRED = (
    "CODE_OF_CONDUCT.md",
    "CONTRIBUTING.md",
    "GOVERNANCE.md",
    "LICENSE",
    "README.md",
    "SECURITY.md",
    ".github/CODEOWNERS",
    ".github/PULL_REQUEST_TEMPLATE.md",
    ".github/copilot-instructions.md",
    ".github/instructions/architecture.instructions.md",
    ".github/instructions/delivery.instructions.md",
    ".github/instructions/documentation.instructions.md",
    ".github/instructions/experience.instructions.md",
    ".github/instructions/product.instructions.md",
    ".github/instructions/security-privacy.instructions.md",
    ".github/dependabot.yml",
    ".github/ISSUE_TEMPLATE/arbeitsaufgabe.yml",
    ".github/ISSUE_TEMPLATE/fehlerbericht.yml",
    ".github/ISSUE_TEMPLATE/vorschlag.yml",
    ".github/workflows/copilot-setup-steps.yml",
    ".github/workflows/codeql.yml",
    ".gitignore",
    "package.json",
    "package-lock.json",
    "Cargo.toml",
    "Cargo.lock",
    "docs/development/COPILOT_SETUP.md",
    "docs/development/REPOSITORY_SETUP_AUDIT.md",
)


def validate(root: Path = ROOT) -> list[str]:
    errors = [
        f"Pflichtdatei fehlt: {path}"
        for path in REQUIRED
        if not (root / path).is_file()
    ]
    markdown = list(root.rglob("*.md"))
    for path in markdown:
        if any(
            part in {".git", ".bootstrap", "node_modules", "dist", "target"}
            for part in path.parts
        ):
            continue
        text = path.read_text(encoding="utf-8")
        if not text.strip():
            errors.append(f"Markdown-Datei ist leer: {path.relative_to(root)}")
        if text and not text.endswith("\n"):
            errors.append(f"Markdown-Datei endet nicht mit LF: {path.relative_to(root)}")
        fences = len(re.findall(r"^\s*(?:```+|~~~+)", text, flags=re.MULTILINE))
        if fences % 2:
            errors.append(
                f"Markdown-Codeblock ist nicht geschlossen: {path.relative_to(root)}"
            )

    for path in (root / ".github" / "workflows").glob("*.y*ml"):
        for reference in re.findall(r"^\s*uses:\s*([^\s#]+)", path.read_text(), re.MULTILINE):
            if reference.startswith("./"):
                continue
            if not re.fullmatch(r"[^@\s]+@[0-9a-f]{40}", reference):
                errors.append(
                    f"{path.relative_to(root)} pinnt Action nicht auf Commit: {reference}"
                )

    setup = root / ".github" / "workflows" / "copilot-setup-steps.yml"
    if setup.is_file():
        text = setup.read_text(encoding="utf-8")
        jobs = text.partition("jobs:")[2]
        names = re.findall(r"^  ([A-Za-z0-9_-]+):\s*$", jobs, flags=re.MULTILINE)
        if names != ["copilot-setup-steps"]:
            errors.append(
                "Copilot-Setup muss genau den Job copilot-setup-steps enthalten."
            )
        if re.search(r"\$\{\{\s*secrets\.", text):
            errors.append("Copilot-Setup darf keine Secrets referenzieren.")
        if "pull_request_target" in text:
            errors.append("Copilot-Setup darf pull_request_target nicht verwenden.")
        if not re.search(r"^\s+contents:\s+read\s*$", text, flags=re.MULTILINE):
            errors.append("Copilot-Setup muss contents: read verwenden.")

    codeowners = root / ".github" / "CODEOWNERS"
    if codeowners.is_file() and "@northpower25" not in codeowners.read_text():
        errors.append(".github/CODEOWNERS benennt @northpower25 nicht.")
    license_file = root / "LICENSE"
    if license_file.is_file():
        text = license_file.read_text(encoding="utf-8")
        if "GNU AFFERO GENERAL PUBLIC LICENSE" not in text:
            errors.append("LICENSE ist nicht der erwartete AGPL-3.0-Text.")
    return errors


def main() -> int:
    errors = validate()
    if errors:
        for error in errors:
            print(f"REPOSITORY: FEHLER: {error}")
        return 1
    print("REPOSITORY: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
