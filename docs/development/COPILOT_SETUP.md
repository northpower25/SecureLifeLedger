# Copilot-Setup und Agentenlaufzeit

## Zweck

`.github/workflows/copilot-setup-steps.yml` richtet vor einer Actions-basierten
GitHub-Copilot-Coding-Agent-Sitzung genau die Werkzeugbasis ein, die der
Repro-Bootstrap bereits prüft. Windows bleibt erstes Produktziel; normale
Repository-, Rust-Metadaten- und Dokumentationsarbeiten laufen jedoch auf
Linux, damit Agentensitzungen nicht unnötig Windows-Infrastruktur verbrauchen.

**Abbildung: Agentenvorbereitung und getrennte Produkt-Builds.** Das Diagramm
zeigt die Vertrauensgrenze zwischen einem leichten Agenten-Setup und den erst
bei Bedarf ausgeführten Windows-Gates.

```mermaid
flowchart LR
  A[Actions-Copilot-Sitzung] --> B[Ubuntu 24.04]
  B --> C[Python 3.12.3]
  B --> D[Node 22.13.0 / npm 10.9.2]
  B --> E[Rust 1.100.1<br/>rustfmt + clippy]
  C --> F[Repository-Bootstrap]
  D --> F
  E --> F
  F --> G[Struktur, Links, Mermaid, Tests, Cargo-Metadaten]
  G --> H[Agent kann Repository ändern und prüfen]
  W[Windows-Testhost-CI] -. separater Workflow .-> I[Windows 2022<br/>SQLCipher, Tauri, NSIS]
  H -. bei betroffenen Quelldateien .-> W
```

## Runner, Werkzeuge und Versionen

| Gegenstand | Einrichtung | Begründung |
| --- | --- | --- |
| Runner | `ubuntu-24.04` x64 | ausreichend für aktuelle Rust-Metadaten und Dokumentationsprüfungen |
| Python | `3.12.3` | Pin aus `toolchain.json` und bestehender CI |
| Node.js / npm | `22.13.0` / `10.9.2` | Pin aus `.nvmrc`, `.node-version`, `package.json` und Lockfile |
| Rust | `1.100.1` | Pin aus `rust-toolchain.toml` und `toolchain.json` |
| Rust-Komponenten | `rustfmt`, `clippy` | für normale Agentenprüfung und Korrekturen |
| Dokumentation | `npm ci`, Markdown-Link- und Mermaid-Validatoren | identische Lockdatei und Prüfskripte wie reguläre CI |

Die Action-Referenzen sind auf vollständige Commit-SHAs gepinnt. `npm ci`
verwendet nur `package-lock.json`; ein Cache beschleunigt ausschließlich
öffentliche Pakete, ersetzt bei einem Cache-Miss aber keine Installation. Die
Windows-, SQLCipher-, OpenSSL-, Tauri- und NSIS-Buildkette bleibt im separaten
Windows-Workflow. Sie wird nicht in jede Agentensitzung installiert.

## Sicherheits- und Berechtigungsgrenzen

- Die Setup-Datei fordert nur `contents: read`.
- Checkout erhält keine persistenten Zugangsdaten.
- Setup-Schritte verwenden keine produktiven Secrets und keine personenbezogenen
  Daten.
- Es gibt keine Firewall-Deaktivierung, keine Administrator-Elevation und keine
  ungeprüften Shell-Installer.
- Die in CI verwendeten Actions und Toolchain-Pins bleiben nachvollziehbar.
- Der integrierte Copilot-Token wird vom Agenten selbst gestellt; die
  Setup-Berechtigung ist kein zusätzlicher Schreib- oder Administratortoken.

## Unterstützte Laufzeit

Ein erfolgreicher Run des GitHub-Workflows `Copilot cloud agent` auf dem
Repository belegt, dass das Repository eine Actions-basierte Agentenlaufzeit
nutzt. Die Datei wird von GitHub erst dann für neue Agentensitzungen verwendet,
wenn sie auf dem Default Branch `main` liegt. Ein grüner Workflow im PR belegt
Syntax und Setup-Verhalten, aber nicht die Aktivierung nach Merge.

## Aktualisierung und Diagnose

1. Version zuerst in `toolchain.json`, den kleinen Versionsdateien sowie der
   regulären CI konsistent aktualisieren.
2. Den vollständigen Commit-SHA einer Action anhand des offiziellen
   Repositories verifizieren.
3. Setup-Workflow manuell oder über einen PR ausführen.
4. `python scripts/bootstrap.py` aus dem Checkout ausführen.
5. Bei Versionsfehlern zunächst `python scripts/preflight.py --mode r0`,
   `node --version`, `npm --version`, `rustc --version`, `rustfmt --version`
   und `cargo clippy --version` vergleichen.
6. Cache-Effekte mit einem neuen Cache-Miss-Lauf prüfen; ein Cache-Hit zählt
   nicht als Abhängigkeitsnachweis.

## Bekannte Einschränkungen

- Das Agenten-Setup installiert bewusst keine Tauri-/SQLCipher-/NSIS-Windows-
  Kette. Windows-spezifische Funktionen benötigen den Windows-Workflow oder
  reale manuelle Hardwareprüfung.
- Das erste Agenten-Neustartverhalten gegen den gemergten `main`-Stand ist erst
  nach Merge verifizierbar und bleibt bis dahin
  `PENDING POST-MERGE ACTIVATION TEST`.
- Der Copilot-Firewall- und Netzwerkentitätendialog ist über die verfügbare
  Repository-API nicht prüfbar. Dieses Dokument fordert keine Abschwächung.
- Bestehender Rust-Code ist aktuell nicht vollständig `rustfmt --check`-konform;
  die Komponenten werden bereitgestellt, ohne daraus einen erfundenen
  bestandenen Rust-Lint-Gate-Nachweis abzuleiten.
