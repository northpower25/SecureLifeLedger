# ADR 0002: Local-first und Offline-Betrieb

- Status: Accepted
- Datum: 2026-12-29
- Umfang: Produktentscheidung

## Entscheidung

SecureLifeLedger ist local-first. Lokales Lesen, Schreiben, Suchen und Wiederherstellen funktionieren ohne Internet. Synchronisation und Austausch sind optional, nach außen sichtbar und niemals Voraussetzung für Kernfunktionen.

## Kontext

Die primäre Lebensdatenablage darf nicht von der Verfügbarkeit eines fremden Dienstes abhängen. Netzwerkzugriffe erzeugen zusätzliche Offenlegung und sind deshalb explizit zu steuern.

## Gründe

- Verfügbarkeit ist unabhängig vom Betreiber.
- Offline-Betrieb reduziert Abhängigkeit und Datenabgabe.
- Konflikte und Netzwerkausfälle können kontrollierter behandelt werden.

## Konsequenzen

- Lokale Ablage ist führende Anwendungsquelle.
- Netzwerkoperationen erhalten Status, Fehler und Wiederholungsstrategie.
- Offline-Bearbeitung erzeugt Konflikte, die nicht still überschrieben werden.
- Kein Pflicht-Backend darf für Kernfunktionen erforderlich sein.

## Nicht beschlossen

Diese ADR legt weder Datenbank-, Cache-, Konflikt- noch Synchronisationsprotokoll fest.

## Offene Fragen

- Welche Konfliktauflösung ist für jeden Datentyp erlaubt?
- Welche Daten dürfen lokal gecacht werden?
- Wie werden Netzwerk- und Gerätereparaturen dem Benutzer transparent kommuniziert?
