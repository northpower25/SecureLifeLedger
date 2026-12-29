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

## Lizenzstatus

Die Lizenz für dieses Repository ist noch nicht entschieden. Bis zur
ausdrücklichen Entscheidung der Maintainer besteht keine gewährte
Open-Source-Lizenz; die Prüfung steht unter
[Lizenzkonzept](docs/architecture/licensing.md). Legacy-Code wird in R0
nicht übernommen.

## Prüfstand R0

- Für diesen R0-Audit wurden interne Links der geänderten und neu verknüpften
  Dokumente geprüft: keine fehlenden Ziele.
- Während der Erstellung bestanden die YAML-Syntaxprüfung für sechs
  GitHub-Konfigurationen und der eingebettete Strukturvalidator; danach
  wurden noch Dokumente und Workflowdetails angepasst. Für Commit `8acd994`
  bestanden anschließend die GitHub-Push-Jobs für Struktur und Secret-Scan.
  Die Pull-Request-Läufe meldeten `action_required` ohne gestartete Jobs;
  insbesondere ist die PR-Abhängigkeitsprüfung noch nicht nachgewiesen.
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
