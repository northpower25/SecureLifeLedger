# ADR 0007: Verschlüsselte SQLite plus getrennte Blobs

- Status: Proposed
- Datum: 2026-12-29
- Umfang: Lokale Ablage

## Vorschlag

SQLite soll strukturierte Daten verwalten; große oder binäre Inhalte sollen als getrennte Blobs gespeichert werden. Verschlüsselung ist als Ziel vorgesehen, aber keine konkrete Verschlüsselung, kein konkretes Verschlüsselungsformat und keine Schlüsselableitung sind hier beschlossen.

### Diagramm: Vorgeschlagene Datenhaltung

Das Modell ist **Proposed**. Es zeigt die beabsichtigte Objekttrennung, ohne eine
Verschlüsselungs- oder Schlüsselhierarchie zu behaupten.

```mermaid
flowchart TB
  Core["Rust Core"] -->|"versionierte Datensatzoperation"| Model["Gemeinsame Objekt- und Migrationslogik"]
  Model --> Meta["SQLite-Datenbank<br/>Metadaten und Indizes"]
  Model --> Blob["Getrennte Blob-Ablage<br/>große oder binäre Inhalte"]
  Key["Schlüsselquelle und Schutzverfahren<br/>noch offen"] -.-> Meta
  Key -.-> Blob
  Backup["Konsistenter Backup-/Exportpfad<br/>noch offen"] --> Model
```

Metadaten- und Blobzustand müssen gemeinsam versioniert, gesichert und
wiederhergestellt werden. Lesbare Metadaten, Atomarität und Integritätsprüfung
bleiben zu entscheiden.

## Kontext

SQLite bietet lokale Transaktionen und Abfragemöglichkeiten. Große Anhänge können die Datenbankgröße und Sicherungsmodelle unnötig belasten. „Verschlüsselte SQLite“ darf keine konkret kryptografische Behauptung enthalten, bevor Format, Schlüssel und Threat Model festgelegt sind.

## Bewerte Optionen

- Verschlüsselte SQLite plus getrennte Blobs.
- Eine unverschlüsselte SQLite-Datenbank plus verschlüsselte Anhänge.
- Ein eigenes Binärformat.
- Ein oder mehrere dokumentierte Plattformdatenbanken.

## Bedrohungen

- Metadatenlecks in Dateinamen, Datenbankseiten oder Indexdaten.
- Verlust bei unvollständiger Transaktion oder Inkonsistenz.
- Offene temporäre Dateien oder Kopien.
- Unsichere Schlüssel- oder Backupkopie.
- Zu breite lokale Datenbankzugriffe.

## Vorgeschlagene Mitigations

- Core-only Zugriffe.
- Metadatenminimalismus.
- Atomare Datenbank- und Blobzustände.
- Gezielte Integritätsprüfung bei Import.
- Separater Backup- und Export-Pfad.
- Keine Behauptung über forensisch sichere Löschung.
- Keine kryptografische Primitive wird in diesem Dokument festgelegt.

## Konsequenzen bei Annahme

- Datenmodelle benötigen lokaler Schlüssel- und Objektversionierung.
- Migrationen betreffen Datenbank und Blobs gemeinsam.
- Sicherung muss konsistente Snapshots prüfen.

## Offen

- Welches Verschlüsselungsformat wird gewählt?
- Welche Metadaten bleiben lesbar und welche Schutzwirkung wird ihnen zugeschrieben?
- Wie werden Blob-Dateinamen, Größen und Integrität geprüft?
- Wie werden Datenbank- und Blob-Konflikte behoben?
