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
- **R0-Isolationsassessment:** `PASS` im R1-Isolationsscope gemäß
  [ADR 0013](../adr/0013-r0-r1-lizenz-und-freigabephasen.md). Herkunft,
  Commit, Quarantäne und technische Kandidatengrenzen sind dokumentiert.
- **Aggregiertes G0-05-Gate:** `PARTIAL`; die nachfolgenden Rechte-, Notice-,
  Kandidaten- und Securityentscheidungen sind nicht erfüllt.
- **Migrations-/Distributionsstatus:** `BLOCKED`. Eine tatsächliche Übernahme
  erfordert je Kandidat Rechts-/Notice-, SBOM- und unabhängige
  Security-Nachweise sowie Daniels Kandidatenentscheidung.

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

Das R0-/R1-Isolationsassessment dieses Inventars ist `PASS`, das aggregierte
G0-05-Gate bleibt jedoch `PARTIAL`. Das Inventar ist keine Migrationsfreigabe. Der
Maintainerentscheidungsbogen steht in
[`g0-05-maintainer-decision.md`](g0-05-maintainer-decision.md); die
komponentenbezogenen Übergabe- und Ausschlussfragen stehen im
[`legal-review-dossier.md`](legal-review-dossier.md). Verwiesen wird
auf Issue #21 für die qualifizierte Rechtsprüfung und die G0-04/G0-05-
Kandidatenentscheidung sowie auf die historischen Issues #8/#9. Die G0-05-
Bewertung wird in der einzigen R0-Phasenentscheidung berücksichtigt. Dieses
Dokument wählt keine Projektlizenz und beansprucht keine Rechte am Legacy-Code;
die separate Repository-Lizenz steht in [`LICENSE`](../../LICENSE).
