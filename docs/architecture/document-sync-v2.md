# Dokumentensynchronisation v2

## Zweck, Zielgruppe und Status

Das Windows-M2-Entwicklungsgerät synchronisiert synthetische Dokumente nur
über signierte `lifeledger.document.v2`-Nachrichten. Kleine Dokumente behalten
den bestehenden vollständigen Single-Event-Pfad. Größere Dokumente werden
innerhalb des verschlüsselten Marmot-Gruppenpfads in signierte Blöcke aufgeteilt.

Dieser Text beschreibt den Entwicklungsstand, keine Produktivfreigabe.
Bestehende Schlüssel, Identitäten und Dokumente werden nicht gelöscht.
Die bisherigen automatisierten v2-Tests gelten als ausgeführter Nachweis; die
neuen FIX-003-Fälle sind hinzugefügt, aber für diesen Änderungsstand noch
`NOT_RUN`. Windows Hello, reale Relais, zwei reale Windows-PCs und der Installer
bleiben `NOT_VERIFIED`.

## Einsteigerablauf

1. Das Dokument wird lokal unter dem lokalen Datenschlüssel AES-GCM-verschlüsselt.
2. Für die Übertragung wird die vorhandene Transferdatei erneut mit einem
   frischen AES-GCM-Schlüssel verschlüsselt.
3. Die Software misst die tatsächliche kompakt serialisierte JSON-Hülle. Ist
   sie höchstens 1 MiB groß, wird der bisherige vollständige Nachrichtenpfad
   verwendet.
4. Sonst wird zuerst ein signiertes Manifest gesendet. Es nennt Transfer-ID,
   Blockanzahl, Gesamtgröße, Dokument-Hash und `compression: "none"`.
5. Danach folgen maximal 1 MiB große JSON-Ereignisse mit je höchstens 512 KiB
   rohen, bereits AES-GCM-verschlüsselten Transferdateibytes.
6. Das Zielgerät speichert Blöcke dauerhaft und kann sie ungeordnet oder
   wiederholt empfangen. Erst nach vollständiger AEAD- und Hash-Prüfung wird
   der Platzhalter atomar durch das Dokument ersetzt.
7. Fehlen Blöcke, fordert das Ziel exakt deren Indizes an. Freigegebene Geräte,
   aktuelle Widerrufszustände, Limits und Protokollkompatibilität werden dabei
   erneut geprüft.

Bei einer Unterbrechung erscheint weiterhin nur ein Platzhalter. Ein Neustart
setzt nicht die freigegebenen Schlüssel zurück und erzeugt kein zweites Dokument.

## Datenfluss und Trust Boundaries

```mermaid
sequenceDiagram
  title Gesicherte Dokumentübertragung v2 mit Blöcken
  participant Source as Quellgerät
  participant Relay as Untrusted Marmot/Relay
  participant Target as Zielgerät
  Source->>Source: lokale AES-GCM-Blob authentifizieren
  Source->>Source: vorhandene AES-GCM-Transferdatei erzeugen
  Source->>Source: echte kompakte JSON-Länge messen
  alt vollständige Hülle <= 1 MiB
    Source->>Relay: lifeledger.document.v2 complete
  else Hülle > 1 MiB
    Source->>Relay: signiertes Manifest, compression none
    Source->>Relay: signierte chunk.v2-Ereignisse, je <= 1 MiB
  end
  Relay->>Target: Ereignisse, beliebige Reihenfolge
  Target->>Target: Signatur, Gerät, Widerruf, Protokoll und Limit prüfen
  Target->>Target: Blöcke persistent und idempotent speichern
  alt alle Blöcke vorhanden
    Target->>Target: Transferdatei AES-GCM und SHA-256 prüfen
    Target->>Target: lokales Dokument atomar freigeben
  else Blöcke fehlen
    Target->>Relay: missing.v2 mit konkreten Indizes
    Relay->>Source: zielgebundene Reanforderung
    Source->>Source: Freigabe, Widerruf, Limits und Quelle erneut prüfen
    Source->>Relay: nur angeforderte signierte Blöcke
  end
```

Das Relay sieht und verarbeitet Transportmetadaten, ist aber weder
Authentifizierungs- noch Autorisierungsinstanz. Die Anwendung bindet jede
Nachricht an Ed25519-Geräteschlüssel, Geräte-Epoche, Dokumentversion, Transfer-ID,
Hash, Empfänger und gegebenenfalls Request-ID. Für zielgebundene Wiederholungen
prüft die Quelle zusätzlich die aktuelle Freigabe der gespeicherten Empfänger-
Epoche, bevor sie erneut veröffentlicht.

## Formate

### Manifest

Das `content_status: "chunked"`-Manifest bleibt in der signierten
`lifeledger.document.v2`-Hülle. `chunk_manifest` enthält:

| Feld | Bedeutung |
| --- | --- |
| `transfer_id` | UUID der AES-GCM-Transferdatei, identisch mit `object_id` |
| `chunk_count` | erwartete Anzahl der Blöcke |
| `total_size` | Klartext-Gesamtgröße des Dokuments |
| `sha256` | SHA-256 des Klartextdokuments |
| `ciphertext_size` | Größe der vollständigen Transferdatei einschließlich Header und Tag |
| `chunk_bytes` | maximal 512 KiB rohe Transferdateibytes pro Block |
| `compression` | ausschließlich `none` |

