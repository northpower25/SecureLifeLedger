<<<<<<< HEAD
# Legacy-Migrationsmatrix

## Untersuchungsbasis und Grenzen

Quelle ist ausschließlich
`northpower25/LifeLedger`, Branch `main`, Commit
`5b703d54cab68a9f6ce818089e83441fe1c48a2e`. Die Quelle wurde im Audit lesend
geklont; kein Code wurde in SecureLifeLedger übernommen. Das Legacy-Repository
enthält eine AGPL-3.0-`LICENSE`, aber die Rechte, Herkunft, Drittkomponenten,
das Ziel-Lizenzmodell und die einzelnen Übernahmebedingungen sind noch nicht
freigegeben.

Die Strategien sind **Bewertungsvorschläge**, keine genehmigten
Migrationsentscheidungen. Erlaubte Werte sind `REUSE_AS_IS`, `REFACTOR`,
`ADAPT`, `REIMPLEMENT_ONLY_IF_JUSTIFIED`, `BLOCKED` und `UNKNOWN`. Eine
`REUSE_AS_IS`-Entscheidung ist nur nach Lizenz-, Sicherheits-,
Kompatibilitäts- und Reviewnachweis zulässig. In R0 gibt es keine solche
Freigabe.

## Ausgeführte Charakterisierung

Der Standardlauf `pip install -e 'backend[test]'` führte zunächst zu drei
Collection-Fehlern, weil `sqlcipher3` nicht Bestandteil des Test-Extras ist.
Der gepinnte Build erzeugte ein SQLCipher3-Wheel, scheiterte anschließend
jedoch in dieser Linux-Umgebung an einer systemweiten Installation unter
PEP 668. Nach isolierter Installation des erzeugten Wheels in ein virtuelles
Environment liefen die priorisierten Dateien
`test_identity_store.py`, `test_passkey_verification.py`,
`test_windows_login.py` und `test_nostr_sync.py` mit **90 bestanden,
1 übersprungen**. Der übersprungene Fall ist der Windows-DPAPI-Test; echte
Windows-Hello-/DPAPI-Hardware wurde nicht geprüft.

Diese Beobachtung bestätigt vorhandenes Verhalten nur am untersuchten Commit
und nur innerhalb der genannten Testumgebung. Sie beweist weder ein
Produktionsfreigabe, noch Windows- oder Relay-Kompatibilität.

## Matrix

