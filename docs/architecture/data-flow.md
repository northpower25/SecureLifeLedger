# Datenfluss

## Lokale Datenerstellung

1. Die Benutzeroberfläche nimmt Daten entgegen und kennzeichnet Freigabeabsicht.
2. Der Rust Core validiert Format, Zugriffsbereich und Ressourcentyp.
3. Die lokale Ablage persistiert Metadaten und Inhalt über ihre vorgesehene Schnittstelle.
4. Nur bei expliziter Konfiguration wird ein Synchronisationsdatensatz erstellt.

Das Verschlüsselungsschema, die Schlüsselableitung und die konkrete Datenstruktur sind noch nicht beschlossen.

### Diagramm: Erstellung und explizite externe Freigabe

Der folgende Ablauf ist eine **Architekturabsicht**. Er zeigt die geplanten
Prüfungen und Offline-Pfade, nicht eine vorhandene Implementierung.

```mermaid
sequenceDiagram
  actor Nutzer
  participant UI as UI
  participant Core as Rust Core
  participant Store as Lokale Ablage
  participant Sync as Nostr/Marmot-Adapter
  participant Relay as Relay
  participant Empfänger as Empfängergerät

  Nutzer->>UI: Daten eingeben
  UI->>Core: Schreibanforderung
  Core->>Core: Format und Berechtigung prüfen
  Core->>Store: lokal persistieren
  Store-->>Core: lokaler Status
  alt Sync nicht konfiguriert oder offline
    Core-->>UI: lokal abgeschlossen
  else explizite Freigabe und Sync konfiguriert
    Core->>Core: Empfänger, Gerät und Widerruf prüfen
    Core->>Sync: verschlüsseltes Paket anfordern
    Note over Core,Sync: Kryptografieverfahren und Paketformat offen
    Sync->>Relay: Paket übertragen
    Relay->>Empfänger: Paket zustellen
    Empfänger->>Empfänger: Paket, Identität und Berechtigung prüfen
    alt Prüfung scheitert
      Empfänger-->>Empfänger: Quarantäne
    else Prüfung erfolgreich
      Empfänger-->>Empfänger: lokal übernehmen
    end
  end
```

Der Offline-Pfad beendet den Vorgang lokal. Externer Transport setzt eine
sichtbare Konfiguration und erfolgreiche Prüfungen voraus; Relay-Zustellung ist
nicht gleichbedeutend mit Empfängerübernahme.

## Lokales Lesen

1. Die Benutzeroberfläche fordert eine Ressource an.
2. Der Core prüft lokale Berechtigung und Zustand.
3. Die Ablage liefert verschlüsselte lokale Daten an die vorgesehene Entschlüsselungslogik des Rust-Kerns.
4. Der Core begrenzt Felder nach UI-Kontext und liefert das Ergebnis zurück.

Der Core darf keine vollständigen Daten zurückgeben, wenn die UI nur eine Teilansicht benötigt.

## Lokales Freigeben

1. Der Benutzer wählt Empfängerinnen, Empfänger oder Geräte und bestätigt Umfang.
2. Der Core prüft Identitäts-, Geräte- und Widerrufsstatus.
3. Der Synchronisationsdienst erzeugt ein weitergabefähiges Paket.
4. Der Transport sendet das Paket über konfigurierte Relays oder direkte Wege.
5. Der Empfänger prüft Paket, Identität und Berechtigungen vor lokaler Ablage.

Bis zur Identitäts- und Kryptografieentscheidung ist dieser Ablauf nicht implementierbar; er ist eine Architekturabsicht.

## Empfangene Daten

- Keine Daten werden vor Identitäts-, Paket- und Größenprüfung übernommen.
- Mehrdeutige oder widersprüchliche Updates werden zur manuellen Auflösung zurückgestellt.
- Metadaten werden nicht still in bestehende Datensätze gemischt.
- Quarantäne ist erforderlich, wenn Integrität oder Autorisierung nicht geprüft werden kann.

## Synchronisation

Die Synchronisation ist explizit, statusbar und offline-tolerant. Die lokale Kopie bleibt führend für Kernoperationen. Konflikte werden nicht durch stilles Überschreiben gelöst.

## Backup und Wiederherstellung

1. Der Benutzer startet oder bestätigt eine Sicherung.
2. Der Core bestimmt Datenumfang und Ausschlüsse.
3. Die Ablage erzeugt ein verschlüsseltes Backup-Paket; Privacy by Default gilt auch für lokale Sicherungen.
4. Das Backup wird nach einem späteren, überprüfbaren Kryptografieverfahren mit Identität und Integritätsinformationen versehen.
5. Wiederherstellung verlangt Benutzeraktion, Geräte- oder Schlüsselüberprüfung und Konfliktentscheidung.

Sicherungsdateien gelten als sensible Daten. Das konkrete Verschlüsselungsverfahren ist Proposed und noch nicht implementiert. Auch verschlüsselte Backups benötigen einen sicheren Speicherort; Encryption allein verhindert keine Offenlegung bei kompromittierter Geräte- oder Recovery-Konfiguration.

## Externe Exporte und Relays

Jeder geplante Export an externe Relays oder externe Speicherorte muss Ende-zu-Ende verschlüsselt sein, bevor Nutzdaten das Vertrauensgebiet des Benutzers verlassen. Lokale Exportdateien werden ebenfalls nur als verschlüsselte Pakete angeboten, sofern keine ausdrückliche Entschlüsselungsoption zur Nachnutzung gewählt wird; die konkrete Umsetzung bleibt Proposed.

Nostr ist in der Produktarchitektur verbindlich vorgesehen, aber Nutzung und Netzverbindung sind optional. Ein lokales Benutzergerät darf alle Kernfunktionen offline ausführen und darf erst nach expliziter Konfiguration Daten an Relays oder andere externe Speicher senden.

## Löschung

Löschung ist mehrstufig:

- **Lokales Löschen:** Core entfernt oder invalidiert referenzierte Daten in der lokalen Datenbank und den Blobs.
- **Backup-Löschung:** Wird nur auf vom Benutzer verwaltbaren Medien versucht.
- **Synchronisations-Löschung:** Sendet einen Löschwunsch an Geräte und Relay-Dienste.
- **Relay-Löschung:** Kann das Produkt nur soweit anfordern, wie Relay-Implementierung und Protokoll dies zulassen.
- **Forensische Wiederherstellung:** Der Produktstatus kann nicht garantieren, dass Kopien auf Speichermedien physisch entfernt sind.

## Notwendige Sichtbarkeit

Der Benutzer muss sehen können:

- welche Daten lokal gespeichert sind,
- welche Daten geteilt oder synchronisiert wurden,
- an welche Geräte oder Relays sie gingen,
- ob Löschwünsche zugestellt wurden,
- ob ein Backup verschlüsselt und validiert ist,
- ob eine Funktion nur geplant oder tatsächlich umgesetzt ist.

## Mitigations

- Minimierung in jedem Datenfluss.
- Schema- und Größenvalidierung.
- Explizite Benutzerzustimmung für Freigabe und Export.
- Keine implizite Autokonfiguration an fremde Relays.
- Separate lokale Index- und Anhangspeicherung, sofern das finale Ablageschema dies vorsieht.
- Konflikt- und Quarantänezustände.
