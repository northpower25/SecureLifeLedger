# SecureLifeLedger

**LifeLedger: Your digital life. Your data. Your keys. Your control.**

SecureLifeLedger soll eine unabhängige, modulare Open-Source-Plattform für
private Datenverwaltung werden: lokal zuerst, offlinefähig und ohne
verpflichtende Cloud oder zentrales Benutzerkonto. Windows Desktop ist das
erste Ziel; weitere Plattformen sind geplant. Nostr ist für verschlüsselte
Kommunikation und Synchronisation vorgesehen.

## Status: Repository Foundation R0

Dieses Repository enthält Architektur und Planung, **kein verwendbares
Produkt**. Verschlüsselung, Anmeldung, Synchronisation, Backups und Plugins
sind hier nicht implementiert. Keine echten personenbezogenen Daten oder
Geheimnisse einbringen.

- [Vision und Funktionsumfang](docs/vision/vision.md)
- [Systemarchitektur](docs/architecture/system-overview.md)
- [Architekturentscheidungen](docs/adr/)
- [Bedrohungsmodell](docs/threat-model/initial-threat-model.md)
- [Legacy-Inventar](docs/migration/legacy-inventory.md) und
  [Migrationsmatrix](docs/migration/reuse-matrix.md)
- [Roadmap](docs/roadmap/ROADMAP.md) und [Backlog](docs/roadmap/backlog.md)
- [Mitwirken](CONTRIBUTING.md), [Governance](GOVERNANCE.md) und
  [Sicherheitsmeldungen](SECURITY.md)

Der leere Rust-Workspace in `Cargo.toml` und `Cargo.lock` schafft ausschließlich
eine Grundlage für spätere Rust-Crates. Er enthält weder Implementierung noch
Abhängigkeiten und bestätigt die vorgeschlagene Rust-Architektur nicht als
abschließend entschieden. Die Metadaten lassen sich mit
`cargo metadata --format-version 1 --no-deps` prüfen.

Der reproduzierbare R0-Einstieg ist
[`python scripts/bootstrap.py`](docs/development/BOOTSTRAP.md). Er prüft
gepinntes Node/npm/Python/Rust, installiert ausschließlich per `npm ci` und
führt Mermaid-, Struktur- und Cargo-Prüfungen aus. Der
[isolierte Legacy-Prüfpfad](docs/testing/LEGACY_TEST_ENVIRONMENT.md) ist davon
getrennt und erteilt keine Freigabe zur produktiven Codeübernahme.

## Lizenzstatus

Der eigenentwickelte Software-, Konfigurations- und Automationsinhalt steht gemäß
`G0-04-LIC-001-v1` und
[ADR 0013](docs/adr/0013-r0-r1-lizenz-und-freigabephasen.md) unter
`AGPL-3.0-only`; der Volltext liegt in `LICENSE`. Dies ist keine rechtliche
Freigabe für Legacy- oder Drittanbieterinhalt. Details und Bedingungen stehen
unter
[Lizenzkonzept](docs/architecture/licensing.md) und der versionierten
[G0-04-Entscheidung](docs/governance/g0-04-license-decision.md). `Apache-2.0`
ist für ein unabhängig entwickeltes SDK bevorzugt, aber nicht freigegeben; die
Dokumentationslizenz ist nicht entschieden. Die Rechtsprüfung ist
für relevante Legacy-Übernahme oder öffentliche Distribution
`REQUIRED – PENDING`; die endgültige Migrations- und Verteilungsfreigabe bleibt
`NOT APPROVED`. Legacy-Code wird in R0/R1 nicht produktiv übernommen.

## Prüfstand R0

- Foundation-Workflow #52680058539 und Secret-Scan #52680058498 sind auf dem
  gemergten `main`-Commit `39a03f2` erfolgreich.
- Legacy-Regression #52675543171 ist auf Linux und Windows erfolgreich; der
  relevante Legacy-Skript-, Toolchain- und Workflowstand wurde danach nicht
  geändert.
- Die in diesem Arbeitsstand ergänzten Lizenz- und Dokumentationsänderungen
  benötigen eigene PR-/Merge-CI. Historische lokale oder `action_required`-
  Läufe werden dafür nicht verwendet.
- Der leere Rust-Workspace wurde mit Cargo validiert. Es gibt weiterhin keinen
  ausführbaren Rust- oder Desktop-Produktcode.

## R0-Abschlussprüfung

Der aktuelle Audit bleibt bis zur Maintainer-Entscheidung über das bekannte
Branchschutz-Restrisiko und die finale PR-CI **`R0_BLOCKED`**; bei positiver
Entscheidung folgt `R0_READY_FOR_APPROVAL`. R0 ist dadurch noch nicht
freigegeben. Die vollständige G0-01–G0-12-
Matrix, die tatsächlich geprüften Commits und CI-Läufe sowie die offenen
Rechts-, Lizenz- und Entscheidungsnachweise stehen im
[R0-Exit-Gate-Bericht](docs/roadmap/R0_EXIT_GATE_REPORT.md). Die priorisierten
späteren Gates und realen Folge-Issues #21 sowie #29–#32 sind im
[R0-Blocker-Backlog](docs/roadmap/R0_BLOCKER_BACKLOG.md) und in
[`R0_ISSUE_DRAFTS.md`](docs/roadmap/R0_ISSUE_DRAFTS.md) dokumentiert. Der
[R1-Ausführungsplan](docs/roadmap/R1_EXECUTION_PLAN.md) bestätigt, dass R1 noch
nicht gestartet ist.
