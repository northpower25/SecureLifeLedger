# Legacy-Abhängigkeits- und SBOM-Bericht

## Umfang und Evidenzstatus

Prüfstand ist ausschließlich
`northpower25/LifeLedger@5b703d54cab68a9f6ce818089e83441fe1c48a2e`.
Der Bericht ist eine nachvollziehbare Lockfile-Auswertung, kein erzeugtes
CycloneDX-/SPDX-Dokument und keine Freigabe. Er trennt exakte Versionen von
unvollständig geprüften Lizenz- und Sicherheitsmetadaten.

Statuswerte:

- `Verified`: Version und direkte Quelle sind in Manifest/Lock belegt.
- `Partial`: Version oder Pfad belegt, aber transitiver, Lizenz-, Notice- oder
  Binärkontext fehlt.
- `Unknown`: im verfügbarem Nachweis nicht aufgelöst.
- `Blocked`: Abhängigkeit darf vor weiterer Herkunfts-/Rechteprüfung nicht
  migriert oder verteilt werden.

Am 2026-12-29 waren lokal `Python 3.12.3`, `Cargo 1.100.1`, `Node 24.22.1`
und die vorhandene Mermaid-Validierung verfügbar. `cargo metadata`,
`cargo license`, `cargo deny`, `pip-licenses`, `pip-audit`, `syft`,
`cyclonedx-py` und `trivy` wurden im aktuellen R0-Repository nicht
als eingerichtete Audit-Werkzeuge gefunden. Da SecureLifeLedger bewusst keinen
Legacy-Quellbaum enthält, wurde keine Dependency-Auflösung gegen lokale
`node_modules`, virtuelle Python-Umgebungen oder unvollständige Cargo-Workspaces
vorgegaukelt.

## Direkte Python-Laufzeitabhängigkeiten

Quelle: [`backend/pyproject.toml`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/pyproject.toml).
Exakte Versionen: [`requirements-test.lock.txt`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/requirements-test.lock.txt),
aufgelöst für CPython 3.12.3 und mit SHA-256-Artefakthashes versehen.

