# ADR 0001: Windows-first und mehrplattformig

- Status: Accepted
- Datum: 2026-12-29
- Umfang: Produktentscheidung

## Entscheidung

Die erste produktive Plattform ist Windows. Die Softwarearchitektur, Datenformate und öffentlichen Schnittstellen werden gleichzeitig so gestaltet, dass weitere Plattformen möglich sind. SecureLifeLedger wird nicht als Windows-exklusive Standardarchitektur entworfen.

## Kontext

Eine klare erste Zielplattform reduziert Implementierungs-, Test- und Paketierungsrisiken. Gleichzeitig darf die lokale Datenhoheit keine Windows-Proprietätsabhängigkeit erzeugen. Diese Entscheidung legt kein Framework für die Implementierung fest.

## Gründe

- Windows wird als anfänglicher Hauptnutzerbedarf priorisiert.
- Plattformneutrale Daten und Schnittstellen reduzieren spätere Migrationen.
- Lokale Funktion, Backup und Export werden plattformunabhängig getestet.

## Konsequenzen

- Windows-Paketierung, Updates und Betriebssystemintegration werden zuerst spezifiziert.
- Datenexport und Import werden nicht als Windows-Sonderformate entworfen.
- Weitere Plattformen benötigen eigene Vertrauens-, UI- und Pakettests.
- Plattformunabhängige Module können unabhängig von Windows gebaut werden.

## Nicht beschlossen

Diese ADR entscheidet nicht über Tauri, Native UI, Framework, Paketformat oder konkrete Betriebssystem-Sandbox.

## Offene Fragen

- Welche Windows-Versionen werden unterstützt?
- Welche lokalen Speicher- und Berechtigungsmodelle gelten pro Plattform?
- Welche Plattformtests sind für ein Release verpflichtend?
