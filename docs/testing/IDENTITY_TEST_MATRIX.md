# Identity-Regressionstestmatrix

## Zweck, Stand und Freigabegrenze

Diese Matrix charakterisiert ausschließlich den isolierten
LifeLedger-Referenzstand
`5b703d54cab68a9f6ce818089e83441fe1c48a2e`. Sie ist weder eine produktive
Übernahme noch eine Authentifizierungs-, Security-, Rechts- oder Releasefreigabe.
Die maschinenlesbare Quelle ist
[`identity-regression-manifest.json`](identity-regression-manifest.json).
Der unabhängige Security-Review, die R1-Entscheidung und eine produktive
Authentifizierungsfreigabe bleiben als eigene Gates `BLOCKED`.

Die automatisierten Fixtures sind ausschließlich synthetisch: erzeugte UUIDs,
temporäre Dateien, zufällige kryptografische Schlüssel, kontrollierte
WebAuthn-Challenges, simulierte RSA-Signaturen und Test-TOTP-Codes. Das Manifest
verwendet die bereits vorhandenen Legacy-Fixtures; es kopiert keinen Legacy-Code
in SecureLifeLedger.

## Reproduktion und Evidenz

```text
python scripts/legacy_bootstrap.py
```

Der Befehl erzeugt je Plattform:

- `.bootstrap/legacy/legacy-tests.xml`
- `.bootstrap/legacy/legacy-summary.json`
- `.bootstrap/legacy/identity-regression.json`

`identity-regression.json` enthält je Test-ID den gepinnten Legacy-Commit, die
Quelle, Vorbedingungen, Fixtures, Erwartung, tatsächlichen Status, Plattform,
`GITHUB_SHA` und die URL des GitHub-Actions-Laufs. Nur ausgeführte Fälle werden
`PASS` oder `FAIL`; pytest-Skips bleiben `SKIP`. Hardwarefälle ohne echte Evidenz
bleiben `NOT_RUN`. Nicht belegtes Lockout-Verhalten ist `NOT_IMPLEMENTED`.

Linux und Windows laufen als getrennte Jobs im Workflow
[`legacy-regression.yml`](../../.github/workflows/legacy-regression.yml). Die
Artefakte `legacy-regression-linux` und `legacy-regression-windows` sind die
verbindlichen CI-Nachweise mit Commit-SHA und Lauf-ID. Ein lokaler PASS ist kein
GitHub-Actions-Nachweis.

## Bewertungsmatrix

| ID | Automatisierter bzw. manueller Nachweis | Linux | Windows (gehostet) | Manuelle echte Hardware |
| --- | --- | --- | --- | --- |
| AUTH-001 | Hello/TOTP- und Passkey-/Passwort-Login-Tests | ausführbar | ausführbar | nicht erforderlich |
| AUTH-002 | falsche Hello-Signatur, falscher TOTP und ungültiges Passwort | ausführbar | ausführbar | nicht erforderlich |
| AUTH-003 | abgelaufene, gesperrte und inaktive Session | ausführbar | ausführbar | nicht erforderlich |
| AUTH-004 | kein Lockout-/Rate-Limit-Test oder -Pfad belegt | `NOT_IMPLEMENTED` | `NOT_IMPLEMENTED` | nicht anwendbar |
| PASSKEY-001 | synthetische WebAuthn-Registrierung und -Assertion | ausführbar | ausführbar | hardwaregebundene Authenticator-Variante offen |
| PASSKEY-002 | Challenge-, Signatur-, Origin-, Zweck- und UV-Manipulation | ausführbar | ausführbar | hardwaregebundene Variante offen |
| PASSKEY-003 | Einmal-Challenge und Signaturzähler/Replay | ausführbar | ausführbar | `NOT_RUN` für echten Authenticator |
| TOTP-001 | gültiger Code bei kontrollierter Zeit | ausführbar | ausführbar | nicht erforderlich |
| TOTP-002 | falscher und abgelaufener Code | ausführbar | ausführbar | nicht erforderlich |
| TOTP-003 | persistierter und konkurrierender Replay-Schutz | ausführbar | ausführbar | nicht erforderlich |
| DPAPI-001 | echter DPAPI-Roundtrip im Runner-Benutzerkontext | `SKIP` | ausführbar; anderes Konto separat | `NOT_RUN` auf Daniels Gerät |
| DPAPI-002 | fremder Owner/Credential-Kontext | `SKIP` | ausführbar für Entropiekontext; anderes OS-Konto separat | `NOT_RUN` auf zweitem Konto |
| DPAPI-003 | beschädigter Wrapper und AES-GCM-Envelope | Simulationsanteil ausführbar; echter DPAPI-Pfad `SKIP` | ausführbar | `NOT_RUN` für Benutzerkontext |
| HELLO-001 | echte Windows-Hello-Authentifizierung | nicht anwendbar | `NOT_RUN` – gehosteter Runner ist kein Hello/TPM-Gerät | `NOT_RUN` |
| HELLO-002 | Abbruch, fehlende Hardware, kein Fallback | Challenge-Negativsimulation ausführbar | Challenge-Negativsimulation ausführbar | `NOT_RUN` |
| REC-001 | gültiges Backup und Identity-/Passkey-Wiederherstellung | ausführbar | ausführbar | nicht erforderlich |
| REC-002 | falsche oder verlorene Recovery-Daten, Überschreiben und Manipulation | ausführbar | ausführbar | nicht erforderlich |

