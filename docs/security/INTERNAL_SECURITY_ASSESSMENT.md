# Internes Security Assessment und Migrationsentscheidungsvorbereitung

## Ergebnis und Geltungsbereich

**Stand:** 2026-12-31  
**Prüfgegenstand:** `northpower25/LifeLedger@5b703d54cab68a9f6ce818089e83441fe1c48a2e`  
**Ziel:** technische Entscheidungsvorbereitung für R1/R2, nicht Zertifizierung

Dieses Dokument ist der konsolidierte interne Bericht zu Issue #30. Es
verweist auf die vorhandene Test-, Herkunfts-, SBOM-, Lizenz- und
Threat-Model-Evidenz, statt parallele Nachweisstrukturen zu erzeugen. Es
wurden keine Legacy-Produktionsartefakte übernommen, keine echten
Gesundheitsdaten verwendet und keine kryptografischen Verfahren
neuimplementiert.

**Empfehlung: `INTERNAL_ASSESSMENT_COMPLETE` für die isolierte technische
Charakterisierung; `INDEPENDENT_REVIEW_PENDING` für jede Migration,
Produktivintegration und Distribution.**

„Complete“ bedeutet hier, dass die im R1-Scope erreichbare Charakterisierung
mit offenen Befunden und Grenzen dokumentiert ist. Es bedeutet nicht, dass ein
Security-Review durch eine unabhängige qualifizierte Person erfolgt ist.

## Executive Summary

- Die priorisierten Identity-, Nostr/Marmot- und Gerätepfade sind am
  Referenzcommit technisch auffindbar und durch isolierte, synthetische
  Regressionen teilweise charakterisiert.
- Die Regressionen belegen Verhalten einzelner Testpfade, aber weder sichere
  Autorisierung noch Plattform-, Relay-, Hardware-, Recovery- oder
  Distributionssicherheit.
- Eine gültige Nostr-Signatur wird nicht als alleinige LifeLedger-Autorisierung
  freigegeben. Geräteidentität, Benutzeridentität, Berechtigung und Consent
  bleiben getrennte Prüfobjekte.
- `AUTH-004` (Lockout/Rate Limit), echte Windows-Hello-/TPM- und
  Authenticator-Fälle, fremde Windows-Konten, echte Relay-Interoperabilität
  sowie rückwirkende Löschung exportierter Daten sind offen oder nicht
  garantiert.
- Die technische Empfehlung ist `REFACTOR` für Sync, Geräte- und
  Storage/Recovery-Grenzen sowie `ADAPT` für Passkeys, Hello und TOTP. Kein
  Kandidat ist zurzeit `REUSE_AS_IS`; alle bleiben wegen Security-, Rechte- und
  Maintainer-Gates blockiert.

## Prüfmethodik und tatsächlich vorhandene Evidenz

| Methode | Ergebnis | Nachweis / Einschränkung |
| --- | --- | --- |
| Quell- und Historienanalyse | `PASS / PARTIAL` | [Legacy-Inventar](../migration/legacy-inventory.md), Referenzcommit und Pfade; keine produktive Übernahme |
| Threat Modeling / STRIDE | `PASS / PARTIAL` | [Initiales Bedrohungsmodell](../threat-model/initial-threat-model.md); Entwurf, kein Penetrationstest |
| Isolierte Regression | `PASS / PARTIAL` | [Identity-Ergebnisse](../testing/IDENTITY_TEST_RESULTS.md) mit `139 PASS, 2 SKIP, 0 FAIL`; Hardware-/Plattformgrenzen bleiben |
| Nostr-/Lifecycle-Regression | `PASS / PARTIAL` | [Lifecycle-Matrix](../testing/NOSTR_LIFECYCLE_TEST_MATRIX.md); `SYNC-008` bleibt offen, Fake-Host ersetzt kein Relay |
| Dependency-/SBOM-Prüfung | `PARTIAL` | [SBOM-Bericht](../migration/legacy-dependency-sbom-report.md); kein vollständiges Artefakt-SBOM |
| Advisory-Tools | `NOT_RUN` | `pip-audit`, Cargo-Advisory- und OSV-Abgleich am Legacy-Stand sind nicht reproduzierbar eingerichtet |
| Windows-Hello-/TPM-Hardware | `NOT_RUN` | Gehostete Runner sind kein Nachweis für echte Hello-/TPM-Hardware |
| Fremdes Windows-Konto / DPAPI | `NOT_RUN` | Runner-Kontext ist nicht gleich ein zweites reales Konto |
| Fuzzing / Property-based Tests | `NOT_RUN` | Im Repository ist dafür keine bestehende Legacy-Harness dokumentiert |

