# ADR 0003: Nostr als verpflichtende Integrationsebene

- Status: Accepted
- Datum: 2026-12-29
- Umfang: Produktentscheidung

## Entscheidung

Nostr ist die verpflichtende offene Integrationsebene für den zukünftigen Geräte- und Datenaustausch. Nostr darf nicht durch ein geschlossenes Backend ersetzt werden, und die konkrete Protokoll-, Bibliotheks- und Migrationfestlegung bleibt Gegenstand weiterer ADRs.

## Kontext

Das Produkt benötigt einen offenen Transport- und Identitätsanschluss, ohne einen Betreiber als Pflichtpunkt festzuschreiben. Nostr bietet eine passende offene Integrationsrichtung, ersetzt aber weder Datenbank-, Identitäts-, Geräte-, Kryptografie- oder Widerrufsdesign.

## Gründe

- Offener Transport ohne Pflichtkonto.
- Mehrere Relays und unabhängige Clients bleiben möglich.
- Identitäts- und Gerätebezug werden als Teil eines offenen Ökosystems entworfen.

## Konsequenzen

- Relays sind untrusted Infrastruktur und keine Quellen zwingender Vertraulichkeit.
- Metadaten, Dauerhaftigkeit und Löschung unterliegen fremden Bedingungen.
- Jede Nostr-Funktion benötigt Paket-, Größen-, Wiederholungs- und Fehlerdesign.
- Marmot kann als Migration geprüft werden, ersetzt diese Entscheidung aber nicht.

## Bedrohungen und Mitigations

- **Relay-Speicherung/Tracking:** Datenminimierung und sichtbare Relaywahl.
- **Relay-Manipulation:** Empfänger-, Paket- und Integritätsprüfung nach finalem Entwurf.
- **Relay-Ausfall:** Lokale Daten und Konfliktstatus bleiben verfügbar.
- **Unkontrollierte Löschung:** Keine globalen Löschgarantien.

## Offene Fragen

- Welche Ereignistypen werden vom Produkt verwendet?
- Welche Relay-Auswahl und Fallback-Strategie ist nachvollziehbar?
- Wie werden Identität, Gerätebindung und Widerruf über Nostr abgebildet?
