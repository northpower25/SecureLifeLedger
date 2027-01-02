# Modulgrenzen

## Grenzmodell

Jedes Modul besitzt einen klaren Zweck und darf Daten nur über definierte Schnittstellen weitergeben. Grenzüberschreitungen müssen erlaubt, begrenzt und protokollierbar sein.

### Diagramm: Erlaubte Modulabhängigkeiten

Das Diagramm zeigt den vorgeschlagenen Rechtepfad; die Module sind in R0 nicht
implementiert.

```mermaid
flowchart LR
  subgraph Host["Plattformhost"]
    UI["UI"]
    Core["Rust Core<br/>Policy und Validierung"]
    UI -->|"begrenzte Anfrage"| Core
  end

  subgraph Local["Lokale Daten- und Erweiterungsgrenzen"]
    Storage["Lokale Ablage"]
    Plugin["Plugin-Sandbox"]
    Core -->|"Core-only Operation"| Storage
    Core -->|"deklarative Capability"| Plugin
    Plugin -->|"validiertes Ergebnis"| Core
  end

  subgraph Network["Externer Transport"]
    Transport["Transportadapter"]
    Relay["Untrusted Relay"]
    Core -->|"freigegebenes Paket"| Transport
    Transport --> Relay
  end

  UI -. "kein direkter Zugriff" .-> Storage
  Plugin -. "kein Schlüssel-, Storage- oder Netz-Zugriff" .-> Transport
```

Gestrichelte Kanten sind ausdrücklich verbotene Direktzugriffe. Eine positive
Kante begründet noch keinen implementierten Vertrag. Der kleine, in R1
ergänzte Windows-Testhost besitzt ausschließlich den im
[Windows-Testhost](../development/WINDOWS_TEST_HOST.md) dokumentierten
Statuspfad. Identity, Storage, Transport und Plugin bleiben nicht integriert.

## Modul: Benutzeroberfläche

**Verantwortung:** Eingabe, Darstellung, Benutzerfreigabe, Status und lokale Navigation.

**Darf:** Benutzeraktionen auslösen und lokale Eingaben übertragen.

**Darf nicht:** Geheimnisse eigenständig verwalten, Transportdienste direkt umgangen adressieren oder lokale Lösch- oder Berechtigungsstatus erfunden darstellen.

**Angriffsflächen:** Eingaben, beschädigte Darstellung, Download-/Dateiauswahl, Session-Hijacking und injizierte Inhalte.

## Modul: Rust Core

**Verantwortung:** Validierung, Geschäftsregeln, Berechtigungsprüfung, Schlüsselbezug über festgelegte Schnittstellen, Synchronisationskoordination und Plugin-Policy.

**Darf:** Alle legitimen lokalen Datenoperationen ausführen und Capabilities erteilen.

**Darf nicht:** Ein Plugin oder UI zum impliziten Vollzugriff auf alle Daten berechtigen.

**Angriffsflächen:** Unsichere Deserialisierung, fehlerhafte Berechtigungen, Speicherfehler und Abhängigkeitsrisiken.

## Modul: Lokale Ablage

**Verantwortung:** Persistenz von Datensätzen, Indizes und Blobs.

**Darf:** Nur über Core-Operationen Daten lesen oder schreiben.

**Darf nicht:** Einem Plugin oder Transportmodule direkten Schlüsselzugriff gewähren.

**Angriffsflächen:** lokaler Betriebssystemzugriff, Kopien, Backups, Datenbankabsturz, Metadatenexfiltration und Medienrestores.

## Modul: Transport

**Verantwortung:** Nostr-Protokolle, Relaiswahl, Paketversand und Empfang.

**Darf:** Austauschpakete erstellen und empfangene Pakete an den Core zur Prüfung übergeben.

**Darf nicht:** Rohdaten unbeobachtet an Dritte senden oder Eingangsübernahme ohne Core-Validierung.

**Angriffsflächen:** Relay-Masquerading, Metadatenlecks, Wiederholungsangriffe, Zustellungstrennung und Relay-Löschung.

### Dokumentensynchronisation v2 im Windows-Testhost

Innerhalb des aktuellen R1/M2-Testhosts liegt die Protokollprüfung in
`document_transfer_event.py` und `document_request_event.py`. Die persistenten
Backfill-Zustände und die Autorisierung verbleiben in `nostr_sync.py`; lokale
Blob-Verschlüsselung und Integrität liegen in `document_blobs.py`, Darstellung
und Zugänglichkeit in der Windows-UI.

Der Transport darf signierte v2-Hüllen nur über den Marmot-Gruppenpfad
veröffentlichen. Er darf weder Gerätefreigabe noch lokale Limits entscheiden.
Die UI darf Platzhalter und Fehler anzeigen, aber keinen unvollständigen Stand
als vollständiges Dokument behandeln. Das detaillierte v2-Diagramm steht in
[`document-sync-v2.md`](document-sync-v2.md).

## Modul: Plugin-Runtime

**Verantwortung:** Ausführung isolierter Erweiterungen mit deklarativen, vom Core geprüften Fähigkeiten.

**Darf:** Nur ausdrücklich erlaubte Dateien, Felder und Netzoperationen.

**Darf nicht:** Ungeprüften Speicherzugriff, Host-Prozesse oder versteckte Nebenkanäle verwenden.

**Angriffsflächen:** Capability-Fehler, Speicherfehler in Host-Integration, Supply-Chain-Komponente und Ressourcenerschöpfung.

## Schnittstellenregeln

- Keine Weitergabe von Geheimnissen in unspezifischen allgemeinen JSON-Schnittstellen.
- Einmalige, zeitlich begrenzte Capability statt dauerhafter Rechte.
- Daten werden vor Ablage oder Weitergabe gegen Schema und Grenzen geprüft.
- Rückgabewerte enthalten Status, Fehlerklasse und Betroffene, nicht unnötige Inhalte.
- Fehler dürfen keine lokalen oder Fernzugriffe offenlegen.
- Jede Moduleinbindung benötigt ADR und Bedrohungsanalyse.
