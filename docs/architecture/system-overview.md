# Systemübersicht

## Zielbild

Das System trennt eine lokale Benutzeroberfläche, einen Rust-Kern, lokale sichere Ablage, das verbindliche Nostr-Transportwesen und isolierte Erweiterungen. Die tatsächliche Nutzung von Nostr und jede Netzwerkverbindung sind optional und werden ausdrücklich durch die Nutzerinnen und Nutzer konfiguriert. Der Tauri-Ansatz ist vorgeschlagen; die übrigen Vorschläge sind noch nicht beschlossen.

### Diagramm: Zielarchitektur und Vertrauensgrenzen

Die Darstellung ist ein **Architekturentwurf**, keine Beschreibung einer
vorhandenen Laufzeit. Nostr ist als Integrationsrichtung festgelegt; die
konkrete Implementierung, Verschlüsselung und Gerätesteuerung sind offen.

```mermaid
flowchart LR
  subgraph Client["Lokales Nutzergerät"]
    UI["Web- oder Desktop-UI"]
    Host["Plattformhost / lokale Schnittstelle"]
    Core["Rust Core: Policy und Orchestrierung"]
    Bus["Lokaler Core Eventbus"]
    Adapter["Lokaler Nostr/Marmot-Sync-Adapter"]
    Storage["Lokale Ablage: SQLite plus Blobs<br/>Kryptografie noch offen"]
    UI <--> Host
    Host <--> Core
    Core <--> Bus
    Bus <--> Adapter
    Core --> Storage
  end

  subgraph Sandbox["Isolierte Plugin-Runtime"]
    Plugin["Community-Plugin"]
  end

  subgraph External["Externer Vertrauensbereich"]
    Relay["Nostr-Relays"]
    Peer["Andere Clients / Geräte"]
  end

  Core -->|"begrenzte Capability"| Plugin
  Plugin -->|"validiertes Ergebnis"| Core
  Adapter -->|"nur explizites verschlüsseltes Paket<br/>Verfahren geplant"| Relay
  Relay --> Peer
  Peer --> Relay
```

Der lokale Eventbus ist nicht der externe Nostr-Transport. Das Plugin bleibt
hinter der Capability-Grenze; Relays und externe Geräte sind untrusted.

## Hauptbestandteile

### Benutzeroberfläche

Stellt Eingabe, Suche, Freigaben, Sicherung und Status dar. Die UI verwaltet keine kryptografischen Schlüssel selbst, zeigt keine Kerngeheimnisse in Logdaten oder ungeschütztem Renderer-Speicher und darf keine Sicherheitsentscheidungen des Rust-Kerns ersetzen oder umgehen.

### Rust Core

Koordiniert Datenoperationen, Berechtigungen, Validierung, Synchronisation und Update-Entscheidungen. Der Rust-Kern ist die bevorzugte Vertrauensdomäne für lokale Geschäftsregeln.

### Lokale Ablage

Speichert strukturierte Daten und Anhänge. Die konkrete Verschlüsselungs-, Schlüssel- und Migrationsentscheidung ist offen. SQLite plus getrennte Blobs ist eine vorgeschlagene ADR-Richtung.

### Sync-/Transportdienst

Übersetzt lokale Befehle in Nostr-/Marmot-Transportoperationen. Der Dienst darf lokale Daten nicht still an fremde Dienste senden. Transport und Anwendungskontrolle bleiben getrennte Vertrauensgrenzen.

### Plugins

Erweiterungen laufen in einer vorgeschlagenen isolierten Laufzeit. Jede Fähigkeit wird einzeln gewährt, und Standardzugriff auf Benutzer- oder Gerätedaten ist nicht vorgesehen.

## Datenpfade

- **Lesen:** UI -> Core -> lokaler Speicher -> Core -> UI.
- **Schreiben:** UI -> Validierung -> Core -> lokaler Speicher -> optionaler Transport.
- **Freigabe:** Core prüft Empfänger-, Zweck- und Geräteberechtigung -> Ende-zu-Ende verschlüsselter Freigabepaketfluss -> Transport.
- **Wiederherstellung:** Benutzerbestätigung -> Backupverifikation -> neue Schlüssel-/Gerätebindung -> lokaler Import.
- **Plugin:** Core stellt minimale Capability -> Plugin arbeitet nur in Sandbox -> Ergebnis wird validiert und erst mit Zustimmung persistiert.

## Die 14 verbindlichen Architekturprinzipien

1. **Security by Design:** Sicherheit ist von Anfang an Teil von Architektur, Datenfluss, Betrieb und Produktentscheidung.
2. **Privacy by Default:** Standardabläufe erfassen und teilen nur notwendige Daten; Netzwerkzugriffe und Freigaben sind ausdrücklich.
3. **Local-first:** Lokales Lesen, Schreiben, Suchen und Wiederherstellen bleiben ohne Anbieter oder Internet verfügbar.
4. **End-to-End Encryption:** Freigabe-, Sync- und Exportpakete an externe Empfänger oder Speicher werden Ende-zu-Ende verschlüsselt. Das konkrete Verfahren ist noch Proposed.
5. **Crypto Agility:** Kryptografische Formate werden versioniert und austauschbar; kein Algorithmus ist dauerhaft in Produktdaten kodiert.
6. **Post-Quantum Readiness:** Post-Quanten-Anforderungen werden im Kryptografieentwurf evaluiert; keine aktuelle Quantenbeständigkeit wird behauptet.
7. **Least Privilege:** UI, Core, Plugins und Transport erhalten nur die für eine konkrete Operation erforderlichen Rechte.
8. **Isolation by Design:** UI, lokaler Kern, Ablage, Transport und Plugins besitzen getrennte Vertrauens- und Zugriffsgrenzen.
9. **Modularity First:** Ablage, Transport, UI und Plugins werden über begrenzte, versionierte Schnittstellen entkoppelt.
10. **Accessible Security:** Sicherheitsstatus, Freigabeumfang und Löschgrenzen werden verständlich und ohne Sicherheitsjargon dargestellt.
11. **Recovery by Design:** Verschlüsselte Backups, Export und Wiederherstellung sind Kernanliegen mit Konflikt- und Integritätsprüfung.
12. **Verifiable Engineering:** Sicherheits-, Daten- und Releasebehauptungen werden durch Tests, Abhängigkeitsinventar und nachvollziehbare Dokumentation prüfbar.
13. **Reuse First:** Bewährte offene Komponenten und Standards werden bevorzugt, ohne Kernfunktionen von einem Anbieter abhängig zu machen.
14. **No Silent Data Loss:** Konflikte, Löschung, Teilzustellung und fehlgeschlagene Sicherung werden sichtbar und nicht still überschrieben.

## Nichtimplementierungsstatus

Nichts in diesem Dokument ist eine Aussage über eine vorhandene Implementierung. Tauri, Rust Core, SQLite/Blob und Plugin-Sandbox sind Vorschläge. Nostr ist als verpflichtende Produktentscheidung festgelegt, seine konkrete Implementierung bleibt zu entwerfen.
