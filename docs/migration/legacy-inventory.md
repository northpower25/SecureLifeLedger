# Legacy-Inventar

## Untersuchungsstand

- Quelle: [northpower25/LifeLedger](https://github.com/northpower25/LifeLedger),
  Branch `main`, Commit
  [`5b703d54cab68a9f6ce818089e83441fe1c48a2e`](https://github.com/northpower25/LifeLedger/commit/5b703d54cab68a9f6ce818089e83441fe1c48a2e),
  lesend untersucht. Keine produktiven Komponenten oder Daten kopiert.
- Legacy-`LICENSE`: AGPL-3.0. Rechte, weitere Lizenzdateien, transitive
  Abhängigkeiten und Vereinbarkeit mit einer noch zu wählenden neuen
  Projektlizenz müssen vor Übernahme rechtlich geprüft werden.
- Die folgenden Links referenzieren denselben Commit. Quellcode und Testfälle
  wurden gelesen, aber nicht ausgeführt. Die Übersicht ist eine Stichprobe,
  keine vollständige Sicherheitsprüfung oder Produktionsfreigabe.

## Code, Abhängigkeiten und Tests

| Bereich | Geprüfte Quellen | Feststellung und Grenze |
| --- | --- | --- |
| Nostr und Sync | [`nostr_sync.py`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/lifeledger/nostr_sync.py), [`sync_protocol.py`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/lifeledger/sync_protocol.py) | Python-Integration mit Eventverarbeitung, Outbox, Geräte- und Kompatibilitätszustand; keine Aussage über allgemeine Interoperabilität. |
| Marmot-Host | [`Cargo.toml`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/marmot-host/Cargo.toml), [`two_devices.rs`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/marmot-host/tests/two_devices.rs) | Rust-Binärprogramm mit Workspace-Abhängigkeiten `marmot-account`, `marmot-app`, `nostr`, `nostr-sdk`; Build verwendet einen separat gepinnten MDK-Workspace. Zwei-Geräte-Test nutzt einen In-Memory-Secret-Store, keinen Nachweis für Windows-Schlüsselspeicher. |
| Sync-Regression | [`test_nostr_sync.py`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/tests/test_nostr_sync.py) | Testfälle u. a. für Kopplung, erneute Kopplung, Outbox-Wiederholung, Widerruf und lokales Zurücksetzen; teils mit Fake-Host. Tests sind kein Nachweis für echte Relays oder Betriebsfähigkeit. |
| Identity und Anmeldung | [`identity_store.py`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/lifeledger/identity_store.py), [`passkey_verification.py`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/lifeledger/passkey_verification.py), [`totp.py`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/lifeledger/totp.py), [`windows_login.py`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/lifeledger/windows_login.py) | Implementierungen vorhanden; Benutzername und bisheriges Anmeldeverfahren, Recovery und Geräteschutz müssen durch weitere konkrete End-to-End-Charakterisierung getrennt belegt werden. |
| Auth-Tests | [`test_identity_store.py`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/tests/test_identity_store.py), [`test_passkey_verification.py`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/tests/test_passkey_verification.py), [`test_windows_login.py`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/tests/test_windows_login.py) | Fälle für Windows-Hello-Bindung, TOTP, Passkey und fehlgeschlagene Anmeldung vorhanden; teils simulierte Plattform, kein Nachweis auf echter Hardware. |
| Python-Abhängigkeiten | [`pyproject.toml`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/pyproject.toml) | Python ≥ 3.12; u. a. `argon2-cffi`, `cryptography`, `fido2`, `pyotp`, FastAPI, Uvicorn; Testabhängigkeit pytest. Angegebene Bereiche sind keine verifizierte vollständige Stückliste. |

`WindowsLogin.authenticate` prüft die Hello-Challenge und je nach Richtlinie
TOTP beziehungsweise Passkey-Faktoren vor der Sitzungsausgabe. Der
[`crypto.py`](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/backend/lifeledger/crypto.py)
enthält Passwort-Hash-Hilfsfunktionen; ein Benutzername-/Passwort-Loginhandler
wurde bei der Stichprobe nicht gefunden. Der
[API-Vertrag](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/specifications/contracts/contract_api_v1.md)
kennzeichnet den betreffenden Login als Beispiel, nicht als aktuell
exponierten Flow. `IdentityStore` enthält Export und Wiederherstellung von
Identitäts-Backupzustand; dies belegt weder Recovery-Codes noch eine
vollständige Konto-Recovery.

Der [dokumentierte Implementierungsstand](https://github.com/northpower25/LifeLedger/blob/5b703d54cab68a9f6ce818089e83441fe1c48a2e/docs/implementation/ist-stand-nostr-marmot.md)
benennt unter anderem offene Interoperabilität und keine garantierte
Hintergrundsynchronisation bei geschlossener App. Eine vollständige
Abhängigkeits-, Lizenz- und Sicherheitsprüfung bleibt offen.
