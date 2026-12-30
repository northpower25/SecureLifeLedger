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
- [R0-Exit-Gate-Bericht](docs/roadmap/R0_EXIT_GATE_REPORT.md),
  [R0-Blocker-Backlog](docs/roadmap/R0_BLOCKER_BACKLOG.md) und
  [R1-Ausführungsplan](docs/roadmap/R1_EXECUTION_PLAN.md)
- [Legacy-Migrationsmatrix](docs/migration/LEGACY_MIGRATION_MATRIX.md)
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

Die Lizenzstrategie für den selbst entwickelten Core ist mit Beschluss
`G0-04-LIC-001-v1` bedingt auf `AGPL-3.0-only` festgelegt. Dies ist noch
keine gewährte oder rechtlich abschließend freigegebene Repository-Lizenz;
Details und Bedingungen stehen unter
[Lizenzkonzept](docs/architecture/licensing.md) und der versionierten
[G0-04-Entscheidung](docs/governance/g0-04-license-decision.md). `Apache-2.0`
ist für ein unabhängig entwickeltes SDK bevorzugt, aber nicht freigegeben; die
Dokumentationslizenz ist nicht entschieden. Die Rechtsprüfung ist
`REQUIRED – PENDING`, die endgültige Lizenzfreigabe `NOT APPROVED` und G0-04
bleibt `BLOCKED`. Legacy-Code wird in R0 nicht übernommen.

## Prüfstand R0

- Für diesen R0-Audit wurden interne Links der geänderten und neu verknüpften
  Dokumente geprüft: keine fehlenden Ziele.
- Während der Erstellung bestanden die YAML-Syntaxprüfung für sechs
  GitHub-Konfigurationen und der eingebettete Strukturvalidator; danach
  wurden noch Dokumente und Workflowdetails angepasst. Für Commit `8acd994`
  bestanden anschließend die GitHub-Push-Jobs für Struktur und Secret-Scan.
  Die Pull-Request-Läufe meldeten `action_required` ohne gestartete Jobs;
  insbesondere ist die PR-Abhängigkeitsprüfung noch nicht nachgewiesen.
<<<<<<< HEAD
- Die in der R0-PR vorhandenen GitHub-Workflows endeten mit `action_required`
  und ohne gestartete Jobs. Erforderliche Maintainer-/Umgebungsfreigaben werden
  nicht umgangen; die lokalen Prüfergebnisse und frühere erfolgreiche
  `main`-Läufe bleiben getrennte Evidenz.
- Der leere Rust-Workspace wurde mit Cargo validiert. Für den Legacy-Stand
  `northpower25/LifeLedger@5b703d54` liefen nach isolierter Installation des
  gepinnten SQLCipher3-Wheels die priorisierten Identity-, Passkey-,
  Windows-Login- und Nostr-Sync-Testdateien mit **90 bestanden und 1
  übersprungen** (Windows-DPAPI auf Linux). Der Standard-Test-Extra fehlte
  zunächst `sqlcipher3`; dies bleibt ein Bootstrap-Blocker. Rust-Marmot-Tests,
  echte Windows-Hardware und reale Relays wurden nicht ausgeführt.
=======
- Der Secret-Scan der Dokumente fand keine Secrets. Die CI-Actions benötigen
  GitHub-Zugriff; Dependency Review benötigt bei privaten Repositories
  gegebenenfalls GitHub Advanced Security.
- Der leere Rust-Workspace wurde mit Cargo validiert. Für G0-08 sind
  reproduzierbarer R0-Bootstrap und isolierte Legacy-/Windows-Testjobs
  vorbereitet; ihre aktuellen Ergebnisse sind nur anhand der konkreten
  PR-CI-Läufe als Evidenz zu bewerten. Hier gibt es weiterhin keinen
  ausführbaren Rust- oder Desktop-Produktcode.

## R0-Abschlussprüfung

Der aktuelle Audit bewertet **`R0 BLOCKED`**. Die vollständige G0-01–G0-12-
Matrix, die tatsächlich geprüften Commits und CI-Läufe sowie die offenen
Rechts-, Lizenz- und Entscheidungsnachweise stehen im
[R0-Exit-Gate-Bericht](docs/roadmap/R0_EXIT_GATE_REPORT.md). Die priorisierten
Blocker, realen Folge-Issues und weiterhin nicht erstellten R1-Entwürfe sind im
[R0-Blocker-Backlog](docs/roadmap/R0_BLOCKER_BACKLOG.md) und in
[`R0_ISSUE_DRAFTS.md`](docs/roadmap/R0_ISSUE_DRAFTS.md) dokumentiert. Der
[R1-Ausführungsplan](docs/roadmap/R1_EXECUTION_PLAN.md) bestätigt, dass R1 noch
nicht gestartet ist.
>>>>>>> refs/remotes/origin/main
