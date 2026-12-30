# Vorlage: manuelle Identity-/Hardware-Evidenz

Diese Vorlage dokumentiert Tests; sie erteilt keine Produkt-, Security- oder
Authentifizierungsfreigabe. Nur synthetische Testidentitäten verwenden. Keine
Recovery-Secrets, Passwörter, TOTP-Seeds, DPAPI-Blobs, Tokens, PINs oder
echten Gesundheitsdaten in Ergebnisse, Logs oder Anhänge übernehmen.

## Prüfkontext

| Feld | Wert |
| --- | --- |
| LifeLedger-Commit | `5b703d54cab68a9f6ce818089e83441fe1c48a2e` |
| SecureLifeLedger-Commit | |
| Datum (ISO 8601) | |
| Prüfer | |
| Gerät/Modell | |
| Windows-Version und Build | |
| Architektur | |
| TPM-Version/Status | |
| Windows-Hello-Konfiguration (PIN/Biometrie) | |
| Windows-Benutzerkontext (pseudonymisiert) | |
| Externer Authenticator, Modell/Firmware | |
| Vorbereiteter synthetischer Owner | |

## Ausführung

| ID | Status (`PASS`, `FAIL`, `SKIP`, `NOT_RUN`, `BLOCKED`, `NOT_IMPLEMENTED`) | Tatsächliches Ergebnis und sichere Evidenzreferenz |
| --- | --- | --- |
| HELLO-001 | `NOT_RUN` | Gültige Hello-Anmeldung; angelegte Session und anschließenden Abbruch protokollieren. |
| HELLO-002 | `NOT_RUN` | PIN-/Biometrie-Abbruch und Gerät ohne Hello gegen Fallback und Session prüfen. |
| DPAPI-001 | `NOT_RUN` | Roundtrip im dokumentierten Benutzerkontext. |
| DPAPI-002 | `NOT_RUN` | Entschlüsselung mit anderem Windows-Konto ablehnen. |
| DPAPI-003 | `NOT_RUN` | Beschädigtes synthetisches Blob ohne Klartext-Fallback ablehnen. |
| PASSKEY-001 | `NOT_RUN` | Hardware-Authenticator registrieren und anmelden. |
| PASSKEY-002 | `NOT_RUN` | Falsche Origin, Challenge oder manipulierten Authenticator ablehnen. |
| PASSKEY-003 | `NOT_RUN` | Dieselbe Assertion erneut verwenden und Entfernung/Replay ablehnen. |
| REC-001 | `NOT_RUN` | Dokumentierte Wiederherstellung mit synthetischem Material. |
| REC-002 | `NOT_RUN` | Verlorenes/falsches Recovery-Material und Faktorverlust ohne Zugriff. |

## Pflichtkontrollen

- [ ] Keine echten Gesundheits- oder personenbezogenen Daten verwendet.
- [ ] Keine Secrets, PINs, Schlüssel oder Token in Screenshots/Logs sichtbar.
- [ ] Gerät war für Hello/TPM geeignet bzw. fehlende Hardware wurde als
      `BLOCKED` mit Ursache dokumentiert.
- [ ] TPM- und Hello-Status vor und nach dem Test notiert.
- [ ] DPAPI-Ergebnis unter demselben und einem anderen Windows-Konto
      getrennt protokolliert.
- [ ] Authenticator entfernt/deaktiviert und nach Verlust als Negativfall
      geprüft.
- [ ] Assertion- oder TOTP-Replay sowie Benutzerabbruch geprüft.
- [ ] Abmeldung, Neustart und gesperrtes Gerät geprüft, sofern anwendbar.
- [ ] Kein unzulässiger Passwort-, TOTP-, Klartext- oder Offline-Fallback
      beobachtet.
- [ ] Dieses Protokoll nicht als produktive Authentifizierungsfreigabe
      bezeichnet.

## Befunde und Folgeaktionen

| Befund-ID | Bezug | Schwere | Status | Issue/Follow-up |
| --- | --- | --- | --- | --- |
| | | | | |

## Abschluss

**Gesamtstatus:** `BLOCKED` – manuelle Evidenz und unabhängige Gates stehen
getrennt aus.

Unterschrift des menschlichen Prüfers:  
Datum:
