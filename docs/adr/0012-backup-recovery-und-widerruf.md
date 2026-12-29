# ADR 0012: Backup, Recovery und Widerruf

- Status: Proposed
- Datum: 2026-12-29
- Umfang: Wiederherstellung, Geräteverlust und Freigabestatus

## Vorschlag

Backup und Recovery werden als sichtbare, getrennte Prozesse entworfen. Benutzer können lokale Sicherungen erzeugen und wiederherstellen. Widerruf betrifft zukünftige Nutzung, Freigabe- und Gerätesteuerung, kann aber bereits kopierte Daten nicht global entfernen.

### Diagramm: Backup und Recovery mit Fehlerpfaden

Der Ablauf ist **Proposed** und enthält bewusst keine konkrete
Kryptografiebehauptung oder automatisierte Recovery-Freigabe.

```mermaid
flowchart TB
  Start["Nutzer bestätigt Backup"] --> Umfang["Umfang und Ausschlüsse anzeigen"]
  Umfang --> Paket["Konsistentes Backup-Paket erzeugen"]
  Paket --> Protect["Integrität und Schutzverfahren anwenden<br/>Verfahren offen"]
  Protect --> Store["Nutzer verwalteter Speicher"]
  Verlust["Geräteverlust oder Wiederherstellung"] --> Select["Backup auswählen"]
  Store --> Select
  Select --> Verify["Format, Schema und Integrität prüfen"]
  Verify -->|Fehler| Quarantäne["Quarantäne / Wiederherstellung abbrechen"]
  Verify -->|gültig| Auth["Nutzer-, Geräte- oder Schlüsselprüfung"]
  Auth -->|Fehler| Quarantäne
  Auth -->|bestätigt| Preview["Vorschau und Konfliktentscheidung"]
  Preview --> Restore["Lokale Wiederherstellung"]
  Restore --> State["Neuen Geräte- und Widerrufsstatus sichtbar machen"]
```

Ein Backup kann kompromittiert oder gestohlen sein. Widerruf nach der
Wiederherstellung ändert zukünftige Berechtigungen, entfernt aber keine
bereits vorhandenen externen Kopien.

## Kontext

Die Datenhoheit erfordert Wiederherstellung ohne Anbieter. Zugleich dürfen Recovery und Backup keine stillen Kopien erzeugen oder unzureichende Integritätsgarantien vermitteln.

## Bewerte Optionen

- Benutzerverwaltete lokale Backup-Dateien.
- Optionaler verschlüsselter Externalspeicher.
- Gerätebasierte Wiederherstellung.
- Externe Recovery-Anbieter als optionaler Dienst.

## Bedrohungen

- Verlust des Recovery-Mittels.
- Diebstahl oder Ersatz des Backups.
- Bösartige oder korrupte Wiederherstellung.
- Widerrufsstatus wird auf alten Geräten nicht durchgesetzt.
- Lokale Kopien bleiben nach vermeintlichem Widerruf nutzbar.

## Vorgeschlagene Mitigations

- Sichtbare Backupbestätigung, Vorschau und Testrestore.
- Backup als sensible Daten behandeln.
- Integritäts- und Schemaprüfung vor Wiederherstellung.
- Konfliktstatus statt stiller Überschreibung.
- Geräte- und Freigabestatus getrennt darstellen.
- Widerruf klar als Grenze kommunizieren.
- Keine Relay- oder forensische Löschgarantie.

## Konsequenzen bei Annahme

- Datenexport, Backup- und Recovery-Formate erhalten Versionen.
- Recovery erfordert explizite Nutzer-, Geräte- oder Identitätsprüfung.
- Eine Wiederherstellung kann neue Geräte- oder Freigaberegistrierungen beeinflussen.

## Offen

- Welche Recovery-Methode wird als Standard angeboten?
- Wie werden mehrere Backups und Schlüsselstände aufgeteilt?
- Wie wird Backup-Integrität geprüft?
- Wie werden verlorene Geräte und alte Freigaben statusmäßig behandelt?
- Welche Löschgrenze wird für lokale, Backup-, Geräte- und Relaykopien angezeigt?