| Abhängigkeit | Exakte Version | Typ / Herkunft | Lizenz / Verteilung | Advisory-/Nachweisstatus |
| --- | ---: | --- | --- | --- |
| [argon2-cffi](https://pypi.org/project/argon2-cffi/25.1.0/) | 25.1.0 | direkt, PyPI, Runtime | Registry-SPDX `MIT`; native Bindings `cffi`, Notice-Dateien aus Artifact noch zu prüfen | `Partial`; keine `pip-audit`-Ausführung am Legacy-Stand |
| [cryptography](https://pypi.org/project/cryptography/46.0.7/) | 46.0.7 | direkt, PyPI, Runtime | Registry-SPDX `Apache-2.0 OR BSD-3-Clause`; potenziell native OpenSSL/Rust-Anteile | `Blocked` bis Binär-/Notice- und Security-Nachweis |
| [FastAPI](https://pypi.org/project/fastapi/0.168.3/) | 0.168.3 | direkt, PyPI, Runtime | Registry-SPDX `MIT`; Source/Wheel | `Partial` |
| [fido2](https://pypi.org/project/fido2/2.3.0/) | 2.3.0 | direkt, PyPI, Runtime | Registry-Classifier nennt Apache, BSD und MPL-2.0; exakte file-level-Zuordnung offen | `Partial`; Plattform-/Authenticator-Abdeckung separat |
| [pyotp](https://pypi.org/project/pyotp/2.12.5/) | 2.12.5 | direkt, PyPI, Runtime | Registry-SPDX `MIT`; Source/Wheel | `Partial` |
| [uvicorn](https://pypi.org/project/uvicorn/0.58.0/) | 0.58.0 | direkt, PyPI, Runtime, Extra `standard` | Registry-SPDX `BSD-3-Clause`; Source plus native Optionen | `Partial` |
| [httpx](https://pypi.org/project/httpx/0.29.0/) | 0.29.0 | optional Test | PyPI-Klassifizierung `BSD`; License-Datei offen | `Partial` |
| [PyYAML](https://pypi.org/project/PyYAML/6.0.5/) | 6.0.5 | optional Test | Registry `MIT`; potenziell native C-Erweiterung | `Partial` |
| [pytest](https://pypi.org/project/pytest/8.4.2/) | 8.4.2 | optional Test | Registry `MIT`; Test | `Partial` |

Der Manifest-Versionsbereich und die Lockversion sind getrennte Befunde. Eine
spätere Auflösung darf nicht allein aus den unteren/oberen Grenzen abgeleitet
werden.

## Aufgelöste relevante Python-Transitive

Zusätzlich zum oben aufgeführten Lock enthält der Test-Lock folgende exakt
resolved Pakete:

| Funktion | Pakete (Version) |
| --- | --- |
| FastAPI/Pydantic | annotated-doc 0.0.7, annotated-types 0.8.0, pydantic 2.14.4, pydantic_core 2.50.5, starlette 1.11.2, typing-inspection 0.4.5, typing_extensions 4.16.0 |
| HTTP/TLS/Telemetrie | anyio 4.16.0, certifi 2026.11.20, h11 0.16.0, httpcore 1.0.9, httptools 0.9.0, idna 3.22, opentelemetry-api 1.46.2, websockets 17.4 |
| Kryptografie/Argon2 | argon2-cffi-bindings 26.2.0, cffi 2.1.1, pycparser 3.12 |
| Uvicorn `standard` | click 8.5.1, colorama 0.4.6 (Windows), python-dotenv 1.2.4, uvloop 0.24.0 (Nicht-Windows), watchfiles 1.3.0 |
| Test/Build-Hilfen | iniconfig 2.3.1, packaging 26.4, pluggy 1.7.0, Pygments 2.21.0 |

Für diese Einträge gilt `Partial`: Pfad, Version und Plattformmarker sind im
Lock belegt, aber Lizenzdatei, Copyright, Notice, Art der nativen
Binärverteilung und Advisory-Abgleich pro Paket fehlen.

## Python-Build- und Packaging-Abhängigkeiten

| Gruppe | Exakte Versionen und Quelle | Status |
| --- | --- | --- |
| Build-Lock | [`requirements-build.lock.txt`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/requirements-build.lock.txt): pip 24.0, setuptools 80.9.0, wheel 0.45.1 | `Verified`; Lizenzen/Notices `Partial` |
| Packaging-Lock | [`requirements-package.lock.txt`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/requirements-package.lock.txt): altgraph 0.17.5, packaging 26.4, pefile 2024.8.26, pyinstaller 6.22.3, pyinstaller-hooks-contrib 2026.11, pywin32-ctypes 0.2.3, setuptools 80.9.0 | `Verified` exakte Versionen/Hashes; Windows-only Marker beachten; Lizenzen `Partial` |

## Rust, MDK, Nostr und Marmot

Die [Host-Manifestdatei](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/marmot-host/Cargo.toml)
führt Workspace-Abhängigkeiten. Das Hostverzeichnis besitzt keinen eigenen
`Cargo.lock`; [`build.sh`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/marmot-host/build.sh)
kopiert den Host in MDK. Deshalb ist der MDK-Commit die maßgebliche
Buildwiederherstellung für diese Abhängigkeitskette.

| Komponente | Exakte Herkunft / Version | Typ und Verteilung | Lizenz-/Nachweisstatus |
| --- | --- | --- | --- |
| LifeLedger Marmot Host | eigener Crate 0.1.0, am LifeLedger-Referenzcommit | direktes Rust-Binary, statisch/dynamisch nach Plattform | Rechte: `AGPL-3.0-only` beansprucht; `LEGAL_REVIEW_REQUIRED` |
| marmot-protocol/mdk | Git, Commit `64d29df981a28d20c9280ecf49edb779ec225d73` | externer Workspace, Runtime/Build/Tests | Workspace deklariert MIT; Copyright/Permission Notice übernehmen; transitive Lizenzen `Partial` |
| marmot-account, marmot-app, cgka-traits | MDK-Workspace-Pakete | direkt aus Sicht des Hosts, transitiv in MDK | MDK-MIT indiziert; vollständige Dateilizenzen/Notices `Partial` |
| nostr | Git-gepinnt 0.45.7 im MDK-Lock | direkt, Runtime, Git source | Lizenz/Upstream-Revision und Notices `Partial` |
| nostr-sdk | Git-gepinnt 0.45.6 im MDK-Lock | direkt, Runtime, Git source | Lizenz/Upstream-Revision und Notices `Partial` |
| OpenMLS | 0.10.0-rc.1 im MDK-Lock | transitiv über `marmot-app → marmot-session → cgka-engine` | Lizenz, native Features, Release-Kandidatenrisiko `Partial` |
| Tokio | 1.52.1 im MDK-Lock, Mehrthread-Runtime | direkt, Runtime | Registry-Lizenz `MIT`; Version `Verified`, Artifact-Notice `Partial` |
| serde / serde_json | 1.0.228 / 1.0.157 im MDK-Lock | direkt, Runtime | Registry-Lizenz `MIT OR Apache-2.0`; Version `Verified`, Artifact-Notice `Partial` |
| thiserror / zeroize / hex | `thiserror` 1.0.69 und 2.0.18, jeweils mit passendem `thiserror-impl`; zeroize 1.9.0; hex 0.4.3 | direkt, Runtime; mehrere thiserror-Majorversionen im Graph | Registry: thiserror/hex `MIT OR Apache-2.0`; zeroize `Apache-2.0 OR MIT`; Version `Verified`, Parentpfad und Artifact-Notices `Partial` |
| nostr-relay-builder / tempfile | 0.44.0 / 3.27.0 im MDK-Lock | direkt, Test | Registry: `MIT` bzw. `MIT OR Apache-2.0`; Version `Verified`, Artifact-Notice `Partial` |
| sqlcipher-src | 4.20.0 im MDK-Lock | transitiv/native Build, MDK-Kontext | anders als LifeLedger-SQLCipher 4.17.0; Lizenz, OpenSSL-Bündelung und Binärinhalt `Blocked` |

Eine eigenständige LifeLedger-`Cargo.lock` existiert für den Host nicht. Der
vollständige MDK-Lock enthält deutlich mehr Pakete, als der Audit hier sicher
Lizenz- und Notice-seitig auflösen konnte. Vor Verteilung ist ein vollständiger
Cargo-Graph (`cargo metadata --locked` / zugelassener SBOM-Generator) am
genannten MDK-Commit nötig.

## SQLCipher, OpenSSL und native Toolchain

[`backend/toolchain/sqlcipher.json`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/toolchain/sqlcipher.json)
belegt:

| Native Komponente | Exakte Version/Herkunft | Verteilung / Lizenzstatus |
| --- | --- | --- |
| SQLCipher | 4.17.0, Commit `810db22f575ee7cf94ea96a3e91622b5fcece3dc`, SHA-256 gepinnt | Linux statisch; Windows über VS2022. Quelle, Buildoptionen und Hash belegt; finale Binär-/Lizenzprüfung `Blocked` |
| SQLite | 3.53.3 laut SQLCipher-Toolchain | eingebettet in SQLCipher | Version `Verified`; einzelne Lizenz/Notice `Partial` |
| OpenSSL | 3.0.13, Commit `85cf92f55d9e2ac5aacf92bedd33fb890b9f8b4c`, SHA-256 gepinnt | Linux statisch, Windows shared | Quelle/Build belegt; finale Binary-, Notice- und FIPS-/ABI-Aussage nicht belegt, `Blocked` |
| sqlcipher3 | 0.6.3, PyPI-sdist, SHA-256 gepinnt | Python native Extension, Runtime/Build | `Partial`; Redistribution/Rechte des gebauten Wheels offen |
| Strawberry Perl | 5.40.5.1, MSI, SHA-256 belegt | Windows Build-only | `Partial`; nicht produktiv verteilen, sofern nicht eingebettet |
| NASM / Visual Studio 2022 / Windows SDK | externe Plattform-/Buildwerkzeuge aus Workflow/Manifest | Build-only | Versionen/Produkt-Lizenzen und Komponentengrenzen `Partial`; kein Source-Angebot behaupten |

Ein zweiter, getrennter nativer Kontext ist MDK-`sqlcipher-src 4.20.0` mit
`bundled-sqlcipher-vendored-openssl`. Diese Version darf nicht mit dem
LifeLedger-Backend-Build 4.17.0/3.0.13 vermischt werden.

## Verteilung, Pflichten und Advisories

| Bereich | Vorläufige Pflichtenprüfung | Status |
| --- | --- | --- |
| Copyleft / Source | LifeLedger-Code unter AGPL-only und mögliche modifizierte Kombinationen können Source-/Netzwerkpflichten auslösen. Konkrete Architektur und Verteilung sind vor Aussage erforderlich. | `LEGAL_REVIEW_REQUIRED` |
| Notices / Attribution | AGPL-Text, MDK-MIT-Text, Copyright/Permission Notices sowie Drittkomponenten-Inhalte müssen im tatsächlichen Distribution-Set erhalten bleiben. | `Partial` |
| Patentbestimmungen | Keine belastbare komponentenbezogene Patent-/Kompatibilitätsbewertung durchgeführt. | `LEGAL_REVIEW_REQUIRED` |
| Statische Binärintegration | SQLCipher/OpenSSL/Rust/Python-Bundling kann mehr Komponenten und Quell-/Notice-Pflichten enthalten als ein Manifest allein zeigt. | `Blocked` bis Artefakt-SBOM |
| Bekannte Advisories | Am Legacy-Stand wurde kein reproduzierbarer `pip-audit`, Cargo-Advisory- oder OSV-Abgleich ausgeführt. | `Unknown`, Prüfdatum 2026-12-29 |
| SBOM-Konsistenz | Lock-Hashes und Commit-Pins sind belegt; vollständige Komponentenliste und tatsächliche Binärzusammensetzung fehlen. | `Partial` |

## Reproduzierbare Nacharbeiten

Diese Schritte sind vor einer Übernahme zwingend und müssen an einem isolierten,
freigegebenen Legacy-Checkout ausgeführt werden:

1. Python-Locks mit `pip install --require-hashes --dry-run` gegen eine
   geplante CPython-/Plattformmatrix verifizieren.
2. Python-Lizenzen und Advisory-Nachweise mit versionierten,
   repositoryweit eingerichteten Tools erzeugen und Artefakttexte aufbewahren.
3. MDK am Commit `64d29df` auschecken, Host einfügen und
   `cargo metadata --locked --format-version 1` sowie einen Cargo-Defizitcheck
   für Lizenzen und Advisories ausführen.
4. Build nur in der dokumentierten SQLCipher/OpenSSL-Toolchain reproduzieren;
   Source-, Linkage-, Symbols- und Notice-Inhalt des konkreten Binarys erfassen.
5. CycloneDX- oder SPDX-SBOM für Source und jedes Distribution-Artifact erzeugen;
   auf identische exakte Versions-/Commit-Pins und Hashes prüfen.
6. Ergebnisse durch Menschen im Rechts- bzw. Security-Scope bewerten. Ein Tool
   oder grüner Scan erteilt keine Freigabe.

