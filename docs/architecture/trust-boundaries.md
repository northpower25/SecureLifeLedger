# Vertrauensgrenzen

## Trust-Übersicht

1. **Nutzergerät:** Schwer kontrollierbarer lokaler Host mit Betriebssystem, Benutzerrechten, Malware und Speichermedien.
2. **SecureLifeLedger UI:** Nicht eigenständige Vertrauensdomäne für Sicherheitsentscheidungen.
3. **Rust Core:** Primärer lokaler Entscheidungs- und Policy-Bereich.
4. **Lokale Ablage:** Datenanhalt, nicht automatisch vertrauenswürdig gegen lokalen Diebstahl.
5. **Gerät des Empfängers:** Außenliegend, Nutzungs- und Wiederherstellungsrisiko.
6. **Nostr-Relays:** Nicht vertrauenswürdig für Vertraulichkeit, Verfügbarkeit oder Löschung.
7. **Plugins:** Nicht Teil des Kernvertrauens; nur Capability-basierter Zugriff.
8. **Updates und Paketierung:** Vertrauenswürdige Lieferkette erforderlich.
9. **Backups:** Separater Speicher mit eigenen Zugriffspfaden.

### Diagramm: Vertrauenszonen

Die Zonen sind ein **Bedrohungsmodell-Entwurf**. Sie trennen bestätigte
Produktprinzipien von noch offenen Schutzmechanismen.

```mermaid
flowchart LR
  subgraph Device["Vertrauensgebiet des lokalen Geräts"]
    UI["UI<br/>keine Sicherheitsautorität"]
    Core["Rust Core<br/>vorgesehene Policy-Domäne"]
    Store["Lokale Datenhaltung<br/>Ablageschutz offen"]
    Backup["Lokales oder nutzerverwaltetes Backup"]
    UI --> Core
    Core --> Store
    Core --> Backup
  end

  subgraph PluginZone["Plugin-Grenze"]
    Plugin["Community-Plugin<br/>nur Capabilities"]
  end

  subgraph External["Untrusted oder externe Infrastruktur"]
    Relay["Nostr-Relay<br/>Metadaten und Löschung unbestimmt"]
    Peer["Empfängergerät<br/>kompromittierbar"]
    Cloud["Optionale NAS-/Cloud-Ablage<br/>BYOK und Schutz offen"]
  end

  Core -->|"zeitlich begrenzte Capability"| Plugin
  Core -->|"verschlüsseltes Paket<br/>Verfahren geplant"| Relay
  Relay --> Peer
  Core -->|"nur explizit konfiguriert"| Cloud
```

Die Platzierung innerhalb einer Zone bedeutet keine Integritätsgarantie.
Insbesondere bleiben Host-Zugriff, Relay-Speicherung, Empfängerkompromittierung
und Backup-Sicherheit gesonderte Risiken.

## Annahmen

- Das Betriebssystem kann Informationen auslesen, wenn es vollständigen lokalen Zugriff besitzt.
- Relay-Betreiber können Metadaten sehen und Datenpakkete speichern, sofern das Transportprotokoll dies offenlegt.
- Andere Geräte sind kompromittierbar.
- Eine Benutzer-Einwilligung ist keine automatische Gewähr für sicheren Empfang.
- Lokale Dateien können durch Export, Snapshot, Swap, Forensik oder undefinierte Löschung erhalten bleiben.

## Bedrohungen und Mitigations

| Bedrohung | Auswirkung | Mitigation |
|---|---|---|
| Schadsoftware auf dem Host | Auslesen lokaler Daten oder Missbrauch der UI | Least Privilege, Datenbegrenzung, nachvollziehbare Geräteauthentisierung, Kern- und UI-Trennung |
| Kompromittiertes Plugin | Datensammlung, Ressourcenmissbrauch | Wasmtime/WIT-Sandbox, Capabilities, Größe-/Zeitlimits, Signatur-/Liste nach Entwurfsentscheidung |
| Böswilliges Relay | Beobachtung, Manipulation, Verzögerung | Paketprüfung, Wiederholungsschutz nach finalem Entwurf, mehrere Relays, keine zentrale Vertraulichkeitsannahme |
| Verlust oder Diebstahl Gerät | Offenlegung lokaler Daten | Gerätezugriffskontrolle, Sperrzeiten, lokale Schutzkonfiguration, sichtbare Remote-/Wiederherstellungsregeln |
| Kompromittierter Empfänger | Weitergabe an Dritte | Empfängerauswahl, Widerruf und minimierte Daten, klare Nutzerhinweise |
| Korrupte oder bösartige Aktualisierung | Hostübernahme | Versionierung, Signaturprüfung und Update-Prozess werden in einem separaten ADR zu beschließen sein |
| Bösartige Backup-Daten | Wiederherstellung von Schadobjekten | Quarantäne, Schema- und Integritätsprüfung |

## Relay-Löschgrenzen

Ein Relay ist:

- kein lokaler Speicher unseres Systems,
- nicht zur Löschung gezwungen,
- nicht garantierter Empfänger eines Löschbefehls,
- potenziell mit Protokoll-, Backup- oder Cachekopien ausgestattet,
- ein von Betreiberbedingungen abhängiger Ort.

**Eine Löschanfrage kann nur ausdrücken:** „Markiere diese Referenz oder dieses Paket bei diesem Relay als löschbar.“

**Sie garantiert nicht:**

- Löschung in allen Relays,
- Entfernung von Backups,
- Entfernung von bereits empfangenen lokalen Kopien,
- Unkenntlichmachung von Metadaten,
- vollständige Löschung des Speichermediums,
- Rücknahme eines Pakets von einem kompromittierten Empfänger.

Das Produkt darf deshalb keine Meldung wie „unwiderruflich gelöscht“ verwenden, solange nicht eine technische und rechtliche Prüfung das konkrete Szenario abdeckt.

## Nichtimplementierte Vertrauensbeweise

Aktuell existieren keine beschlossenen oder implementierten Nachweise für:

- Gerätevertrauen,
- Remote-Widerruf,
- Relay-Integrität,
- kryptografische Post-Quanten-Garantien,
- physische Medienlöschung,
- Plugin-Signatursicherheit,
- Schutz bei kompromittierter Host-Sitzung.
