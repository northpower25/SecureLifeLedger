# Windows-Entwicklungs-/Testhost

## Status und Zweck

**Implementiert:** M1-Grundfunktion. Der Tauri-Host startet als lokale
Windows-x64-Anwendung, zeigt den tatsächlichen Komponentenstatus an und lässt
sich als unsignierter NSIS-Entwicklungsinstaller bauen.

**Nicht aktiviert:** Legacy-Identity, Passkey/TOTP, Windows Hello/DPAPI,
Nostr/Marmot, Geräte-Lifecycle, SQLCipher, Recovery und persistente
Synchronisationszustände. Diese Funktionen erscheinen als
`NOT_IMPLEMENTED`; die Oberfläche erzeugt keine Scheinerfolge.

Das Artefakt ist `Development/Test Build – Not for Production Use`. Es besitzt
keine Produktiv-, Release-, Sicherheits-, Rechts- oder Migrationsfreigabe.
Die R1-Phasenentscheidung sowie Rechts- und unabhängige Security-Gates bleiben
separat erforderlich.

## Verantwortungsgrenze

Die Oberfläche ruft ausschließlich den lokalen Hoststatus ab. Sie besitzt
keinen direkten Storage-, Nostr- oder Legacy-Prozesszugriff. Das verhindert,
dass dieser M1-Pfad eine ungenehmigte Integration als aktiv kennzeichnet.

### Diagramm: Implementierte Hostgrenze

```mermaid
flowchart LR
  subgraph Implemented["Implementiert: Windows-Testhost"]
    UI["Weboberfläche<br/>deutsche Statusansicht"]
    IPC["Lokaler Tauri-IPC<br/>get_host_status"]
    Core["Rust-Hostvertrag<br/>Komponentenstatus"]
    UI --> IPC
    IPC --> Core
  end

  Legacy["Legacy: Identity / Nostr / SQLCipher<br/>nicht eingebunden"]
  Relay["Externe Relays<br/>nicht verbunden"]
  Data["Persistente Testdaten<br/>nicht erzeugt"]

  Core -. "NOT_IMPLEMENTED" .-> Legacy
  UI -. "kein direkter Zugriff" .-> Relay
  UI -. "kein direkter Zugriff" .-> Data
```

Das Diagramm beschreibt ausschließlich den in diesem Änderungsstand vorhandenen
Host. Die gestrichelten Verbindungen sind keine Implementierungszusagen.

## Reproduzierbarer Build

Voraussetzungen und gepinnte Versionen:

- Windows Server 2022 bzw. Windows 10/11 x64 mit aktuellem WebView2;
- Node.js 22.13.0 und npm 10.9.2;
- Rust 1.100.1 mit `x86_64-pc-windows-msvc`;
- Visual Studio 2022 Build Tools mit MSVC-C++-Werkzeugkette.

Prüfung und Build:

```powershell
npm ci
npm run test:windows-host-ui
cargo test -p securelifeledger-windows-test-host --locked
npm run windows-host:build
```

Der Workflow
[`.github/workflows/windows-test-host.yml`](../../.github/workflows/windows-test-host.yml)
erzeugt ausschließlich ein `actions/upload-artifact`-Artefakt. Er veröffentlicht
keinen öffentlichen Release. Das Manifest nennt Commit, Version,
Architektur, SHA-256 und CI-Nachweis. Der Installer enthält keine privaten
Schlüssel oder Test-Credentials.

## Installer- und Testgrenzen

Die CI führt die Installation im aktuellen Benutzerkontext ohne Administrator-
Anforderung aus, startet die installierte EXE, beendet sie und führt die
Deinstallation aus. Der Build ist nicht signiert; Windows SmartScreen kann vor
dem Start des unbekannten Herausgebers warnen.

Es werden keine Testdaten gespeichert. Der Herstellerpfad wird daher erst für
spätere, ausdrücklich freigegebene Storage- oder Identity-Meilensteine benutzt.

## Manuelle Windows-Abnahme

| Fall | Erwartung | Status |
| --- | --- | --- |
| Installer starten | Keine Administratorfrage; Development-/Test-Kennzeichnung sichtbar | `NOT_RUN` bis manuelle Windows-Abnahme |
| Anwendung starten | Statusseite mit sieben Bereichen wird geöffnet | `NOT_RUN` |
| Status aktualisieren | `IMPLEMENTED` nur für Host und Diagnostik | `NOT_RUN` |
| Nicht aktive Bereiche | `NOT_IMPLEMENTED`, niemals Erfolg | `NOT_RUN` |
| Anwendung beenden | Prozess beendet sich vollständig | `NOT_RUN` |
| Deinstallation | Anwendung wird aus dem Benutzerkontext entfernt | `NOT_RUN` |
| SmartScreen | Nicht signierter unbekannter Herausgeber wird transparent erkannt | `NOT_RUN` |

Führe die Prüfung ausschließlich mit synthetischen Daten auf einer
Windows-x64-Testmaschine aus und protokolliere Commit, Windows-Version,
Ergebnis, Grund und Nachweis.

## Nächster Integrationsschritt

Vor M2 ist die jeweilige Legacy-Identity-Kandidatenauswahl mit Rechts- und
Security-Freigabe zu bestätigen. Erst danach dürfen Adapter auf Quellbasis des
gepinnnten Legacy-Commits `5b703d54cab68a9f6ce818089e83441fe1c48a2e` ergänzt
werden. Diese Hoständerung übernimmt absichtlich noch keine Legacy-Quelle.