| Komponente | Funktion und Zielkomponente | Quellpfade und Einstiegspunkte | Sprache / Abhängigkeiten | Beobachtetes Verhalten und Tests | Migrationsstrategie | Sicherheits-, Kompatibilitäts- und R1-Testbedarf |
| --- | --- | --- | --- | --- | --- | --- |
| Nostr/Marmot-Sync-Adapter | Versionierter lokaler Outbox/Inbox-, Relay- und Paketfluss; Ziel: separater Transportadapter hinter dem lokalen Core-Eventbus | `backend/lifeledger/nostr_sync.py`, `sync_protocol.py`; `install_nostr()`, `apply_event()`, `/api/v1/nostr/sync/*` | Python, FastAPI, Pydantic, `cryptography`; Host: Rust/Marmot/Nostr | Pairing, Outbox, Retry, Inkonsistenz- und Revocation-Fälle in `tests/test_nostr_sync.py`; 60+ relevante Tests im priorisierten Lauf bestanden | REFACTOR | Reales Relay, Paketversionen, Teilausfall, Offline/Wiederverbindung, Neustart, Replay, Konflikte, Größenlimits und Transport-/Core-Grenze gegen Zielvertrag testen |
| Marmot-Host und Nostr-Identität | Nostr-Konten-/Gruppenoperationen und Zwei-Geräte-Kommunikation; Ziel: isolierter Legacy-Host nur nach Adapterfreigabe | `backend/marmot-host/Cargo.toml`, `src/main.rs`, `tests/two_devices.rs`; `Host::handle(...)` | Rust 2024; gepinnter externer MDK-Workspace, `marmot-account`, `marmot-app`, `nostr`, `nostr-sdk`, Tokio | Ein End-to-End-Test mit lokalem Relay prüft NIP-49-Transfer, Geräte-Link, Nachricht und Neustart; In-Memory-Secrets, keine Windows-Hardware | REFACTOR | Herkunft und Patches des MDK-Workspaces inventarisieren; Build reproduzieren; echter Host, Plattform-Schlüsselspeicher, Windows-Build, Relayabweichungen und Abbruchpfade testen |
| Geräte-Kopplung | Explizite Einladung, Prüfung, Annahme/Ablehnung; Ziel: Device-Lifecycle-Modell des Cores | `nostr_sync.py`: `/pairing/offer`, `/invite`, `/accept`, `/decline`; Tests ab `test_pairing_offer_invite_accept_bootstraps_only_pending_authority` | Python; signierte Angebote, Marmot-Bridge, persistierte Zustände | Positivfälle, veraltete Angebote, Fingerprint-Fehler, Bootstrap und Resume vorhanden | REFACTOR | Zeitablauf, fehlerhafte Codes, parallele Kopplung, manipulierte Geräteidentitäten, verlorene Einladung, unterbrochene Persistenz und mehrere Relays negativ testen |
| Entkopplung, Gerätewiderruf und Rotation | Entfernen oder Entziehen eines Geräts und Re-Pairing nach neuer Epoche; Ziel: Autorisierungs- und Revocation-Vertrag | `nostr_sync.py`: `/causal/devices/revoke`, `/devices/remove`, `/pairing/rotate`; persistierter Revocation Marker | Python + lokale SQLite-/Marmot-Zustände | Tests für Revocation, Aufhebung/Rotation, lokale Reset-Reihenfolge, Re-Pairing und geschützte Replay-Reihenfolge | REFACTOR | Offline widerrufene Geräte, Zustellungsinvertierung, verlorene Revocation Events, konkurrierende Widerrufe, lokale Wipe-Grenzen und Wiederkopplung auf echter Host-/Relay-Basis testen |
| Löschung und Datenreset | Lokalen Client erst nach veröffentlichter Revocation löschen; Ziel: sichtbare lokale, Backup-, Geräte- und Relay-Löschzustände | `nostr_sync.py` und Tests `test_local_client_reset_publishes_revocation_before_wipe`, `...keeps_data_when_revocation_cannot_publish` | Python, lokale Dateien/DB und externer Host | Beobachteter Fail-Closed-Pfad behält Daten, wenn Widerruf nicht publiziert werden kann | REFACTOR | Löschereignisse, unterbrochene Wipes, lokale Kopien, Backup-Kopien, bereits empfangene Geräte und Relay-Grenzen getrennt prüfen; keine globale Löschgarantie |
| Konflikte, Replay und Wiederaufnahme | Kausale Events, Duplikate, Outbox und Quarantäne; Ziel: versionierter Sync-/Konfliktvertrag | `nostr_sync.py`, `causal_*`-Module, `sync_protocol.py`; `apply_event()`, `_sync_once()` | Python, versionierte JSON-/DB-Zustände, Ed25519 | Tests für Duplikate, Konflikte, Outbox-Fehler, Wiederholung und Revocation während Publikation; Teil des grünen Laufs | REFACTOR | Zustands- und Nachrichtenformate versionieren; Event-Ordnung, Reconnect nach Crash, konkurrierende Änderungen, alte Clients, Wiederholung und Teilimport absichern |
| Benutzername, Passwort und Recovery-Anmeldepfad | Lokaler Owner-Zugang, Passwort-/Recovery-Credential und Session; Ziel: lokale Identity-Komponente getrennt von Nostr-Transport | `backend/lifeledger/app.py` (`/api/v1/owner/*`), `crypto.py::hash_password/verify_password`, `database.py`; `test_api.py` | Python ≥ 3.12, FastAPI, Argon2, `cryptography`, SQLCipher | Direkte Suche findet Passwort-Setup, Unlock, Passkey-Login mit Passwort als DEK-Wrapper, Recovery-Secret und Session-Endpunkte. Ein Benutzername als Loginidentifier wurde nicht belegt; `display_name` ist kein nachgewiesener Anmelde-Schlüssel. Diese API-Testdatei war nicht Teil des priorisierten Vier-Datei-Laufs | UNKNOWN | Den vollständigen althergebrachten Credential-Flow inklusive „Benutzername mit zugehörigem Credential-Verfahren“ in R1 charakterisieren; wenn kein Benutzername-Login existiert, den Unterschied zum vorhandenen lokalen Passwort/Recovery-Wrapper als Kompatibilitätslücke dokumentieren. |
| Passkey | Registrierung, Challenge und Assertion; Ziel: platformfähiger Auth-Adapter | `passkey_verification.py`, `passkey_challenge.py`, `IdentityStore`; `PasskeyCeremonies`, `verify_registration()`, `verify_assertion()` | Python, `fido2`, WebAuthn | 6 isolierte Passkey-Tests liefen grün; Challenge, Origin/RP-ID, User Verification, Counter und Backup-Flags geprüft | ADAPT | Echte Browser-/Authenticator-Kopplung, Windows-Integration, Backup-/Sync-Verhalten, Credential-Entzug, Recovery, Reaktivierung und Origin-Konfiguration prüfen |
| Windows Hello und DPAPI | Lokale Challenge, Schutz der DEK-Hülle und Anmeldung; Ziel: Windows-spezifischer Plattformadapter | `windows_login.py`, `hello_challenge.py`, `windows_key_wrapper.py`; `WindowsLogin.authenticate()` | Python, Windows DPAPI/Hello, Kryptografie-Bausteine | 10 Windows-Login-/API-Tests im priorisierten Lauf grün, ein DPAPI-Test aus `test_identity_store.py` auf Linux übersprungen | ADAPT | Echte Windows-Versionen, Hello-Hardware, DPAPI-Benutzerbindung, gesperrtes Gerät, Key-Rollover, Verlust, Re-Installation und Fehlertelemetrie auf Hardware testen |
| TOTP | Mehrfaktor-Verifikation mit Zeitfenster und Replay-Schutz; Ziel: Authenticator-Schnittstelle | `totp.py::totp_step`, `IdentityStore.consume_totp_step()` | Python, `pyotp`, gespeicherter `last_totp_step` | Gültige/ungültige Codes, Nachbarfenster, Replay, Parallelität und Policy in `test_identity_store.py`/`test_windows_login.py` geprüft | ADAPT | Zeitdrift, mehrere Credentials, Sperrung, Wiederherstellung und Entzug; Recovery darf TOTP-Replay nicht zurücksetzen, ohne sichere Gegenprüfung |
| Identity-Backup und Recovery | Portable Credential-Metadaten, Replay-Counter und Windows-Bindung; Ziel: R2-Backup-/Recovery-Vertrag | `identity_store.py`: `export_backup_state()`, `seal_backup_state()`, `open_backup_state()`, `restore_backup_state()` | Python, AES-GCM-/HKDF-Bausteine aus Legacy, Plattformschutz | Owner-Bindung, Manipulation, Policy, Counter-Monotonie, Merge- und Restore-Grenzen im priorisierten Lauf geprüft | BLOCKED | Schlüssel-, Format-, Recovery- und Migrations-ADR sowie Sicherheitsreview erforderlich; Windows-Bindung über Geräte-/Benutzergrenzen nicht als portable Autorität behandeln |