Die reproduzierbare R1-Ausführung bleibt auf
`python scripts/legacy_bootstrap.py` mit synthetischen Fixtures und
kontrollierter Umgebung begrenzt. Ein lokaler oder CI-PASS ist kein
Security- oder Release-Gate.

## Kandidaten- und Migrationsmatrix

| Kandidat / Quellpfad | Funktionell nachgewiesen | Reife | Regression | Findings | Strategie | Freigabe |
| --- | --- | --- | --- | --- | --- | --- |
| Nostr-Sync/Eventbus: `nostr_sync.py`, `sync_protocol.py`, `marmot_bridge.py` | Pairing, Outbox, Replay- und Widerrufspfade | `PARTIAL` | `PASS / PARTIAL` | `SYNC-001`, `SYNC-002`, `SYNC-003` | `REFACTOR` | `INTERNALASSESSMENTONLY` |
| Geräteidentität/-freigabe: `causal_device_identity.py`, `causal_device_approval.py` | lokale Geräteidentität und explizite Freigaben | `PARTIAL` | `PASS / PARTIAL` | `SYNC-002`, `SYNC-004` | `REFACTOR` | `INTERNALASSESSMENTONLY` |
| Datenlöschung/Reset und Recovery: `identity_store.py`, Reset-Sync | lokale Reset-/Recovery-Reihenfolge | `PARTIAL` | `PASS / PARTIAL` | `SYNC-003`, `AUTH-003` | `REFACTOR` | `INTERNALASSESSMENTONLY` |
| Passkeys: `passkey_verification.py`, Tauri-Binding | synthetische Assertion-/Replay-Prüfung | `PARTIAL` | `PASS / NOT_RUN` | `AUTH-001`, `AUTH-002` | `ADAPT` | `INTERNALASSESSMENTONLY` |
| Windows Hello / DPAPI: `windows_login.py`, `windows_hello.rs`, `windows_key_wrapper.py` | Implementierung und Runner-Kontext | `PARTIAL` | `SKIP / NOT_RUN` | `AUTH-005`, `AUTH-006` | `ADAPT` | `INTERNALASSESSMENTONLY` |
| TOTP: `totp.py`, `windows_login.py` | gültiger, falscher und wiederverwendeter Code | `PARTIAL` | `PASS` | `AUTH-001`, `AUTH-002` | `ADAPT` | `INTERNALASSESSMENTONLY` |
| Benutzername/Passwort: `crypto.py`, API-Vertrag | kein vollständiger End-to-End-Handler belegt | `UNKNOWN` | `NOT_RUN` | `AUTH-007` | `BLOCKED` | `INTERNALASSESSMENTONLY` |

Die vollständige Rechte- und Lizenzbewertung bleibt in
[`LEGACY_MIGRATION_MATRIX.md`](../migration/LEGACY_MIGRATION_MATRIX.md).
Technische Strategien sind keine Rechte- oder Migrationsfreigaben.

## Security-Finding-Register

| ID | Beschreibung, Voraussetzung und Auswirkung | Schweregrad | Nachweis | Status / Abhilfe |
| --- | --- | --- | --- | --- |
| `AUTH-001` | Credential-/Faktorpfade sind getestet; ein gültiger Test darf nicht als allgemeine Autorisierungsfreigabe gelten. | Mittel | Identity-Matrix und Ergebnisse | `NOT_VERIFIED`; Autorisierung, Consent und Benutzer-/Gerätebindung separat prüfen |
| `AUTH-002` | Falsche Credentials, manipulierte Assertions und TOTP-Replay werden abgewiesen; Hardware- und Recovery-Grenzen bleiben offen. | Hoch | `PASS`-Fälle in Identity-Evidenz | `NOT_VERIFIED`; unabhängiger Review plus negative Hardware-/Recovery-Tests |
| `AUTH-003` | Session-Ablauf/Widerruf ist charakterisiert, aber kein vollständiger Session-Fixation-, Recovery- und Faktorverlustnachweis. | Hoch | AUTH-003, REC-001/002 | `OPEN`; Lifecycle-Vertrag und Missbrauchstests ergänzen |
| `AUTH-004` | Kein Lockout-/Rate-Limit-Verhalten am Referenzstand belegt; Credential-Guessing kann dadurch erleichtert werden. | Hoch | `NOT_IMPLEMENTED` in Identity-Matrix | `OPEN`; Policy, Messgrenzen, Recovery und Retest definieren |
| `AUTH-005` | Echte Windows-Hello-/TPM-, Abbruch- und fehlende-Hardware-Fälle fehlen. | Hoch | `HELLO-001/002 = NOT_RUN` | `OPEN`; manuelle Evidenz nach Vorlage und unabhängiger Retest |
| `AUTH-006` | DPAPI im Runner beweist keinen Schutz gegen ein anderes reales Windows-Konto oder Geräteverlust. | Hoch | `DPAPI-002/003`-Grenze | `OPEN`; zweites Konto, Neustart, Verlust und Recovery testen |
| `AUTH-007` | Vollständiger Username-/Passwort-Loginpfad ist am priorisierten Bestand nicht belegt. | Mittel | Legacy-Inventar | `NOT_VERIFIED`; nicht migrieren oder aus Indizien neu behaupten |
| `SYNC-001` | Unbekannte Transporttypen werden ignoriert statt sicher abgelehnt. | Hoch | `SYNC-008` in Lifecycle-Matrix | `OPEN`; fail-closed Parserverhalten implementieren und retesten |
| `SYNC-002` | Eine gültige Nostr-Signatur belegt Authentizität eines Schlüssels, nicht automatisch LifeLedger-Autorisierung oder Consent. | Hoch | Trust-Boundary-/Lifecycle-Evidenz | `OPEN`; Policy-Gate für Benutzer, Gerät, Rolle und Consent |
| `SYNC-003` | Bereits exportierter Klartext oder unerreichbare Relay-/Gerätekopien kann nicht rückwirkend garantiert gelöscht werden. | Hoch | Lifecycle-Matrix und Threat Model | `OPEN`; Statusgrenzen sichtbar machen, keine globale Löschgarantie |
| `SYNC-004` | Offline-Geräte, Wiederverbindung, Epochenwechsel und konkurrierende Zustände sind mit Fake-Host nur teilweise belegt. | Hoch | Nostr-Matrix | `OPEN`; Zwei-Geräte-/Relay-Regression und unabhängiger Review |
| `DEP-001` | Native OpenSSL-/SQLCipher-/MDK-Ketten, Binärinhalt und transitive Lizenzen sind nicht als vollständiges Artefakt-SBOM verifiziert. | Hoch | SBOM-Bericht | `OPEN`; `cargo metadata --locked`, Artefakt-SBOM, Notices und Advisory-Scan |

Kein Finding ist `FIXED` oder `ACCEPTED_BY_MAINTAINER`. Kritische oder hohe
Befunde dürfen erst nach menschlicher Bewertung und dokumentiertem Retest
geschlossen werden.

## Sicherheitsgrenzen und Threat-Model-Ergebnis

