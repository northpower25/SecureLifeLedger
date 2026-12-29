# ADR 0006: Rust Core

- Status: Proposed
- Datum: 2026-12-29
- Umfang: Laufzeit- und Modulgrenze

## Vorschlag

Die zentrale lokale Geschäftslogik soll in Rust implementiert werden. Der Core sollte Datenoperationen, Berechtigungen, Validierung, Synchronisationskoordination und Plugin-Capabilities übernehmen.

## Kontext

Das UI-Framework und Backend dürfen keine eigenen Sicherheitsentscheidungen besitzen. Ein kleiner, stark typisierter Core reduziert das Risiko von widersprüchlichen Regeln, ist aber selbst Teil der Softwarelieferkette.

## Bewerte Optionen

- Rust Core mit klarer ABI.
- Ein großer Desktop-Prozess in einer höheren Sprache.
- Direktes UI-/Datenbanksystem ohne separaten Core.
- Mehrere unabhängig implementierte Plattformkerns.

## Bedrohungen

- Unsichere FFI oder IPC-Deserialisierung.
- Abhängigkeitsfehler in der Lieferkette.
- Zu breite Core-Rechte.
- Fehlerhafte Zustandsmaschinen für Freigabe und Widerruf.

## Vorgeschlagene Mitigations

- Kleine, versionierte Schnittstellen.
- Validierung an jeder Grenze.
- Keine direkten Plugin- oder UI-Dateirechte.
- Fehlerklassen statt sensibler Debug-Ausgaben.
- Eigene Test- und Fuzzing-Strategie für Parser und Zustandsübergänge.

## Konsequenzen bei Annahme

- Rust-Toolchain und Abhängigkeitsprüfung werden Teil des Builds.
- Die UI ist ein nicht vertrauenswürdiger Client des Core.
- Storage-, Transport- und Plugin-Module erhalten definierte Schnittstellen.

## Offen

- Welche Teile laufen in derselben oder separaten Prozessebene?
- Welche FFI-/IPC-Serialisierung wird verwendet?
- Wie werden API-Versionen und Migrationen verwaltet?
- Welche Rust-Versionen und Plattform-Targets werden unterstützt?
