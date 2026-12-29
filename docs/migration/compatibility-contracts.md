# Vorläufige Kompatibilitätsverträge

Diese Anforderungen sind noch keine Beschreibung garantierten Verhaltens.
Vor Übernahme sind Legacy- und Zielverhalten mit synthetischen Testdaten
gegen denselben dokumentierten Stand zu charakterisieren.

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
