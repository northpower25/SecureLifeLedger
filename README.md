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

- Lokal wurden 16 interne Links in README und Migrationsdokumenten geprüft:
  keine fehlenden Ziele.
- Während der Erstellung bestanden die YAML-Syntaxprüfung für sechs
  GitHub-Konfigurationen und der eingebettete Strukturvalidator; danach
  wurden noch Dokumente und Workflowdetails angepasst. Für Commit `8acd994`
  bestanden anschließend die GitHub-Push-Jobs für Struktur und Secret-Scan.
  Die Pull-Request-Läufe meldeten `action_required` ohne gestartete Jobs;
  insbesondere ist die PR-Abhängigkeitsprüfung noch nicht nachgewiesen.
- Der Secret-Scan der Dokumente fand keine Secrets. Die CI-Actions benötigen
  GitHub-Zugriff; Dependency Review benötigt bei privaten Repositories
  gegebenenfalls GitHub Advanced Security.
- Der leere Rust-Workspace wurde mit Cargo validiert. Legacy-Tests, Rust-Tests
  und Windows-Build wurden nicht ausgeführt: Legacy wurde nur lesend
  untersucht, und hier gibt es noch keinen ausführbaren Rust- oder
  Desktop-Code.
