# Dokumentensynchronisation v2

## Zweck und Status

Dokumente im Windows-M2-Entwicklungsclient verwenden ausschließlich das
signierte Protokoll `lifeledger.document.v2`. Die v1-Entwicklungsform ist nicht
bestandskompatibel. Vorhandene Produktionsdaten gibt es in dieser frühen Phase
nicht; inkompatible Testprofile dürfen nach einem Backup zurückgesetzt werden.
Die Anwendung löscht dabei weder bestehende Dokumente noch Schlüssel
automatisch.

Die hier beschriebenen Abläufe sind durch automatisierte Tests nachgewiesen.
Windows-Hello, reale Relays, zwei reale Windows-PCs sowie der NSIS-Installer
bleiben bis zur manuellen Abnahme `NOT_VERIFIED`.

## Datenfluss

Das folgende Diagramm beschreibt den implementierten Entwicklungsstand. Die
Dokumentmetadaten bleiben bis zum autorisierten Endgerät im Marmot-Gruppenpfad
verschlüsselt; der Dateiblob besitzt zusätzlich eine frische Übertragungs-
Verschlüsselung und wird lokal in SQLCipher bzw. verschlüsselten Blobdateien
gespeichert.

```mermaid
sequenceDiagram
  title Dokumentmetadaten, Platzhalter und Backfill v2
  participant Source as Quellgerät
  participant Relay as Untrusted Relay/Marmot
  participant Target as Zielgerät
  Source->>Source: Blob lokal verschlüsselt speichern
  Source->>Source: v2-Metadaten signieren
  alt Rohgröße innerhalb beider bisheriger Limits
    Source->>Source: Blob unter frischem Transfer-Key verschlüsseln
    Source->>Relay: vollständiges v2-Event über Marmot
  else Quelllimit überschritten
    Source->>Relay: nur verschlüsselte Metadaten
  end
  Relay->>Target: autorisiertes Gruppenereignis
  Target->>Target: Signatur, Gerät, Widerruf und Zieltyp prüfen
  alt vollständiges Event
    Target->>Target: Hash und AEAD-Blob prüfen, lokal speichern
  else Metadaten ohne Inhalt
    Target->>Target: Platzhalter und Backfill-Zustand persistent speichern
  end
  Target->>Relay: signierte Inhaltsanforderung nach zulässiger Limitänderung
  Relay->>Source: Inhaltsanforderung
  Source->>Source: Gerät, Widerruf, Dokument, Hash und beide Limits prüfen
  alt zulässig
    Source->>Relay: zielgebundene verschlüsselte Inhaltsantwort
    Relay->>Target: Inhaltsantwort
    Target->>Target: Anfragebindung, AEAD und Hash prüfen
    Target->>Target: Platzhalter atomar ersetzen
  else blockiert oder Quelle fehlt
    Source->>Source: Fehler-/Blockadezustand persistent behalten
  end
```

## Persistente Zustände

```mermaid
stateDiagram-v2
  title Zustände eines fehlenden Dokumentinhalts
  [*] --> blocked_local_limit: Ziel-Limit zu niedrig
  [*] --> pending_request: Ziel-Limit ausreichend
  blocked_local_limit --> pending_request: Limit erhöht
  pending_request --> requested: Anforderung veröffentlicht
  pending_request --> failed: dreimalige Publikation fehlgeschlagen
  requested --> completed: Inhaltsantwort geprüft und gespeichert
  requested --> failed: Integrität oder lokale Löschung fehlgeschlagen
  [*] --> pending: autorisierte Anforderung an Quelle
  pending --> blocked_limit: Quell-Limit zu niedrig
  blocked_limit --> pending: Quell-Limit erhöht
  pending --> sent: Inhaltsantwort veröffentlicht
  pending --> revoked: Gerät widerrufen
  pending --> failed: Quelle fehlt, Dokument geändert oder Integrität fehlt
```

Ein erfolgreicher zweiter Request erzeugt kein zweites Dokument. `document_id`
und `document_version` bleiben stabil; `nostr_document_seen`, die Primärschlüssel
der Backfill-Tabellen und die vorhandene `DocumentReference` verhindern Replay-
Duplikate. Ein `failed`-Zustand bleibt sichtbar und wird nicht unbegrenzt
automatisch wiederholt.

## Sicherheitsgrenzen

- Eine Nostr-Signatur allein autorisiert nichts. Der Unterzeichner muss außerdem
  als konkrete Geräte-Epoche genehmigt, kompatibel und nicht widerrufen sein.
- Inhaltsanforderungen nennen nur stabile Referenzen, Größen und Hashes. Sie
  enthalten keine Dateinamen oder Dateiinhalte außerhalb des verschlüsselten
  Marmot-Gruppenpfads.
- Der Metadateninhalt enthält Dateiname, Größe, Typ, Hash und stabile IDs. Im
  verschlüsselten Event fehlt der Dateiblob für einen Platzhalter vollständig.
- Das Quellgerät prüft sowohl sein eigenes Limit als auch das von der
  autorisierten Zielgeräte-Epoche mitgesendete wirksame Limit.
- Der Zielclient akzeptiert eine Inhaltsantwort nur für seine Geräte-ID, die
  persistierte Versions-/Hashbindung und die zuvor veröffentlichte Request-ID.
- Backup und Restore erfassen die Backfill-Tabellen zusammen mit der
  verschlüsselten SQLCipher-Datenbank. Ein nicht übertragener Platzhalter bleibt
  deshalb nach Neustart oder Restore ausstehend.

## Kompatibilität und Rücksetzung

Der v2-Entwicklungsstand besitzt bewusst keinen v1/v2-Dual-Stack. Ein älterer
v1-Client verwirft unbekannte v2-Dokumentereignisse. Testprofile mit v1-Zustand
sollen vor einer v2-Abnahme gesichert und erforderlichenfalls neu angelegt
werden; vorhandene Dateien und Schlüssel werden nicht automatisch gelöscht.