## Lizenz- und Herkunftsstatus

| Prüfebene | Status | Nachweis und verbleibende Handlung |
| --- | --- | --- |
| Legacy-Root-Lizenz | BELEGT | `LICENSE` am untersuchten Commit ist AGPL-3.0 |
| Zielprojektlizenz | BLOCKIERT | Keine `LICENSE`; Entscheidung offen |
| Einzelne Contributor-/Herkunftsrechte | UNGEKLÄRT | Historie, DCO/CLA, Fremdcode und Urheberhinweise je Kandidat erfassen |
| Python-Abhängigkeiten | TEILWEISE BELEGT | `backend/pyproject.toml` benennt direkte Abhängigkeiten; transitive Lizenzen und Build-SQLCipher fehlen |
| Marmot/Nostr-Abhängigkeiten | UNGEKLÄRT | Gepinnter externer MDK-Workspace, Patches, Herkunft und Kompatibilität prüfen |
| Übernahmeentscheidung | NICHT ERTEILT | Keine Strategie ist genehmigt; jeder Kandidat benötigt separaten Review und Sign-off |

## Migrationsregeln

1. Nur der dokumentierte Legacy-Commit dient als Ausgangsreferenz; Updates benötigen
   einen neuen Diff-, Lizenz- und Regressionstestnachweis.
2. Keine Komponente wird ohne isolierte Tests, Provenienz und Security Review in
   den Ziel-Build übernommen.
3. Nicht belegte Altverhalten werden mit synthetischen Fixtures charakterisiert,
   nicht durch Neuentwicklung vorausgesetzt.
4. Protokoll-, Schlüssel-, Storage- und Identitätsformate bleiben versioniert;
   stille Formatmigrationen sind unzulässig.
5. Nostr/Marmot ist Transport. Identity, Device Trust, Session, Consent und
   lokale Datenautorität bleiben getrennte Verträge.
6. `REIMPLEMENT_ONLY_IF_JUSTIFIED` darf erst gewählt werden, wenn
   Wiederverwendung geprüft und die funktionale sowie sicherheitliche Begründung
   dokumentiert ist.
=======
# Legacy-Migrationsmatrix G0-05

## Zweck und Status

Dieses Dokument ist das verbindliche Indexdokument des R0-Audits G0-05. Es
verdichtet die Evidenz aus dem
[Legacy-Inventar](legacy-inventory.md), der
[Abhängigkeits- und SBOM-Auswertung](legacy-dependency-sbom-report.md) und der
[Wiederverwendungsmatrix](reuse-matrix.md). Es ersetzt weder Rechts- noch
Security-Beratung. Das konsolidierte Übergabedokument für die qualifizierte
Prüfung steht im
[Rechtsprüfungsdossier](legal-review-dossier.md).

- **Prüfstand:** `northpower25/LifeLedger`, `main`,
  Commit
  [`5b703d54cab68a9f6ce818089e83441fe1c48a2e`](https://github.com/northpower25/LifeLedger/commit/5b703d54cab68a9f6ce818089e83441fe1c48a2e)
  vom 2026-12-21.
- **Technischer Prüfstand:** vorhandene Manifeste, Lockfiles, Quellpfade,
  Git-Historie und dokumentierte Baseline wurden lesend geprüft. Es wurde kein
  Legacy-Produktcode übernommen oder in diesem Repository gebaut.
- **Rechte-/Lizenzstatus:** `LEGAL_REVIEW_REQUIRED`; Root-Lizenz des
  Legacy-Repositories: `AGPL-3.0-only`. Das belegt nicht die vollständige
  Rechtekette aller Beiträge und Abhängigkeiten.
- **Security-Status:** `PENDING INDEPENDENT REVIEW`. Issue #8 nennt 90 bestandene
  und einen übersprungenen Test; der im Referenzcommit versionierte
  Ausführungsbericht meldet dagegen 323 bestandene und fünf übersprungene Tests.
  Diese Abweichung wurde nicht still aufgelöst und die Tests wurden hier nicht
  erneut ausgeführt. Beide Angaben sind lediglich Regressionsevidenz, kein
  vollständiger Sicherheitsnachweis. Der Windows-DPAPI-Test bleibt gesondert
  offen.
- **Gate:** `PARTIAL` / `BLOCKED`. Eine spätere G0-05-Entscheidung erfordert
  den dokumentierten Maintainer-Stand; jede tatsächliche Übernahme bleibt
  zusätzlich vom jeweils einschlägigen Rechts- und Security-Gate abhängig.

## Kandidatenmatrix

`Technik` empfiehlt nur einen Migrationsansatz. `Rechte`, `Security` und
`Maintainer` sind getrennte Sperren und dürfen nicht aus `Technik` abgeleitet
werden.

| Kandidat und primärer Einstieg | Technik | Provenienz | Rechte / Lizenz | Security | Qualifizierte Rechtsprüfung | Maintainer | Migration | Begründung |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Verschlüsselter Sync/Eventbus; `nostr_sync.py`, `marmot_bridge.py`, Rust-`main.rs` | `REFACTOR` | `PARTIAL` | `BLOCKED` | `PENDING INDEPENDENT REVIEW` | `REQUIRED – PENDING` | `PENDING` | `BLOCKED` | Funktionalität und Tests vorhanden, aber extern gepinntes MDK, native Abhängigkeiten, echte Relay-/Interoperabilitätsprüfung und vollständige Rechtekette offen. |
| Kopplung; `NostrSyncCoordinator` | `REFACTOR` | `PARTIAL` | `BLOCKED` | `PENDING INDEPENDENT REVIEW` | `REQUIRED – PENDING` | `PENDING` | `BLOCKED` | Pairing- und Reapproval-Pfade sind nachgewiesen; Geräteautorisierung, Fehlerreihenfolge und echtes Zwei-Geräte-System bleiben zu prüfen. |
| Entkopplung und Gerätewiderruf; Sync-/Device-APIs | `REFACTOR` | `PARTIAL` | `BLOCKED` | `PENDING INDEPENDENT REVIEW` | `REQUIRED – PENDING` | `PENDING` | `BLOCKED` | Widerrufslogik und Negativtests vorhanden; Verhalten offline befindlicher Geräte und Wiederaufnahme offen. |
| Wiederkopplung und Epochen; Sync-Protokoll | `REFACTOR` | `PARTIAL` | `BLOCKED` | `PENDING INDEPENDENT REVIEW` | `REQUIRED – PENDING` | `PENDING` | `BLOCKED` | Reapproval-Testpfade vorhanden; konkurrierende Zustände und Neustarts mit echtem Host offen. |
| Outbox, Replay und Konfliktbehandlung; `nostr_sync.py`, `sync_protocol.py` | `REFACTOR` | `PARTIAL` | `BLOCKED` | `PENDING INDEPENDENT REVIEW` | `REQUIRED – PENDING` | `PENDING` | `BLOCKED` | Fake-Host-Regressionen vorhanden; dauerhafte Zustellung, echte Relays und Relaunch-Verhalten nicht belegt. |
| Client-Datenlöschung und Reset; Reset-Sync-Pfad | `REFACTOR` | `PARTIAL` | `BLOCKED` | `PENDING INDEPENDENT REVIEW` | `REQUIRED – PENDING` | `PENDING` | `BLOCKED` | Reihenfolge Widerruf vor Löschung ist dokumentiert; Relay-Kopien, Backups und Wiederherstellung sind nicht garantiert löschbar. |
| Geräteidentität, Freigabe und Schlüssel-Lifecycle; `causal_device_identity.py`, `causal_device_approval.py`, `windows_key_wrapper.py` | `REFACTOR` | `PARTIAL` | `BLOCKED` | `PENDING INDEPENDENT REVIEW` | `REQUIRED – PENDING` | `PENDING` | `BLOCKED` | Ed25519- und DPAPI-Pfade vorhanden; Windows-Hardware/DPAPI und Verlust-/Recovery-Szenarien sind offen. |
| Passkeys; `passkey_verification.py`, Tauri-Binding | `ADAPT` | `PARTIAL` | `BLOCKED` | `PENDING INDEPENDENT REVIEW` | `REQUIRED – PENDING` | `PENDING` | `BLOCKED` | Verifikationsprimitive und Tests vorhanden; kein genereller Login-Endpunkt und Browser-/Authenticator-Kompatibilität offen. |
| Windows Hello; `windows_login.py`, `windows_hello.rs` | `ADAPT` | `PARTIAL` | `BLOCKED` | `PENDING INDEPENDENT REVIEW` | `REQUIRED – PENDING` | `PENDING` | `BLOCKED` | Native Verbindung vorhanden; echter Windows-OS-/TPM-Nachweis und Plattformgrenzen offen. |
| TOTP; `totp.py`, `windows_login.py` | `ADAPT` | `PARTIAL` | `BLOCKED` | `PENDING INDEPENDENT REVIEW` | `REQUIRED – PENDING` | `PENDING` | `BLOCKED` | Implementierung und Wiederholungstests vorhanden; Wiederverwendungsschutz, Recovery und UX-Vertrag prüfen. |
| Identity Storage und Recovery; `identity_store.py`, Backup-/Credential-Pfade | `REFACTOR` | `PARTIAL` | `BLOCKED` | `PENDING INDEPENDENT REVIEW` | `REQUIRED – PENDING` | `PENDING` | `BLOCKED` | Export, Wiederherstellung und Credential-Recovery vorhanden; Gesamtvertrag, Sperrverhalten, Gerätebindung und Formate noch nicht vollständig charakterisiert. |
| Benutzername / bisheriger Loginpfad; API und `crypto.py` | `UNKNOWN` | `UNKNOWN` | `BLOCKED` | `UNKNOWN` | `REQUIRED – PENDING` | `PENDING` | `BLOCKED` | Kein vollständiger Benutzername-/Passwort-Loginhandler im priorisierten Bestand belegt; nur Hash-Hilfen. Keine Freigabe oder entfernte Funktion behaupten. |

## Entscheidungs- und Nachweisprozess

```mermaid
%%{init: {"flowchart": {"htmlLabels": false}}}%%
flowchart LR
  A[Legacy-Quelle<br/>Commit 5b703d54] --> B[Provenienzprüfung<br/>Teilweise belegt]
  B --> C[Lizenz- und Rechteprüfung<br/>BLOCKED / LEGAL_REVIEW_REQUIRED]
  C --> D[Technische Bewertung<br/>REFACTOR, ADAPT oder UNKNOWN]
  D --> E[Security Review<br/>PENDING INDEPENDENT REVIEW]
  E --> F[Maintainer-Entscheidung<br/>PENDING]
  F --> G[Spätere Migration<br/>nicht gestartet]
  C -. fehlende Rechte .-> X[Quarantäne / Fail Closed]
  E -. sicherheitskritische Lücke .-> X
  F -. Ablehnung .-> X
```

Das Diagramm zeigt den tatsächlichen Auditstand: Die Rechteprüfung und die
unabhängige Security-Prüfung sind nicht abgeschlossen. Kein Pfeil bedeutet
eine bereits erfolgte Freigabe.

## Verteilungsmodelle und Lizenzrisiken

Die folgende Einordnung ist keine Rechtsauslegung und keine Lizenzempfehlung.

| Zielmodell | Vorläufige Bewertung und Prüffrage |
| --- | --- |
| AGPL-3.0-only | Passt zum angegebenen Legacy-Root, löst aber weder fehlende Rechtebeweise noch Kompatibilitäts- und Notice-Pflichten der Drittkomponenten. Netzwerk-Szenarien und modifizierte Versionen sind konkret zu bewerten. |
| AGPL-3.0-or-later | Nur zulässig, wenn die bestehende Rechte- und Lizenzfassung eine spätere Version erlaubt. Der gefundene LifeLedger-Hinweis nennt **only**; daher ohne weiteren Rechtsnachweis `BLOCKED`. |
| Apache-2.0 / MPL-2.0 | Für unabhängig entwickelte, nachweislich abgrenzbare Teile zu prüfen. Diese Möglichkeit kann nicht pauschal auf AGPL-lizenzierten Legacy-Code oder seine Modifikationen angewandt werden. |
| Windows-Desktop | Binär enthält potenziell Python-, Rust-, SQLCipher-, OpenSSL- und Plattformanteile. Statische/dynamische Verteilung, Source-/Notice-Beilagen, Signierung und Auslieferungsartefakt müssen pro Build inventarisiert werden. |
| Mobile / Browser | Legacy-Pfade sind Windows-/Python-/Desktop-geprägt. Portierung, WebCrypto-/Authenticator-Grenzen und DPAPI-Unverfügbarkeit erfordern neue technische und rechtliche Prüfung. |
| NAS / Docker | Lokales Selbsthosting kann AGPL-Netzwerkpflichten und Source-Angebot, Container-Inhalte, Basis-Images sowie native Libraries betreffen. `LEGAL_REVIEW_REQUIRED`. |
| Cloud / optionale Relays | Relay- oder Backendbetrieb kann Interaktion mit modifizierten AGPL-Versionen und weitere Daten-/Betriebsgrenzen auslösen. Architektur und tatsächlich betriebene Komponenten müssen zuerst feststehen. |
| Proprietäre Drittbibliotheken | Kompatibilität und Distributionsrechte sind pro Version, Lizenz und Kopplungsmodell ungeklärt; ungeprüfte Integration bleibt ausgeschlossen. |
| Community-Plugins | Prozess-, API- und Paketgrenze allein beweist keine Lizenztrennung. Kombination, gemeinsame Strukturen, Austausch und Verteilung müssen rechtlich geprüft werden. |

## Gate-Entscheidung

G0-05 wird durch dieses Inventar **nicht** auf `PASS` gesetzt. Der
Maintainerentscheidungsbogen steht in
[`g0-05-maintainer-decision.md`](g0-05-maintainer-decision.md); die
komponentenbezogenen Übergabe- und Ausschlussfragen stehen im
[`legal-review-dossier.md`](legal-review-dossier.md). Verwiesen wird
auf Issue #21 für die qualifizierte Rechtsprüfung und die G0-04/G0-05-
Kandidatenentscheidung sowie auf die historischen Issues #8/#9. Die G0-05-
Bewertung wird in der einzigen R0-Phasenentscheidung berücksichtigt. Dieses
Dokument wählt keine Projektlizenz und erstellt keine `LICENSE`.
>>>>>>> refs/remotes/origin/main
