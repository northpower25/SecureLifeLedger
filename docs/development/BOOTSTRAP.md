# Reproduzierbarer R0-Bootstrap

## Zweck und Grenze

Der Bootstrap prüft das R0-Repository-Fundament in einem frischen Checkout.
Er baut kein Produkt und übernimmt keinen Legacy-Code. Die Versionen stammen
aus `toolchain.json`; nicht passende Versionen führen unmittelbar zum Abbruch.
Skripte, Python-Builds und Downloads installieren niemals global.

## Voraussetzungen

Erforderlich sind die in [TOOLCHAIN.md](TOOLCHAIN.md) gepinnten Versionen für
Node.js, npm, Python und Rust. Auf Linux ist eine x86_64-Umgebung unterstützt.
Windows-SQLCipher-Prüfungen verwenden Windows Server 2022 bzw. einen
entsprechenden GitHub-Runner mit Visual Studio 2022.

Vor jedem Lauf muss das Repository ohne lokale Änderungen ausgecheckt sein.
`node_modules/`, `.bootstrap/` und Rust-`target/` sind lokale, ignorierte
Arbeitsverzeichnisse.

## Clean-Checkout-Befehle

```text
python scripts/bootstrap.py
```

Der Einstiegspunkt führt in dieser Reihenfolge aus:

1. Preflight der Betriebssystem-, Architektur-, Werkzeug- und Lockfile-Vorgaben.
2. Prüfung der R0-Struktur und Action-Pins.
3. `npm ci` ausschließlich gegen `package-lock.json`.
4. negative Bootstrap-Tests des gepinnten Linux-R0-Pfads;
5. positive und negative Mermaid-Validator-Tests;
6. positive und negative Tests der internen Markdown-Linkprüfung;
7. Prüfung aller internen Markdown-Datei- und Ankerlinks;
8. Prüfung der Mermaid-Diagramme;
9. `cargo metadata --format-version 1 --no-deps`.

`npm ci` und die Prüfungen verwenden keine alternative Paketauflösung. Nach
dem Lauf darf `package-lock.json` unverändert sein. Ein zweiter Lauf verwendet
die vorhandenen Arbeitsverzeichnisse erneut, ohne Versionen neu aufzulösen.
Der Regel-Workflow pinnt dafür `ubuntu-24.04`. Auf Windows wird der
Unix-spezifische Negativtest-Harness übersprungen; Windows-Legacy- und
DPAPI-Pfade laufen separat.

## Ablauf und Sicherheitsgrenze

**Abbildung: R0-Bootstrap und isolierter Legacy-Pfad.** Das Diagramm zeigt
Implementierung im Repository; die Legacy-Ausführung ist ein Testpfad und keine
produktive Übernahme.

```mermaid
flowchart LR
  A[Frischer Checkout] --> B[Toolchain- und Lockfile-Preflight]
  B -->|Version oder Datei fehlt| X[FAIL CLOSED<br/>Nicht-Null-Exit]
  B --> C[npm ci]
  C --> D[Bootstrap-, Mermaid- und Strukturtests]
  D --> E[Cargo-Metadaten]
  E --> F[PASS des technischen R0-Checks]
  B -. separater Workflow .-> G[Legacy-Archiv mit Commit- und SHA-256-Pin]
  G --> H[Lokale venv]
  H --> I[SQLCipher-/OpenSSL-Build und Verschlüsselungsprobe]
  I --> J[Fokussierte Legacy-Tests]
  J -. keine Migration .-> K[Quarantäne / nur Evidenz]
```

## Exit-Codes

| Code | Bedeutung |
| --- | --- |
| `0` | Vollständiger aufgerufener Prüfpfad erfolgreich. |
| `1` bis `9` | Unterprozess, Test oder Validator fehlgeschlagen. |
| `10` | Pflichtwerkzeug fehlt oder hat eine falsche Version. |
| `11` | Toolchain-Schema, Pflichtdatei oder Lockfile fehlt bzw. ist ungültig. |
| `12` | Betriebssystem oder Architektur wird nicht unterstützt. |
| `13` | Native Build-Abhängigkeit fehlt oder hat eine falsche Version. |
| `20` | Benötigtes Legacy-Artefakt fehlt. |
| `21` | Herkunfts- oder Integritätsprüfung des Legacy-Archivs fehlgeschlagen. |
| `22` | Legacy-Abhängigkeiten wären nicht auf die lokale venv begrenzt. |

## Diagnose und Negativnachweise

Nur den Preflight auszuführen ist mit
`python scripts/preflight.py --mode r0` möglich. Die automatische Negativsuite
läuft mit `npm run test:bootstrap` und prüft unter anderem falsche Node- und
Python-Versionen, fehlendes Python, fehlende Lockfiles und native
Build-Werkzeuge, manipulierbare Archive, ein fehlendes SQLCipher-Binding sowie
eine fehlgeschlagene Abhängigkeitsinstallation. Fehlende Werkzeuge werden nie
durch alternative Laufzeiten, Standard-SQLite oder globale Pakete ersetzt.

Copilot-Coding-Agent-Sitzungen können dieselbe Bootstrap-Kette über
[`COPILOT_SETUP.md`](COPILOT_SETUP.md) vorbereiten. Das Setup installiert keine
Windows-spezifische Produkttoolchain, solange ein Linux-Job ausreicht.

Ein erfolgreicher R0- oder CI-Lauf ist nur technischer Nachweis. Er ersetzt
weder menschliche Phasenentscheidung, Sicherheitsprüfung noch R0-/R1-Freigabe.
