# ADR 0008: Nostr und Marmot-Migration

- Status: Proposed
- Datum: 2026-12-29
- Umfang: Transport- und Freigabemodell

## Vorschlag

Nostr bleibt die zugrunde liegende verpflichtende Integrationsrichtung. Marmot soll für eine spätere Migration oder Ergänzung evaluiert werden, sobald Sicherheits-, Mobilitäts- und Geräteanforderungen genauer definiert sind.

## Kontext

Marmot ist in dieser Dokumentation kein festgelegter Nostr-Standard. Die Produktentscheidung zu Nostr ist bereits akzeptiert, nicht jedoch ein konkretes Marmot- oder Migrationformat.

Gemäß dem Prinzip **Reuse First** ist der vorhandene **Legacy-Marmot-Host**
zusammen mit dem Legacy-Inventar und der Reuse-Matrix als **priorisierte
Migrationsbasis** zu evaluieren. Die Inventarbelege zeigen Rust-Code,
Marmot-/Nostr-Abhängigkeiten und einen Zwei-Geräte-Test. Sie belegen keine
Lizenzfreigabe, vollständige Interoperabilität, Windows-Schlüsselspeicher,
Produktionsreife oder Übernahmeentscheidung. Das Legacy-Inventar,
insbesondere `docs/migration/legacy-inventory.md`, ist daher vor einem
Neuentwurf auszuwerten.

### Diagramm: Priorisierter Migrationspfad

Der Ablauf ist ein **Proposed Migrationsentwurf**. Die Legacy-Implementierung
ist ein priorisierter Untersuchungsgegenstand, keine übernommene oder
sicherheitsfreigegebene Komponente.

```mermaid
sequenceDiagram
  participant Legacy as Legacy Nostr/Marmot<br/>Migrationskandidat
  participant Tests as Reproduzierbare Charakterisierung
  participant Contract as Sicherheits- und Kompatibilitätsvertrag
  participant Adapter as Neuer Sync-Adapter
  participant Local as Lokaler Core Eventbus
  participant Relay as Untrusted Relays
  participant Peer as Andere Geräte

  Legacy->>Tests: bestehendes Verhalten mit synthetischen Daten
  Tests-->>Contract: nachgewiesene und offene Fälle
  Contract-->>Adapter: freigegebene Paket-, Geräte- und Fehlerregeln
  Local->>Adapter: expliziter Sync-Auftrag
  Adapter->>Adapter: Identität, Gerät und Widerruf prüfen
  Adapter->>Relay: versioniertes verschlüsseltes Paket
  Relay->>Peer: bestmögliche Zustellung
  alt Prüffehler oder Offline
    Adapter-->>Local: sichtbarer Fehler / Wiederaufnahme
  else Empfängerprüfung erfolgreich
    Peer-->>Peer: gemäß Vertrag lokal übernehmen
  end
```

Eine fehlende Lizenz-, Interoperabilitäts- oder Hardwareprüfung blockiert die
Übernahme. Der lokale Eventbus ersetzt weder Relays noch Nostr-Kompatibilität.

## Bewerte Optionen

- Direktes Nostr-Transportmodell mit eigener Anwendungsschicht.
- Marmot-basierte Anwendungsebene, zuerst auf Basis des Legacy-Marmot-Hosts evaluiert.
- Marmot-Migration mit formaler Nostr-Kompatibilitätsversion und nachgewiesener Legacy-Kompatibilität.
- Nostr bleibt dauerhaft ohne Marmot.
- Vollständiger Ersatz-Neuentwurf des Marmot-Hosts.

## Bedrohungen

- Metadaten- und Relay-Tracking.
- Paketverlust, Wiederholung und Zustellungsumkehr.
- Geräteverlust oder neue Geräte ohne sicheren Wiederherstellungsweg.
- Unterschiedliche Implementierungen und unvollständige Migration.
- Widerruf funktioniert auf alten oder entfernten Kopien nicht.

## Vorgeschlagene Mitigations

- Transportformat mit Version, Größe und Integritätsprüfung.
- Empfänger- und Geräteprüfung vor Anzeige.
- Relays als untrusted Infrastruktur behandeln.
- Duale Migration mit explizitem Export und Rohprotokollstatus.
- Widerrufszustände sichtbar machen, nicht als globale Löschung darstellen.

## Konsequenzen bei Annahme

- Ein klarer Protokolladapter wird erforderlich.
- Relay- und Gerätepakete brauchen separate Zustandsmodelle.
- Migrationstests decken alte und neue Paketversionen ab.

## Offen

- Welche Marmot-Fähigkeiten sind für das Produkt tatsächlich notwendig?
- Welche Nostr-Events werden dauerhaft unterstützt?
- Wie werden Geräteverluste und Identitätsmigrationen behandelt?
- Welche Kompatibilitätsversionen werden garantiert?
