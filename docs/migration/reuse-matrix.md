# Funktions- und Migrationsmatrix

Basis und Belege: [Legacy-Inventar](legacy-inventory.md). Die Einstufungen
sind vorläufige Arbeitsentscheidungen, keine Freigabe zur Übernahme.
`REUSE`: unverändert nach Prüfung denkbar; `REFACTOR`: Isolation oder Anpassung
erforderlich; `REPLACE`: geprüfte Ablösung begründet; `UNKNOWN`: Evidenz fehlt.
Keine Kategorie ersetzt Regressionstests, Lizenzklärung und Security Review.

| Kandidat | Einstufung | Evidenz / nächster Nachweis |
| --- | --- | --- |
| Verschlüsselter Eventbus und Sync | REFACTOR | Python-Integration und Marmot-Host vorhanden; Transport und Verträge isolieren, echte Interoperabilität testen. |
| Kopplung | REFACTOR | Pairing-Tests vorhanden; Autorisierung und vollständige Zwei-Geräte-Abläufe charakterisieren. |
| Entkopplung und Widerruf | REFACTOR | Widerrufs- und Geräteentfernungsfälle vorhanden; Offline-Geräte und Reihenfolge mit echtem Host testen. |
| Wiederkopplung | REFACTOR | Reapproval- und Epochen-Tests vorhanden; Wiederanlauf und konkurrierende Geräte charakterisieren. |
| Client-Datenlöschung | REFACTOR | Reset-Tests zeigen Widerruf vor Löschung und Erhalt bei Fehler; Umfang und Wiederherstellung verifizieren. Relay-Kopien sind nicht garantiert löschbar. |
| Offline-/Online-Wiederaufnahme | REFACTOR | Outbox-/Retry-Tests vorhanden; dauerhafte Zustellung und Konflikte über Neustarts und echte Relays nachweisen. |
| Schlüssel- und Gerätelebenszyklus | REFACTOR | Rotations- und Widerrufsfälle vorhanden; Persistenz, Verlust und Recovery einschließlich Windows prüfen. |
| Benutzername und bisheriges Auth-Verfahren | UNKNOWN | Passwort-Hash-Hilfsfunktionen vorhanden, aber kein Benutzername-/Passwort-Loginhandler in der Stichprobe gefunden; vollständigen Pfad und Kompatibilität gesondert untersuchen. |
| Passkeys | REFACTOR | Prüfcode und Tests vorhanden; Browser-/Authenticator- und Plattformabdeckung verifizieren. |
| Windows Hello | REFACTOR | Windows-Login und Tests vorhanden; echte Hardware und Betriebssystemschutz gesondert verifizieren. |
| TOTP | REFACTOR | Implementierung und Login-Tests vorhanden; Wiederholungsschutz und Recovery regressionsprüfen. |
| Gerätegebundene Anmeldung und Recovery | UNKNOWN | Einzelne Bindungs-/Recovery-Testfälle vorhanden; Gesamtvertrag und Verlustszenarien nicht vollständig geprüft. |

Keine Komponente ist bereits als `REUSE` oder `REPLACE` freigegeben.
Ein `REPLACE`-Vorschlag benötigt dokumentierte Gründe und darf nicht still
vorhandene Funktionen beseitigen.
