# ADR 0005: Plattform/Client mit Tauri 2 und Web UI

- Status: Proposed
- Datum: 2026-12-29
- Umfang: Plattformentscheidung

## Vorschlag

Tauri 2 soll als Desktop-Host mit einer Web-UI erwogen werden. Der Vorschlag trennt UI, Rust-Kern und Betriebssystemzugriff durch die Tauri-Grenze. Die Entscheidung ist noch nicht getroffen.

## Kontext

Eine gemeinsame Web-UI kann Windows-first und spätere Plattformen unterstützen. Tauri bringt eine zusätzliche Vertrauens- und Abhängigkeitsgrenze. Web-Technologie darf nicht implizit als sicherer Speicher oder sicherer Prozess gelten.

## Bewerte Optionen

- Tauri 2 mit Web UI.
- Native UI je Plattform.
- Electron-artiger Browserprozess.
- Komplette reine Webanwendung als lokale oder gehostete Variante.

## Bewertung

**Tauri 2**

- Vorteil: gemeinsamer Rust-Kern, kleinere native Oberfläche als alternatives Node-Modell.
- Nachteil: WebView-, IPC-, Paketierungs- und Update-Risiken.

**Native UI**

- Vorteil: bessere Plattformintegration.
- Nachteil: Plattformduplication und höhere Portierungskosten.

**Browser-Webanwendung**

- Vorteil: einfache Installation.
- Nachteil: Browser-Speicher, Abhängigkeit vom Browsermodell und Hostingrisiken.

## Bedrohungen

- UI-Injection oder manipulierte Web-Inhalte.
- IPC-Missbrauch zwischen UI und Core.
- Unsichere Deep Links und Dateiauswahl.
- Schwache Update- oder Paketlieferkette.

## Vorgeschlagene Mitigations

- Kleinste IPC-Oberfläche.
- Strikte Eingabe- und Capability-Validierung.
- Keine Secrets in Renderer-Storage.
- Explizite Berechtigungsprüfung im Rust-Kern.
- Separate Update- und Paketprüfung.

## Konsequenzen bei Annahme

- Windows-Paketierung und WebView-Laufzeit werden Teil des Releases.
- UI darf nicht unmittelbar auf lokale Ablage zugreifen.
- Native Dateizugriffe passieren über begrenzte Host-APIs.

## Offen

- Ist Tauri 2 für alle geplanten Plattformen geeignet?
- Welche WebView-/Browser-Unterstützung ist verpflichtend?
- Wie wird die Update-Signatur geprüft?
- Gibt es eine nicht-WebView-Alternative für besonders sensible Umgebungen?
