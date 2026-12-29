# Vorläufige Kompatibilitätsverträge

Diese Anforderungen sind noch keine Beschreibung garantierten Verhaltens.
Vor Übernahme sind Legacy- und Zielverhalten mit synthetischen Testdaten
gegen denselben dokumentierten Stand zu charakterisieren.

### Diagramm: Authentisierungsfaktoren als Migrationsprüfung

Die Grafik beschreibt **nur einen offenen Nachweisplan**. Der Legacy-Quellstand
enthält laut Inventar Passkey-, Windows-Hello- und TOTP-Code; weder eine
vollständige Recovery noch ein Benutzername-/Passwort-Login wurde als
freigegebener End-to-End-Flow nachgewiesen.

```mermaid
flowchart TB
  Request["Anmeldeanforderung"] --> Legacy["Legacy-Verhalten mit synthetischen Daten charakterisieren"]
  Legacy --> Methods{"Kombination der Faktoren prüfen"}
  Methods --> Passkey["Passkey"]
  Methods --> Hello["Windows Hello"]
  Methods --> TOTP["TOTP"]
  Methods --> User["Benutzername / bisheriges Verfahren"]
  Passkey --> Session["Sitzung oder Fehlervertrag"]
  Hello --> Session
  TOTP --> Session
  User --> Session
  Session --> Recovery["Recovery- und Sperrzustände"]
  Recovery --> Review["Hardware-, Sicherheits- und Kompatibilitätsreview"]
  Review -->|offene oder fehlgeschlagene Prüfung| Block["Migration blockiert"]
  Review -->|explizite Freigabe| Contract["Versionierter Zielvertrag"]
```

Authentisierungsfaktoren belegen keine Autorisierung oder Consent. Diese
Entscheidungen benötigen eigene Verträge und dürfen nicht aus dem
Betriebssystemkonto oder Nostr abgeleitet werden.

| Vertrag | Erforderliche Nachweise vor Migration |
| --- | --- |
| Identität und Anmeldung | Benutzername, vorhandene Faktoren, Passkeys, Windows Hello, TOTP und Recovery; gültige und ungültige Kombinationen, Replay und Sperrzustände, auf echter Windows-Hardware soweit relevant. |
| Geräteverwaltung | Explizit bestätigte Kopplung, Entkopplung, Widerruf, Wiederkopplung und Rotation; gestohlene und offline befindliche Geräte, Zustandsübergänge und Berechtigungen. |
| Sync und Daten | Versionierte Event- und Speicherformate, Reihenfolge, Wiederholungen, Duplikate, Konflikte, Teilausfälle, Wiederaufnahme und dokumentierte Kompatibilität alter und neuer Clients. |
| Löschung | Umfang lokaler Daten, Schlüssel und Backups; Fehler und Widerruf vor lokalem Wipe. Bereits an externe Relays übertragene Kopien können nicht zuverlässig entfernt werden. |
| Recovery | Verlust eines Geräts oder Schlüssels, Sicherung und Wiederherstellung, Widerruf und Folgegeräte ohne stillen Datenverlust. |

Gates: reproduzierbare Regressionstests auf dem unveränderten Legacy-Stand
und dem Zieladapter, dokumentierter Sicherheitsreview, Abhängigkeits- und
Lizenzfreigabe, Rückfall- und Migrationsplan sowie explizite
Maintainerfreigabe. Unbekannte Formate oder fehlgeschlagene Prüfungen
blockieren die Übernahme. Keine stillen Protokoll- oder Speicheränderungen.
