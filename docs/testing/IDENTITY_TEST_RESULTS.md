# Identity-Regressionsergebnisse

## Bericht 2026-12-30

- SecureLifeLedger-Stand: PR-Arbeitsstand zu Issue #29; der endgültige SHA wird
  im CI-Artefakt `identity-regression.json` festgehalten.
- LifeLedger-Referenz:
  `5b703d54cab68a9f6ce818089e83441fe1c48a2e`
- Kommando: `python scripts/legacy_bootstrap.py`
- Daten: ausschließlich synthetische Fixtures der isolierten Legacy-Suite
- Gesamtumfang der Plattformausführung: `139 PASS`, `2 SKIP`, `0 FAIL`
- Laufumgebung: Linux `x86_64`, Python 3.12.3, SQLCipher 4.17.0,
  `sqlcipher3 0.6.3`, OpenSSL 3.0.13
- Evidenzdateien: `.bootstrap/legacy/legacy-tests.xml`,
  `.bootstrap/legacy/legacy-summary.json`,
  `.bootstrap/legacy/identity-regression.json`

| ID | Linux 2026-12-30 | Windows | Tatsächliche Beurteilung |
| --- | --- | --- | --- |
| AUTH-001 | `PASS` | CI-Artefakt erforderlich | Synthetische gültige Anmeldewege funktionieren. |
| AUTH-002 | `PASS` | CI-Artefakt erforderlich | Falsche Credentials erzeugen keine Session. |
| AUTH-003 | `PASS` | CI-Artefakt erforderlich | Abgelaufene und gesperrte Sessions werden abgelehnt. |
| AUTH-004 | `NOT_IMPLEMENTED` | `NOT_IMPLEMENTED` | Lockout/Rate Limit ist nicht belegt; offener Security-Befund. |
| PASSKEY-001 | `PASS` | CI-Artefakt erforderlich | Synthetische Registrierung und Assertion funktionieren. |
| PASSKEY-002 | `PASS` | CI-Artefakt erforderlich | Manipulationen und falscher Kontext werden abgelehnt. |
| PASSKEY-003 | `PASS` | CI-Artefakt erforderlich | Challenge- und TOTP-/Zähler-Replay wird abgelehnt; echte Hardware bleibt offen. |
| TOTP-001 | `PASS` | CI-Artefakt erforderlich | Gültiger kontrollierter Code akzeptiert. |
| TOTP-002 | `PASS` | CI-Artefakt erforderlich | Falscher Code abgelehnt. |
| TOTP-003 | `PASS` | CI-Artefakt erforderlich | Wiederverwendung einschließlich Parallelzugriff abgelehnt. |
| DPAPI-001 | `SKIP` | CI-Artefakt erforderlich | Echter DPAPI-Pfad auf Linux nicht verfügbar. |
| DPAPI-002 | `SKIP` | CI-Artefakt erforderlich | Echtes fremdes Windows-Konto zusätzlich manuell erforderlich. |
| DPAPI-003 | `SKIP` | CI-Artefakt erforderlich | Simulationsanteil bestand; echter beschädigter DPAPI-Wrapper fehlt auf Linux. |
| HELLO-001 | `NOT_RUN` | `NOT_RUN` | Gehostete Runner ersetzen keine Hello-/TPM-Hardware. |
| HELLO-002 | `NOT_RUN` | `NOT_RUN` | Abbruch und fehlende Hardware separat manuell erforderlich. |
| REC-001 | `PASS` | CI-Artefakt erforderlich | Synthetische Wiederherstellung und Identitätsübernahme funktionieren. |
| REC-002 | `PASS` | CI-Artefakt erforderlich | Falsches/verlorenes Material und bestehende Identität werden abgelehnt. |

## Plattform- und Gate-Grenzen

Der Linux-Lauf ersetzt keine Windows-Ausführung. Die Windows-CI muss den
gesamten Bericht als eigenes Artefakt am gemergten oder geprüften Commit
bereitstellen. DPAPI im Runner-Benutzerkontext ist von einem zweiten realen
Windows-Konto und von Hello-/TPM-Hardware getrennt.

Die manuellen Hardwarefälle bleiben bis zu einem ausgefüllten
[Evidenzprotokoll](IDENTITY_MANUAL_EVIDENCE_TEMPLATE.md) `NOT_RUN`.
Keine Ergebniszeile in diesem Bericht ist eine produktive
Authentifizierungs-, Security-, Rechts- oder Releasefreigabe. Die offenen
Security- und Produktivgates bleiben `BLOCKED`; Issue #29 dokumentiert die
Testbasis, entscheidet sie aber nicht.
