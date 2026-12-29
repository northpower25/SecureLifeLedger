# Legacy-Herkunfts- und Rechteinventar

Die konsolidierte Entscheidung steht in der
[Legacy-Migrationsmatrix](LEGACY_MIGRATION_MATRIX.md). Abhängigkeiten und
reproduzierbare Lockstände stehen im
[Abhängigkeits-/SBOM-Bericht](legacy-dependency-sbom-report.md).

## Untersuchungsrahmen

- **Quelle:** [`northpower25/LifeLedger`](https://github.com/northpower25/LifeLedger)
  am Commit
  [`5b703d54cab68a9f6ce818089e83441fe1c48a2e`](https://github.com/northpower25/LifeLedger/commit/5b703d54cab68a9f6ce818089e83441fe1c48a2e).
- **Methode:** GitHub-Git-, Datei-, Manifest- und Lockfile-Lektüre; keine
  produktive Codeübernahme, kein Aufbau eines verteilbaren Legacy-Artefakts.
- **Evidenzklassen:** `Verified` = am genannten Commit oder in verlinkter
  Historie direkt belegt; `Indiz` = technische Ableitung, kein abschließender
  Nachweis; `Unknown` = nicht ermittelt. Rechte sind trotz technischer Evidenz
  erst nach qualifizierter Prüfung freigabefähig.
- **Regressionsevidenz:** Issue #8 nennt 90 bestandene und einen übersprungenen
  Test. Der [versionierte Ausführungsbericht](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/docs/implementation/functional-baseline/test-execution-report.md)
  am Referenzcommit meldet `323 passed, 5 skipped, 0 failed`; der
  [Reviewbericht](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/docs/implementation/functional-baseline/review-report.md)
  bestätigt diesen Bericht. Die Tests wurden im Rahmen dieses Audits nicht
  erneut ausgeführt; die Diskrepanz bleibt offen. Beide Zahlen sind als
  Rückschrittsschutz, nicht als Security- oder Rechtsfreigabe zu verwenden.
  Der DPAPI-Test bleibt separat offen.

## Priorisierte Komponenten

| Kandidat | Repository, Pfad und Einstieg | Funktion / Historiennachweis | Herkunftsstatus |
| --- | --- | --- | --- |
| Nostr-Sync/Eventbus | [`app.py`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/lifeledger/app.py), [`nostr_sync.py`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/lifeledger/nostr_sync.py), [`sync_protocol.py`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/lifeledger/sync_protocol.py) | API registriert Sync; Koordinator enthält Pairing, Outbox, Replay, Widerruf und Kompatibilitätszustände. Ursprungs-/Änderungscommits, darunter PR-Historie #33, sind im Repository sichtbar. | `Verified` Pfad und Funktion; Rechte `Blocked` |
| Marmot-Bridge und Host | [`marmot_bridge.py`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/lifeledger/marmot_bridge.py), [`backend/marmot-host`](https://github.com/northpower25/LifeLedger/tree/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/marmot-host) | Python startet die Rust-Binärdatei; JSON-Zeilenprotokoll als IPC. Host wurde mit Commit [`b1b469d`](https://github.com/northpower25/LifeLedger/commit/b1b469df9b84d140d08eeca194adb64ac990aef9) hinzugefügt. | `Verified` Pfad; externes MDK separat |
| Geräteidentität / -freigabe | [`causal_device_identity.py`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/lifeledger/causal_device_identity.py), [`causal_device_approval.py`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/lifeledger/causal_device_approval.py) | Lokale Ed25519-Identität und explizite Gerätefreigaben. Relevante Historie enthält Commit [`6f80a99`](https://github.com/northpower25/LifeLedger/commit/6f80a99c01b4dd691de10824e01cfaf5abad5fc9). | `Verified` Pfad und Funktion; Rechte `Blocked` |
| Windows-Schlüsselschutz | [`windows_key_wrapper.py`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/lifeledger/windows_key_wrapper.py) | DPAPI-geschützter Schlüsselpfad, auf Nicht-Windows nicht verfügbar. Echter Windows-/DPAPI-Test nicht im Audit erneut ausgeführt. | `Verified` Implementierung; Plattformnachweis `Unknown` |
| Identity Storage / Recovery | [`identity_store.py`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/lifeledger/identity_store.py) | Export, Wiederherstellung und Credential-Lifecycle. Recovery-Änderungen u. a. in [`56efcde`](https://github.com/northpower25/LifeLedger/commit/56efcde84c66164081e6dab014c2155ae346bdda), [`97cb3d0`](https://github.com/northpower25/LifeLedger/commit/97cb3d06994b34f5fcd500e79c1f9a0bcdcb70ac). | `Verified` Pfad; vollständige Recovery `Partial` |
| Passkeys | [`passkey_verification.py`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/lifeledger/passkey_verification.py), [`windows_passkey.rs`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/frontend-desktop/src-tauri/src/windows_passkey.rs) | Verifikationsprimitive und native Tauri-Anbindung. Integration: [`17e44bc`](https://github.com/northpower25/LifeLedger/commit/17e44bc12bb515d0b8a88a86c9a1b6070193893c), PR #27. | `Verified` Primitive; vollständiger Login `Unknown` |
| Windows Hello / Login | [`windows_login.py`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/lifeledger/windows_login.py), [`windows_hello.rs`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/frontend-desktop/src-tauri/src/windows_hello.rs) | Hello-Bindung plus TOTP-/Passkey-Policy und Sitzungsausgabe. | `Verified` Implementierung; echte Hardware `Unknown` |
| TOTP | [`totp.py`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/lifeledger/totp.py) | TOTP-Erzeugung/-Prüfung und Integration in den Login. | `Verified`; Security `Pending` |
| Benutzername/Passwort | [`crypto.py`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/lifeledger/crypto.py), [API-Vertrag](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/specifications/contracts/contract_api_v1.md) | Passwort-Hash-Hilfen vorhanden; im priorisierten Bestand wurde kein vollständiger Benutzername-/Passwort-Endpunkt belegt. Der Vertrag kennzeichnet einen Login als Beispiel. | `Unknown`, nicht als entfernt oder funktionslos bewerten |

## Git- und Contributor-Herkunft

| Nachweis | Befund | Reichweite |
| --- | --- | --- |
| Referenzcommit | Merge von [PR #36](https://github.com/northpower25/LifeLedger/pull/36); Commit-Autor `northpower25`. | `Verified` Metadaten, nicht vollständige Rechtekette |
| Geräte/Nostr-Historie | [PR #33](https://github.com/northpower25/LifeLedger/pull/33) und Commits wie `6f80a99`; mehrere Commit-Trailer nennen `copilot-swe-agent[bot]` als Co-Autor. | `Verified` technische Historie |
| Identität/MFA-Historie | [PR #27](https://github.com/northpower25/LifeLedger/pull/27), Commits `17e44bc`, `01691dc`, `56efcde`; Autor `northpower25`, teils Copilot-Co-Autor-Trailer. | `Verified` technische Historie |
| Rechtezuordnung | Aus Repository-Eigentum, Commit-Autorenschaft oder Bot-Trailern folgt keine vollständige Urheber- oder Nutzungsrechtebewertung. | `LEGAL_REVIEW_REQUIRED` |
| Contributor-Vereinbarungen | Am untersuchten Stand wurde keine DCO-/CLA-/Assignment-Datei als belastbarer Rechtevertrag identifiziert. | `Unknown / Partial`; Maintainer muss bestätigen, ob externe Vereinbarungen bestehen |

## Copyright, Lizenzen und Notices

| Gegenstand | Verifizierter Befund | Pflicht bei späterer Migration |
| --- | --- | --- |
| LifeLedger-Root | [`LICENSE`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/LICENSE) enthält den Text der AGPL-3.0; das [`README`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/README.md) nennt `AGPL-3.0-only`. | Lizenztext und anwendbare Versionsangabe unverändert erfassen; keine stillschweigende Umlizenzierung |
| FSF-Copyright im Lizenztext | `Copyright (C) 2007 Free Software Foundation, Inc.` betrifft die Lizenzurkunde. Es ist keine vollständige Autorentabelle für LifeLedger-Code. | Lizenztext beibehalten, nicht als Anwendungscode-Copyright umdeuten |
| MDK | Externer Checkout [`marmot-protocol/mdk@64d29df981a28d20c9280ecf49edb779ec225d73`](https://github.com/marmot-protocol/mdk/tree/64d29df981a28d20c9280ecf49edb779ec225d73) deklariert Workspace-MIT und enthält `Copyright 2024-2026 Internet Privacy Foundation`. | MIT-Lizenz und Copyright/Permission Notice bei Verteilung übernehmen; transitive Komponenten separat prüfen |
| Vendored/generierter Code | Host wird in den MDK-Workspace kopiert; Cargo-Lock wird nicht im Host-Verzeichnis geführt. Die Quellen des gesamten Baums wurden nicht binäranalytisch auf vendorte, erzeugte oder eingebettete Bestandteile geprüft. | Vollständige Quellen-/Artefaktanalyse vor einem Build bleibt `Blocked` |
| Binärartefakte | Der Windows-Workflow baut Sidecar, Marmot-Host und Installer; konkrete ausgelieferte Binärinhalte wurden nicht heruntergeladen oder inventarisiert. | Artefakt-SBOM, Symbol-/Notice- und Binärherkunftsprüfung vor Verteilung |

## Fremdcode und technische Indizien

- [`build.sh`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/marmot-host/build.sh)
  kopiert den Host in einen externen MDK-Checkout und übernimmt dessen
  Workspace-Patches sowie `Cargo.lock`. Das ist ein direkter externer
  Build-Kontext, kein vendorter MDK-Quellbaum im untersuchten Host-Verzeichnis.
- Das MDK verwendet Git-Abhängigkeiten/Patches und native OpenSSL-/SQLCipher-
  Buildpfade. Deren vollständige transitive Lizenzen sind nicht allein durch die
  MDK-Workspace-Lizenz belegt.
- Der [Windows-Workflow](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/.github/workflows/windows-installer.yml)
  pinnt MDK, Python, SQLCipher, OpenSSL und Installer-Artefakte. Workflow-
  Konfiguration ist nur Buildindiz; sie verifiziert kein konkretes ausgeliefertes
  Binärartefakt.

## Offene Rechtefragen

1. Welche Personen oder Stellen besitzen welche Verwertungs- und Patent-relevanten
   Rechte an LifeLedger-Code, Dokumenten und Copilot-beteiligten Änderungen?
2. Existieren außerhalb des öffentlichen Repositories Contributor-, DCO-, CLA-
   oder Übertragungsvereinbarungen?
3. Darf der `AGPL-3.0-only`-Bestand als solcher oder modifiziert in die später
   gewählte Zielarchitektur übernommen werden, welche Kombinations- und
   Verteilungsfolgen ergeben sich und welche Source-/Notice-Pflichten entstehen?
4. Sind MDK-, Nostr-, OpenMLS-, SQLCipher-, OpenSSL- und alle weiteren
   transitiven Abhängigkeiten mit dem konkreten Zielmodell und der Zielverteilung
   vereinbar?
5. Sind alle Fremd-, vendorten, generierten und binären Bestandteile und deren
   Notices vollständig erfasst?

Diese Punkte sind `LEGAL_REVIEW_REQUIRED`. Keine bestandene technische Prüfung
beantwortet sie.
