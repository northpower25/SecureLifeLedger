# SecureLifeLedger

**LifeLedger: Your digital life. Your data. Your keys. Your control.**

SecureLifeLedger soll eine unabhängige, modulare Open-Source-Plattform für
private Datenverwaltung werden: lokal zuerst, offlinefähig und ohne
verpflichtende Cloud oder zentrales Benutzerkonto. Windows Desktop ist das
erste Ziel; weitere Plattformen sind geplant. Nostr ist für verschlüsselte
Kommunikation und Synchronisation vorgesehen.

## Status: R0-Fundament mit internem Windows-Testhost

Dieses Repository enthält Architektur, Planung, Prüfinfrastruktur und einen
Windows-x64-Entwicklungs-/Testhost, **kein freigegebenes oder verteilbares
Produkt**. Der Host integriert ausschließlich synthetische Testpfade für
Identity, SQLCipher-Speicherung, Backup, Gerätepairing und Nostr/Marmot. Er
belegt weder Produktionsreife noch eine R0-/R1-, Security-, Rechts- oder
Releasefreigabe. Keine echten personenbezogenen Daten oder Geheimnisse
einbringen.

- [Vision und Funktionsumfang](docs/vision/vision.md)
- [Systemarchitektur](docs/architecture/system-overview.md)
- [Architekturentscheidungen](docs/adr/)
- [Bedrohungsmodell](docs/threat-model/initial-threat-model.md)
- [Legacy-Inventar](docs/migration/legacy-inventory.md) und
  [Migrationsmatrix](docs/migration/reuse-matrix.md)
- [Roadmap](docs/roadmap/ROADMAP.md) und [Backlog](docs/roadmap/backlog.md)
- [Mitwirken](CONTRIBUTING.md), [Governance](GOVERNANCE.md) und
  [Sicherheitsmeldungen](SECURITY.md)
- [Copilot-Setup](docs/development/COPILOT_SETUP.md),
  [Entwicklungsworkflow](docs/development/CODING_AGENT_WORKFLOW_CHECKLIST.md)
  und [Repository-Audit](docs/development/REPOSITORY_SETUP_AUDIT.md)

Der Rust-Workspace enthält den ausschließlich für Entwicklung und Tests
gedachten Tauri-Windows-Host. Sein Umfang, seine Grenzen und der
NSIS-Buildpfad sind im
[Windows-Testhost](docs/development/WINDOWS_TEST_HOST.md) beschrieben. Das
Artefakt übernimmt keine Legacy-Produktfunktionen und besitzt keine
Produktionsfreigabe.

Der reproduzierbare Repository-Einstieg ist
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
- Der neue Windows-Testhost stellt ausschließlich Status und eine
  grafische R1-Startfläche bereit. Es gibt weiterhin keinen ausführbaren
  Identity-, Storage-, Sync- oder Desktop-Produktpfad.

## R0-Abschlussprüfung

Das aktive Ruleset `30867350` schützt `main`; der Audit empfiehlt nach
erfolgreicher post-Ruleset-PR-CI **`R0_READY_FOR_APPROVAL`**. R0 ist dadurch
noch nicht freigegeben. Die vollständige G0-01–G0-12-
Matrix, die tatsächlich geprüften Commits und CI-Läufe sowie die offenen
Rechts-, Lizenz- und Entscheidungsnachweise stehen im
[R0-Exit-Gate-Bericht](docs/roadmap/R0_EXIT_GATE_REPORT.md). Die priorisierten
späteren Gates und realen Folge-Issues #21 sowie #29–#32 sind im
[R0-Blocker-Backlog](docs/roadmap/R0_BLOCKER_BACKLOG.md) und in
[`R0_ISSUE_DRAFTS.md`](docs/roadmap/R0_ISSUE_DRAFTS.md) dokumentiert. Der
[R1-Ausführungsplan](docs/roadmap/R1_EXECUTION_PLAN.md) bestätigt, dass R1 noch
nicht gestartet ist.