Die konkrete Plattformtabelle wird beim Lauf aus JUnit ermittelt. Damit wird
keine zuvor gelesene oder simulierte Ausgabe als Ergebnis des aktuellen
Commits ausgegeben.

## Voraussetzungen und Abgrenzung

- **Linux:** die in `TOOLCHAIN.md` gepinnte Python-/Node-/Rust- und
  SQLCipher-Toolchain. DPAPI- und echte Windows-Hello-Pfade sind nicht
  verfügbar.
- **Windows:** Windows Server 2022 Runner, Visual Studio 2022, Python 3.12.3
  und derselbe gepinnte SQLCipher-Build. Er ist ein DPAPI-fähiger
  Windows-Benutzerprozess, aber kein Beleg für TPM, Biometrie, Hello-UI oder
  einen hardwaregebundenen Authenticator.
- **Authenticator:** für automatisierte Passkey-Fälle ausschließlich
  synthetische WebAuthn-Daten. Ein echter YubiKey/FIDO2- oder Plattform-
  Authenticator ist ein separater manueller Versuch.
- **Hello/TPM:** unterstütztes Windows-Gerät, aktiviertes TPM, konfigurierter
  Windows-Hello-Zugang, dokumentierte Windows-Version und ein menschlicher
  Prüfer.
- **DPAPI:** dokumentiertes Windows-Konto. Der gehostete Test beweist den
  Runner-Kontext, nicht automatisch Zugriff oder Verweigerung unter einem
  anderen realen Benutzerkonto.

## Offene Sicherheitsbefunde

1. `AUTH-004`: kein Login-Lockout oder Rate Limit am Referenzcommit belegt.
2. `HELLO-001`/`HELLO-002`: echte Hello-/TPM-/Abbruch- und Fallback-Nachweise
   fehlen.
3. `DPAPI-002`: Zugriff unter einem tatsächlich anderen Windows-Konto fehlt.
4. Hardwaregebundene Passkey-Evidenz und Authenticator-Verlust/Entfernung
   fehlen.
5. Security- und Produktionsfreigaben bleiben unabhängig `BLOCKED`.

## Manuelle Evidenz

Die Vorlage
[`IDENTITY_MANUAL_EVIDENCE_TEMPLATE.md`](IDENTITY_MANUAL_EVIDENCE_TEMPLATE.md)
ist pro Gerät und Benutzerkontext auszufüllen. Ein Dokument gilt nur mit
Gerät, Windows-Version, TPM-/Hello-Konfiguration, Authenticator, Datum,
Prüfer, Referenzcommit und tatsächlichem Ergebnis. Abbrüche, Faktorverlust,
Wiederholung und fehlende Hardware dürfen nicht als PASS protokolliert werden.