Das Manifest trägt außerdem Metadaten, Geräte-ID/-Epoche, Dokumentversion,
Patientenbezug und den frischen Transfer-Schlüssel. Der Schlüssel verlässt den
lokalen Host nur in der verschlüsselten Marmot-Gruppe und wird auf dem Ziel
wieder verschlüsselt in der lokalen Datenbank abgelegt.

### Block

`lifeledger.document.chunk.v2` bindet Blockindex, Blockanzahl, tatsächliche
Blockgröße, Block-Hash, Transfer-ID, Dokument-ID/-Version und Gesamt-Hash.
Wiederholte Zustellung verwendet Persistenzschlüssel
`(transfer_id, chunk_index)`. Ein anderer gültiger Block für denselben Index
wird nicht heimlich als Ersatz übernommen; die finale AEAD-Prüfung bleibt
maßgeblich.

`lifeledger.document.missing.v2` ist eine signierte, auf Quellgerät und
Transfer gebundene Reanforderung mit sortierten eindeutigen Indizes. Antworten
tragen `request_id` und `recipient_device_id`, sodass eine alte Antwort nach
einem späteren Request nicht als aktuelle Zustellung verwendet wird.

## Persistente Zustände und Grenzen

Sender persistieren Manifest, Transferzustand, jeden verschlüsselten Block,
Publikationsversuche, Fehler, Empfängerbindung und Zeitstempel. Empfänger
persistieren Manifest, Zustand, jeden akzeptierten Block und den letzten
Missing-Request. Aktive Übertragungen sind auf zwei begrenzt; ein Lauf
veröffentlicht höchstens 16 Blocknachrichten. Wiederholungen stoppen nach fünf
Versuchen und bleiben als sichtbarer, nicht unbegrenzt wiederholter Fehler
bestehen.

Wiederaufnahme:

| Zustand | Sichere Aktion |
| --- | --- |
| `pending`/`sending` | nach Neustart aus Datenbank fortsetzen |
| `waiting_capacity` | nach Abschluss eines aktiven Transfers befördern |
| `blocked_local_limit` | bis zur expliziten höheren Limiteinstellung nicht freigeben |
| `receiving` | vorhandene Blöcke prüfen und gezielt Fehlendes anfordern |
| `complete` | keine zweite Dokumentressource anlegen |
| `failed` | sichtbar stoppen; keine unmodifizierte Dauerwiederholung |

## Bestehende vollständige Outboxen

Ein aus einer älteren v2-Entwicklungsversion stammender vollständiger Eintrag
wird vor jeder erneuten Veröffentlichung entschlüsselt. Überschreitet seine
echte kompakte JSON-Hülle 1 MiB, wird derselbe Übertragungsinhalt in Manifest und
persistente Blöcke überführt. Die große Hülle wird niemals unverändert erneut
gesendet.

Die realen Hostmeldungen `over_4_mib` und
`event too large: application_message (over_4_mib)` werden als permanenter
Dokumentfehler `document_event_too_large_over_4_mib` gespeichert. Ein solches
unverändertes Ereignis wird nicht als generischer `host_error` wiederholt.
Ein vollständiger Legacy-Eintrag wird nur über die Konvertierung in den
Blockpfad wieder aufgenommen.

## Sicherheit, Abbruch und Wiederherstellung

- Nostr-/Ed25519-Signatur allein autorisiert nichts. Geräte-Epoche, Widerruf,
  Importberechtigung und Protokollkompatibilität werden lokal geprüft.
- Replay-Ereignisse werden mit `nostr_document_seen` abgewehrt; Blöcke zusätzlich
  mit eindeutiger Transfer-/Index-Bindung.
- Manipulierte Block-Hashes, unterbrochene Transferdateien, falsche AES-GCM-Tags
  und falsche Gesamt-Hashes führen nicht zur Dokumentfreigabe.
- Eine positive Dateizusammenstellung erzeugt zunächst nur eine neue lokal
  AES-GCM-verschlüsselte Blobdatei. Bei Datenbankrollback bleibt sie höchstens
  als nicht referenziertes lokales Objekt; sie wird nie als vollständig
  angezeigt.
- Widerruf, gelöschte Quelle und gesenkter Empfängerlimit stoppen Ausgabe bzw.
  Freigabe. Identitäts- oder Schlüsseldateien werden dabei nicht gelöscht.
- Backup und Restore enthalten die verschlüsselte SQLCipher-Datenbank und damit
  Manifest-, Block-, Retry- und Missing-Request-Zustände.

## Prüf- und Implementierungsstatus

Vorhandene kleine Transfers behalten die Single-Event-Tests. Für FIX-003 wurden
zusätzlich Tests für folgende Fälle hinzugefügt:

- reale, kompakt serialisierte Envelope-Länge unter 1 MiB;
- synthetische Hostsimulation `over_4_mib` mit exakter Meldung;
- Wiederherstellung einer kompletten Legacy-Outbox über den Blockpfad;
- ungeordnete, doppelte und manipulierte Blöcke;
- Neustart von Sender und Empfänger während eines Teiltransfers;
- persistente Missing-Chunk-Reanforderung bis zur atomaren Freigabe.

Diese neuen Fälle wurden in diesem Übergabestand bewusst `NOT_RUN`. Sie sind
vom Hauptagenten nach Integrationsreview und gezielt auszuführen. Es wird daraus
keine Sicherheits-, Release- oder Phasenfreigabe abgeleitet.