```mermaid
flowchart LR
  User["Benutzeridentität"] --> Policy["Core-Policy: Autorisierung + Consent"]
  Device["Geräteidentität"] --> Policy
  Sign["Nostr-Signatur"] --> Authenticity["Authentizität des Schlüssels"]
  Authenticity -. nicht ausreichend .-> Policy
  Policy --> Core["Lokaler Core/Eventbus"]
  Core --> Store["Lokale verschlüsselte Haltung"]
  Core --> Transport["Nostr/Marmot-Transport"]
  Transport --> Relay["Externes Relay<br/>Metadaten / Kopien"]
  Relay -. unerreichbar / exportiert .-> Limits["Keine rückwirkende Löschgarantie"]
  Plugin["Community-Plugin"] -. Capability-Grenze .-> Core
```

Das Diagramm beschreibt Prüfgrenzen, nicht implementierte Garantien. Besonders
zu schützen sind die Trennung von Geräte- und Benutzeridentität,
Authentifizierung und Autorisierung, Klartextverarbeitung und verschlüsselter
Speicherung, lokalem Eventbus und externem Transport sowie Plattformhost und
Plugin.

## Independent-Security-Review-Readiness-Dossier

| Voraussetzung | Status | Fehlender Nachweis |
| --- | --- | --- |
| Kandidat und Referenzcommit | `READY` | keiner; Commit ist fixiert |
| Quellpfade, Historie und Testmatrix | `READY` | unabhängige Stichprobe bleibt Aufgabe des Prüfers |
| Reproduzierbare synthetische Regression | `PARTIAL` | Windows-/CI-Artefakt je geprüftem Commit beilegen |
| Findings mit Reproduktion und Abhilfe | `PARTIAL` | Retests und Verantwortliche fehlen |
| Dependency-/Artefakt-SBOM | `BLOCKED` | vollständiger Source-/Binary-Graph und Notices |
| Qualifizierte Rechtsprüfung | `REQUIRED – PENDING` | Issue #21 / Rechtsdossier |
| Unabhängige Prüferperson und Umfang | `PENDING` | Name, Unabhängigkeit, Scope und Termin |
| Maintainer-Entscheidung | `PENDING` | Daniel entscheidet je Kandidat und Distribution |

Damit ist das Dossier als Übergabeunterlage ausreichend vorbereitet, aber nicht
als durchgeführter unabhängiger Review abgeschlossen.

## Offene Gates und nächste Schritte

1. `AUTH-004`, `SYNC-001` und die Session-/Recovery-Fälle priorisieren; je
   Finding Negativtest, Abhilfe und Retest dokumentieren.
2. Zwei-Geräte-/kontrollierte-Relay-Regression mit Offline-, Replay-,
   Epochen- und Konfliktfällen aus Issue #32 ausführen.
3. Issue #29 um echte, manuell protokollierte Hello-/TPM-, DPAPI- und
   Authenticator-Fälle ergänzen; fehlende Hardware bleibt `NOT_RUN`.
4. Für den konkret gewählten Kandidaten vollständige SBOM-, Notice-,
   Advisory- und Binärherkunftsnachweise erstellen.
5. Unabhängige Prüferperson benennen und Daniel die Kandidaten- sowie
   Phasenentscheidung vorlegen.

Bis dahin bleiben Legacy-Migration, Produktivintegration, öffentliche
Distribution und Release `BLOCKED`. R1 darf nur im ausdrücklich isolierten
Entwicklungs-/Regressionstestumfang mit synthetischen Daten fortgeführt
werden; R1 ist damit nicht automatisch freigegeben.

## Prüfbefehle und Status dieses PR

Die in diesem PR ausgeführten Befehle und ihre Ergebnisse werden im
PR-Bericht festgehalten. Die repositoryweit vorhandenen Validierungen sind
`python scripts/validate_repository.py`, `npm run test:bootstrap`,
`npm run test:mermaid-validation` und `npm run validate:mermaid`.
`python scripts/legacy_bootstrap.py` bleibt ein plattformabhängiger,
isolierter Legacy-Lauf und wird nicht durch Dokumentation als lokal ausgeführt
behauptet.

**Maintainer-Entscheidungen erforderlich:** R1-Phasenentscheidung,
Kandidatenauswahl, Beauftragung des unabhängigen Reviews und spätere
produktive Übernahme. Dieses Dokument erteilt keine davon.
