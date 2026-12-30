# Dossier für die qualifizierte Rechtsprüfung G0-04/G0-05

## Zweck, Stand und Grenzen

Dieses Dossier konsolidiert die technische Evidenz für eine qualifizierte,
unabhängige Rechtsprüfung. Es erteilt selbst weder eine Rechts-, Lizenz-,
Security- noch Migrationsfreigabe.

- **Prüfgegenstand:** priorisierte Legacy-Kandidaten aus
  `northpower25/LifeLedger` am Commit
  [`5b703d54cab68a9f6ce818089e83441fe1c48a2e`](https://github.com/northpower25/LifeLedger/commit/5b703d54cab68a9f6ce818089e83441fe1c48a2e).
- **Prüfdatum der Dossierfassung:** 2026-12-30.
- **Beschluss:** `G0-04-LIC-001-v1`, Status `CONDITIONAL`.
- **Qualifizierte Rechtsprüfung:** `REQUIRED – PENDING`.
- **G0-04:** `BLOCKED`; G0-05: `PARTIAL / BLOCKED`.
- **Produktstrategie:** `AGPL-3.0-only` für nachweislich eigene Core-Komponenten;
  `Apache-2.0` nur für ein unabhängig entwickeltes SDK; kompatible eigene
  Lizenzen für Community-Plugins, jeweils vorbehaltlich tatsächlicher
  Kompatibilität.
- **Technische Vorbereitung:** Dieses Repository enthält keinen übernommenen
  Legacy-Produktcode. Ein technischer `REFACTOR`-/`ADAPT`-Vorschlag ist keine
  Rechte-, Security- oder Distributionsfreigabe.

Die Ausgangsevidenz steht im
[Legacy-Inventar](legacy-inventory.md), im
[Abhängigkeits-/SBOM-Bericht](legacy-dependency-sbom-report.md), in der
[Migrationsmatrix](LEGACY_MIGRATION_MATRIX.md) und im
[Lizenzbeschluss](../governance/g0-04-license-decision.md). Aussagen mit
`QUESTION` oder `LEGAL_REVIEW_REQUIRED` sind bewusst als Prüfungsfragen
formuliert und nicht als Rechtsauslegung.

## Evidenz- und Freigabestatus

| Status | Bedeutung |
| --- | --- |
| `VERIFIED` | Version, Pfad, Commit oder Hash ist am konkret genannten Stand technisch belegt. |
| `PARTIAL` | Ein Teil der Herkunft ist belegt; Rechte-, Notice-, Binär- oder Transitivkontext fehlt. |
| `UNKNOWN` | Kein belastbarer Nachweis im Auditstand vorhanden. |
| `BLOCKED` | Komponente darf vor Klärung nicht migriert oder verteilt werden. |
| `PENDING INDEPENDENT REVIEW` | Unabhängiger menschlicher Review ist erforderlich und liegt nicht vor. |

### Diagramm: Nachweis- und Freigabekette

Das folgende Diagramm zeigt den beabsichtigten Prüfablauf von links nach rechts.
Es bildet den aktuellen, noch nicht freigegebenen Stand ab: Technische Evidenz
gelangt ohne qualifizierten Rechts- und Security-Nachweis nicht in die
Maintainer-Freigabe.

```mermaid
flowchart LR
  Q["Gepinnte Legacy-Quelle<br/>Commit 5b703d54"] --> T["Technische Evidenz<br/>VERIFIED / PARTIAL"]
  T --> R["Rechtekette und Artefakt-SBOM<br/>unvollständig / BLOCKED"]
  R --> L["Qualifizierte Rechtsprüfung<br/>REQUIRED / PENDING"]
  T --> S["Unabhängiger Security-Review<br/>PENDING"]
  L --> M["Maintainer-Entscheidung<br/>je Kandidat und Distribution"]
  S --> M
  M -->|Freigabe mit Bedingungen| I["Separater Migrationsumfang"]
  M -->|offen, widersprüchlich oder negativ| X["BLOCKED / Quarantäne / Ausschluss"]
```

## Komponentenbezogene Rechtekette

Repository, Commit, Autoren und Pfade sind technische Herkunftsevidenz, kein
vollständiger Urheber- oder Nutzungsrechtenachweis. Commit-Autor der
nachgewiesenen LifeLedger-Änderungen ist überwiegend `northpower25`; mehrere
Commits enthalten `copilot-swe-agent[bot]` als Co-Autor-Trailer. Ob daraus,
aus Repository-Eigentum oder aus externen Vereinbarungen ausreichende Rechte
folgen, ist `LEGAL_REVIEW_REQUIRED`.

| Priorisierter Kandidat | Quellpfade und relevante Modifikationen | Lizenz-/Copyright- und Fremdcodekette | Erlaubter Prüfungsumfang jetzt / gesperrter Migrationsumfang |
| --- | --- | --- | --- |
| Nostr-Sync/Eventbus | [`nostr_sync.py`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/lifeledger/nostr_sync.py), [`app.py`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/lifeledger/app.py), [`sync_protocol.py`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/lifeledger/sync_protocol.py); Änderungen in PR #33 und Commits `3c11be2`, `de70f7d`, `49effae`, `c157487` | Root beansprucht `AGPL-3.0-only`; Dateiautorenhinweise und Rechtevereinbarungen `UNKNOWN`. Kopplung an Marmot, Nostr, lokale API, SQLCipher-/Crypto-Kontext und IPC. | Nur lesende Charakterisierung und isolierte, synthetische Tests nach eigener Zulassung. Produktive Übernahme, Distribution und Relizenzierung `BLOCKED`. |
| Marmot-Bridge und Host | [`marmot_bridge.py`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/lifeledger/marmot_bridge.py), [`backend/marmot-host`](https://github.com/northpower25/LifeLedger/tree/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/marmot-host); ursprüngliche Einführung `b1b469d`, Folgeänderungen bis zum Referenzcommit | LifeLedger-Root `AGPL-3.0-only`; externer MDK-Workspace [`64d29df`](https://github.com/marmot-protocol/mdk/tree/64d29df981a28d20c9280ecf49edb779ec225d73) deklariert MIT und nennt `Copyright 2024-2026 Internet Privacy Foundation`. MDK-, Nostr-, OpenMLS-, Git-/Patch- und native Transitive `PARTIAL`. Host wird in MDK kopiert und dessen Lock/Patches verwendet. | Build- und Kopplungsanalyse in isoliertem Checkout zulässig. Jede Übernahme oder Binärverteilung `BLOCKED`, bis MDK-Copyright/Permission Notice, vollständiger Cargo-Graph und resultierende Binärkomponenten geprüft sind. |
| Kopplung, Entkopplung und Gerätewiderruf | `nostr_sync.py`, `sync_protocol.py`, Geräte-APIs; PR #33, u. a. `de70f7d`, `49effae`, `9482c42`, `3c6543d` | Root-Lizenz beansprucht; datei- und funktionsbezogene Rechte, Notices und Beiträge `UNKNOWN`. Abhängigkeiten wie Eventbus und MDK gelten transitiv. | Zustands- und Negativfallanalyse zulässig. Produktiver Lifecycle-Code und ausgelieferte Protokollkombination `BLOCKED`. |
| Wiederkopplung/Epochen, Outbox, Replay und Konflikte | `nostr_sync.py`, `sync_protocol.py`; u. a. `9482c42`, `c157487`, `baa104c` | Root-Lizenz beansprucht; Fremdcode-/Protokollanteile und konkrete Modifikationen nicht vollständig file-level aufgelöst. Testcode und ausgespielte Ereignisformate können eigene Rechte haben. | Dokumentation und synthetische Regression möglich. Persistente oder verteilte Integrationsartefakte `BLOCKED`. |
| Datenlöschung und Reset | Sync-/Reset-Pfad sowie lokale Speicher-APIs im Referenzcommit | Root-Lizenz beansprucht; Storage-/Backup-Komponenten, Python-/native Abhängigkeiten und mögliche Relaykopien sind rechtlich nicht gemeinsam bewertet. | Nur lokale, synthetische Charakterisierung. Distribution von Reset-/Sync-Funktion oder Löschversprechen `BLOCKED`. |
| Geräteidentität, Freigabe und Schlüssel-Lifecycle | [`causal_device_identity.py`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/lifeledger/causal_device_identity.py), [`causal_device_approval.py`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/lifeledger/causal_device_approval.py), [`windows_key_wrapper.py`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/lifeledger/windows_key_wrapper.py); Ursprung u. a. `6f80a99` | Root-Lizenz beansprucht; Ed25519-/Crypto-, Windows-DPAPI- und Plattformrechte nicht pro Datei nachgewiesen. `cryptography`, native OpenSSL-/Windows-Anteile und Wheel-Notices `PARTIAL`. | Lesende Prüfung und separate Threat-Model-Arbeit zulässig. Schlüssel-, DPAPI- oder Gerätefreigabecode produktiv `BLOCKED`. |
| Identity Storage und Recovery | [`identity_store.py`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/lifeledger/identity_store.py); relevante Commits `56efcde`, `780dbba`, `97cb3d0`, `98afa2d` | Root-Lizenz beansprucht; Formate, Backup-/Restore-Bestandteile und Fremdcode `PARTIAL`. Python-Kryptografie und native Storage-/Drittkomponentenkette ungeklärt. | Format- und Kompatibilitätscharakterisierung zulässig. Produktive Recovery- oder Speicherübernahme `BLOCKED`. |
| Passkeys | [`passkey_verification.py`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/lifeledger/passkey_verification.py), [`windows_passkey.rs`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/frontend-desktop/src-tauri/src/windows_passkey.rs); Integration `17e44bc`, Korrektur `268718c` | Root-Lizenz beansprucht; `fido2` nennt gemischte Apache/BSD/MPL-Klassifizierer und benötigt file-level-Zuordnung. Browser-/Plattform- und Tauri-Abhängigkeiten `PARTIAL`. | Primitive und Verträge dürfen isoliert charakterisiert werden. Authentifizierungs- oder Clientintegration `BLOCKED`. |
| Windows Hello / Login | [`windows_login.py`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/lifeledger/windows_login.py), [`windows_hello.rs`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/frontend-desktop/src-tauri/src/windows_hello.rs); Integration u. a. `6606038`, `01691dc` | Root-Lizenz beansprucht; Windows-, Tauri-, Plattform- und native API-Komponenten sowie Notices/Binary-Inhalte `PARTIAL`. | Desktop-/Hardwaretests können nach separat festgelegtem Scope vorbereitet werden. Produktive Authentifizierung `BLOCKED`. |
| TOTP | [`totp.py`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/lifeledger/totp.py), `windows_login.py`; relevante Historie u. a. `38d1c0e`, `92a8c5d` | Root-Lizenz beansprucht; `pyotp` Registry-SPDX `MIT`, Artifact-Notice und Kombination mit Credential-Storage noch `PARTIAL`. | Isolierte Negativ- und Kompatibilitätstests möglich. Login-/Recovery-Integration `BLOCKED`. |
| Benutzername / bisheriger Loginpfad | [`crypto.py`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/lifeledger/crypto.py) und API-Vertrag; kein vollständiger Handler belegt | Herkunft und Funktionsumfang `UNKNOWN`; Root-Lizenz indiziert, reicht jedoch nicht als Dateirechtebeweis. | Keine Übernahme oder Implementierung aus Indizien. Zunächst Bestand und Rechtekette verifizieren. |

## Abhängigkeiten und Notice-Nachweise

Die exakten Versionen und Quellen sind im
[Abhängigkeits-/SBOM-Bericht](legacy-dependency-sbom-report.md) dokumentiert.
Für die Rechtsprüfung sind insbesondere folgende Gruppen und Artefakte
vorzulegen:

| Kette | Konkreter Stand | Offener Nachweis |
| --- | --- | --- |
| Python direkt/transitiv | Lock für CPython 3.12.3, u. a. `argon2-cffi 25.1.0`, `cryptography 46.0.7`, FastAPI 0.168.3, fido2 2.3.0, pyotp 2.12.5, uvicorn 0.58.0 sowie gelistete Transitive | Exakte Lizenzdatei und Copyright/Notice pro Artifact, native Wheels, Plattformmarker, Advisory-Abgleich und Verwendungsbezug. |
| Rust/MDK/Nostr | Host 0.1.0; MDK `64d29df`; Nostr 0.45.7, Nostr-SDK 0.45.6, OpenMLS 0.10.0-rc.1, Tokio 1.52.1 und vollständiger MDK-Lock | `cargo metadata --locked`-Graph, Upstream-Revisionen, file-level-Lizenzen, Copyright, Notice, Patches und tatsächlich gelinkte Komponenten. |
| SQLCipher/OpenSSL Backend | SQLCipher 4.17.0 (`810db22…`) mit SQLite 3.53.3, OpenSSL 3.0.13 (`85cf92f…`), sqlcipher3 0.6.3 | Buildoptionen, statisch/dynamische Linkage, Binärsymbole, Lizenzen/Notices, Patent- und FIPS-/ABI-Aussagen nur soweit sie zum Zielartefakt relevant sind. |
| MDK-native Variante | `sqlcipher-src 4.20.0` mit gebündeltem OpenSSL | Getrennter Graph und Artefakt; nicht mit Backend 4.17.0/3.0.13 zusammenfassen. |
| Packaging/Build | PyInstaller 6.22.3, Python-Build-Locks, Strawberry Perl 5.40.5.1, NASM, VS2022/Windows SDK | Source-/Binary-Scope je Build, Bootstrapped Bundles, eingebettete Ressourcen, Lizenz-/Notices und Frage, welche Buildtools tatsächlich nicht verteilt werden. |
| Contributor und Dokumentation | Commit-Historie und PRs #27/#33 des Legacy-Repositories; keine belastbare DCO-/CLA-/Assignment-Datei identifiziert | Externe Vereinbarungen, Rechteinhaber, Patent-/Lizenzberechtigungen, Dokumentations-, Test- und Copilot-beteiligte Beiträge. |

Für jedes spätere Auslieferungsartefakt werden benötigt:

1. vollständige Source- und Artifact-SBOM;
2. exakte Commit-/Versionspins, Hashes und Plattform;
3. Copyright-, Lizenz-, `NOTICE`- und Änderungshinweise;
4. direkte/transitive Zuordnung und statische/dynamische Linkage;
5. Security-/Advisory-Nachweis mit Datum und Versionsstand;
6. Prüfergebnis, Ausschlüsse und Sign-off auf denselben Stand.

## Prüffragen für die qualifizierte Rechtsprüfung

Die folgenden Fragen sind bewusst als Rechtsprüfungsfragen markiert:

1. **AGPL-Legacy:** `QUESTION` Unter welchen exakt definierten Bedingungen
   dürfen die aufgezählten LifeLedger-Pfade als `AGPL-3.0-only`-Code
   übernommen, modifiziert, kombiniert, weitergegeben oder als Netzwerkdienst
   angeboten werden? Welche Rechte fehlen und welche Source-/Notice-Angebote
   sind für den konkreten Stand erforderlich?
2. **Contributors und Third Parties:** `QUESTION` Welche Rechte und Pflichten
   bestehen an Commit-, Bot-beteiligten, Test-, Dokumentations-, vendorten und
   Drittanbieterbeiträgen? Reichen Commit-Autorenschaft, Repository-Eigentum
   oder eine öffentliche Lizenz für den geplanten Umfang aus, und welche
   externe DCO-/CLA-/Assignment-Evidenz fehlt?
3. **Distributionen:** `QUESTION` Welche Copyright-, Notice-, Source- und
   Installationspflichten sowie möglichen Copyleft-Folgen bestehen für
   Windows-Installer, signierte Mobile-Apps, NAS-/Docker-Images, lokale Dienste,
   optionale Relays und gehostete modifizierte Dienste?
4. **Unabhängiges SDK:** `QUESTION` Wann ist ein von Grund auf unabhängig
   entwickeltes Apache-2.0-SDK rechtlich und technisch vom AGPL-Core abgrenzbar?
   Welche Grenzen gelten für gemeinsame Typen, Header, generierten Code,
   Dokumentation, Tests, Beispiele, ABI/API, Linking und gemeinsame
   Distribution?
5. **Community-Plugins:** `QUESTION` Wann bilden Plugin und Host ein
   kombiniertes Werk oder derivative Bestandteile, und welche Merkmale der
   tatsächlichen Kopplung, gemeinsamen Strukturen, Signierung, Verteilung und
   Nutzung sind entscheidend? Prozess-, Sandbox- oder Paketgrenzen sind dafür
   nicht automatisch hinreichend.
6. **Patente:** `QUESTION` Welche Copyright-, Trademark-, Patent- und
   Patentbeendigungsfragen bestehen komponentenbezogen, insbesondere bei
   Apache-2.0, MPL-2.0, AGPL, MDK/MIT und kryptografischen/nativen
   Abhängigkeiten?
7. **Ausschluss:** `QUESTION` Welche konkreten Komponenten, Builds und
   Distributionen müssen bis zur Rechte- oder Lizenzklärung ausgeschlossen
   bleiben? Bis zur Antwort bleiben alle priorisierten Kandidaten und alle
   nicht vollständig inventarisierten Binär-/Fremdkomponenten `BLOCKED`.

## Offizielle Texte und konkrete Prüfbasis

Maßgebliche Volltexte sind:

- [GNU AGPL Version 3](https://www.gnu.org/licenses/agpl-3.0.en.html)
- [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0)
- [Mozilla Public License 2.0](https://www.mozilla.org/en-US/MPL/2.0/)
- [MDK-Lizenz und Workspace am gepinnten Commit](https://github.com/marmot-protocol/mdk/tree/64d29df981a28d20c9280ecf49edb779ec225d73)
- [LifeLedger-`LICENSE` am Referenzcommit](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/LICENSE)

Die Rechtsprüfung soll dokumentieren, welche Version und welcher Abrufstand
der offiziellen Texte verwendet wurde. Link- oder Scannerergebnisse ersetzen
den Volltext und die konkrete Rechtsanwendung nicht.

## Freigabematrix

`Technik` darf nie allein zu `Migrationsfreigabe` führen. `BLOCKED` und
`UNKNOWN` sind bewusst fail-closed.

| Kandidat | Technische Wiederverwendbarkeit | Provenienz | Lizenzstatus | Security-Review | Qualifizierte Rechtsprüfung | Maintainer-Sign-off | Migrationsfreigabe |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Nostr-Sync/Eventbus | `REFACTOR` | `PARTIAL` | `BLOCKED` | `PENDING INDEPENDENT REVIEW` | `REQUIRED – PENDING` | `PENDING` | `BLOCKED` |
| Marmot-Bridge/Host | `REFACTOR` | `PARTIAL` | `BLOCKED` | `PENDING INDEPENDENT REVIEW` | `REQUIRED – PENDING` | `PENDING` | `BLOCKED` |
| Kopplung/Entkopplung/Widerruf | `REFACTOR` | `PARTIAL` | `BLOCKED` | `PENDING INDEPENDENT REVIEW` | `REQUIRED – PENDING` | `PENDING` | `BLOCKED` |
| Wiederkopplung/Epochen | `REFACTOR` | `PARTIAL` | `BLOCKED` | `PENDING INDEPENDENT REVIEW` | `REQUIRED – PENDING` | `PENDING` | `BLOCKED` |
| Outbox/Replay/Konflikte | `REFACTOR` | `PARTIAL` | `BLOCKED` | `PENDING INDEPENDENT REVIEW` | `REQUIRED – PENDING` | `PENDING` | `BLOCKED` |
| Datenlöschung/Reset | `REFACTOR` | `PARTIAL` | `BLOCKED` | `PENDING INDEPENDENT REVIEW` | `REQUIRED – PENDING` | `PENDING` | `BLOCKED` |
| Geräteidentität/Schlüssel | `REFACTOR` | `PARTIAL` | `BLOCKED` | `PENDING INDEPENDENT REVIEW` | `REQUIRED – PENDING` | `PENDING` | `BLOCKED` |
| Identity Storage/Recovery | `REFACTOR` | `PARTIAL` | `BLOCKED` | `PENDING INDEPENDENT REVIEW` | `REQUIRED – PENDING` | `PENDING` | `BLOCKED` |
| Passkeys | `ADAPT` | `PARTIAL` | `BLOCKED` | `PENDING INDEPENDENT REVIEW` | `REQUIRED – PENDING` | `PENDING` | `BLOCKED` |
| Windows Hello/Login | `ADAPT` | `PARTIAL` | `BLOCKED` | `PENDING INDEPENDENT REVIEW` | `REQUIRED – PENDING` | `PENDING` | `BLOCKED` |
| TOTP | `ADAPT` | `PARTIAL` | `BLOCKED` | `PENDING INDEPENDENT REVIEW` | `REQUIRED – PENDING` | `PENDING` | `BLOCKED` |
| Benutzername/Loginpfad | `UNKNOWN` | `UNKNOWN` | `BLOCKED` | `UNKNOWN` | `REQUIRED – PENDING` | `PENDING` | `BLOCKED` |

## Übergabe an den qualifizierten Prüfer

Mindestens diese versionierten Unterlagen und Nachweise bereitstellen:

- dieses Dossier und `G0-04-LIC-001-v1`;
- `LEGACY_MIGRATION_MATRIX.md`, Inventar, SBOM-Bericht, Wiederverwendungs-
  matrix und offenen Fragen;
- referenzierter LifeLedger-Commit, relevanter Dateibaum, Git-/PR-Historie und
  identifizierte Commit-Autoren/Co-Autor-Trailer;
- interne oder externe Contributor-, DCO-, CLA-, Assignment- und
  Patentvereinbarungen, sofern vorhanden;
- vollständige Python- und Cargo-Auflösung samt Lizenz-, Copyright- und
  Notice-Dateien;
- konkrete Build-, Installer-, Image-, App-, Service- und Source-Artefakte mit
  Hash, Plattform, SBOM, Linkage und Distributionstext;
- dokumentierte SDK-/Plugin-/Core-Grenzen und mindestens je ein reales
  Integrationsbeispiel;
- unabhängige Security-Befunde, soweit für den gewählten technischen Scope
  bereits vorhanden.

## Blocker und Folgeschritte

Die Vorbereitung identifiziert keine weitere unabhängig bearbeitbare
Rechtslücke außerhalb der bereits deduplizierten Entwürfe:

- `R0-G0-04-01`: qualifizierte Rechtsprüfung der bedingten Lizenzstrategie;
- `R0-G0-05-01`: Legacy-Rechtekette, Contributor-Provenienz und Notices;
- `R0-G0-04-02`: Lizenz-, SPDX- und Notice-Implementierung erst nach dem
  Rechtsbefund.

Die vollständigen Entwürfe stehen in
[`R0_ISSUE_DRAFTS.md`](../roadmap/R0_ISSUE_DRAFTS.md). Dieses Dossier legt weder
neue Issue-Nummern noch eine automatische Erstellung oder Schließung fest.
Historische Issues #8 und #9 bleiben als Vorläufer dokumentiert und werden
durch dieses Dokument nicht geschlossen.

## Entscheidung des Maintainers nach Rechtsprüfung

Daniel trägt nach Vorliegen eines qualifizierten, versionierten Prüfergebnisses
je Kandidat und Distribution ein:

- **Prüfbericht / Prüfstelle / Unabhängigkeit / Datum:**
- **geprüfter Commit und exakte Artefakte:**
- **Kandidat:** `FREIGEGEBEN`, `ANGEPASST FREIGEGEBEN`, `QUARANTÄNE` oder
  `AUSGESCHLOSSEN`;
- **freigegebene Distributionen:** Windows / Mobile / NAS-Docker / lokale
  Dienste / Cloud-Relay / Source / Plugin / SDK, einzeln und mit Bedingungen;
- **erforderliche Quellen-, Copyright-, Notice- und Patentmaßnahmen:**
- **Security-Voraussetzungen und erforderlicher unabhängiger Review:**
- **Bedingungen, Restrisiken und Ablaufdatum einer Wiederprüfung:**
- **G0-04-Entscheidung und G0-05-Kandidatenentscheidung:**
- **dauerhafter Sign-off-Nachweis:**

Ohne vollständig ausgefüllten, unabhängigen Rechtsnachweis und menschlichen
Sign-off bleibt jede Zeile in `BLOCKED`.
