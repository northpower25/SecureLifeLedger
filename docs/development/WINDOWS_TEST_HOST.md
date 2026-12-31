# Windows-M2-Entwicklungs-/Testhost

## Status und Zweck

Der Tauri-Host integriert den gepinnten Legacy-Stand
`northpower25/LifeLedger@5b703d54cab68a9f6ce818089e83441fe1c48a2e` für
interne Tests mit ausschließlich synthetischen Daten. Der Source-Hash des
verifizierten Archivs ist
`226df5abf4f107c8b90ed7d0970172f156328d9f00e395e61513c0dd03b6ecc5`.

Implementierte Bedienpfade:

- Benutzeranlage, Credential-Login, Passkey, TOTP, Session, Sperrung und Logout;
- native Windows-Hello-/Passkey-Aufrufe und DPAPI-Schlüsselbindung, soweit die Hardware verfügbar ist;
- Geräte-Erstkopplung, Entkopplung, Wiederkopplung, Widerruf und Reset;
- lokale Nostr/Marmot-Brücke, Outbox, Offline-Warteschlange, Replay und Konflikte;
- SQLCipher-Verschlüsselung, synthetische Datensätze, Neustart, Backup und Recovery;
- Diagnoseansicht mit falschem Schlüssel, Manipulationsprüfung und sichtbaren Statusklassen.

Der Installer bleibt `M2 unvollständig / nicht abgenommen`, bis die manuellen
Windows-Hardware-, echten Relay-/Zwei-Client- und Maintainer-Prüfungen
bestanden sind. Ein CI-Artefakt ist ausdrücklich
`Development/Test – Not for Production Use`.

## Sicherheitsgrenzen

Die Weboberfläche hat keinen direkten Storage- oder Transportzugriff. Sie ruft
ausschließlich die lokal begrenzte Tauri-Brücke auf. Rust startet genau einen
loopbackgebundenen Python-Sidecar, übergibt einen pro Lauf zufälligen IPC-Schlüssel
per `stdin`, pinnt sein ephemeres TLS-Zertifikat und beendet ihn beim Verlassen
der Anwendung.

```mermaid
flowchart LR
  subgraph Client["Implementierter Windows-M2-Client"]
    UI["Deutsche React/Tauri-Oberfläche"]
    Bridge["Rust-Brücke<br/>Pfad-Allowlist"]
    Hello["Windows Hello / Passkey"]
    Sidecar["Lokaler TLS-Sidecar<br/>Identity, SQLCipher, Sync"]
    UI --> Bridge
    UI --> Hello
    Bridge --> Sidecar
  end
  DPAPI["Windows-DPAPI"]
  DB["%LOCALAPPDATA%\\SecureLifeLedger"]
  Marmot["Gepinnter Marmot-Host"]
  Relay["Externes Relay<br/>untrusted"]
  Sidecar --> DPAPI
  Sidecar --> DB
  Sidecar --> Marmot
  Marmot --> Relay
  UI -. "kein direkter Zugriff" .-> DB
  UI -. "kein direkter Zugriff" .-> Relay
```

Das Diagramm beschreibt den implementierten internen Testpfad, keine
Sicherheitsfreigabe. Benutzeridentität, Geräteidentität, authentifizierte
Session und Transportsignatur bleiben getrennt. Unbekannte oder inkompatible
Sync-Events werden als `rejected` erfasst. Eine Nostr-Signatur allein autorisiert
keine geschützte Operation.

## Zwei Testclient-Profile

Zwei installierte Clientinstanzen erhalten getrennte lokale Datenbestände, indem
`SLL_PROFILE` vor dem Start gesetzt wird:

```powershell
$env:SLL_PROFILE = "client-a"
& "$env:LOCALAPPDATA\Programs\SecureLifeLedger M2 Development Test\securelifeledger-test-host.exe"

$env:SLL_PROFILE = "client-b"
& "$env:LOCALAPPDATA\Programs\SecureLifeLedger M2 Development Test\securelifeledger-test-host.exe"
```

Der Profilname darf nur 1–32 alphanumerische Zeichen, `-` oder `_` enthalten.
Danach erfolgt die Kopplung über die sichtbaren Pairing-/Gerätefunktionen. Nur
synthetische Datensätze und kontrollierte Relays verwenden. Offline-/Online-,
Widerruf- und Wiederkopplungsfälle sind über die Geräte- und Sync-Ansichten
wahrnehmbar und werden in der lokalen Diagnose protokolliert, ohne Schlüssel
oder Payloads auszugeben.

## M2-Funktions-Gate und CI

Der Workflow
[`.github/workflows/windows-test-host.yml`](../../.github/workflows/windows-test-host.yml)
führt vor dem Installer folgende Gates aus:

1. gepinnte SQLCipher-/OpenSSL- und Backend-Abhängigkeitsprüfung;
2. vollständige Backendtests für Identity, Passkey/TOTP, Recovery, Storage,
   Sync, Geräte, Negativautorisierung und fail-closed Eventbehandlung;
3. gepinntes Marmot-Zwei-Geräte-Gate;
4. Sidecar-TLS- und Prozessidentitätsprüfung;
5. Frontend- und Tauri-Tests;
6. erst danach NSIS-Build sowie Installation, Start, Beendigung und Deinstallation.

Das Artefakt enthält den Installer, JUnit/XML-Nachweise,
SQLCipher-Diagnose und ein JSON-Manifest mit Commit, Version, Architektur,
SHA-256 und CI-URL. Das Manifest setzt `m2_accepted=false` und kennzeichnet
Hardware-, externes Relay- und Maintainer-Gates als `NOT_RUN`.

## Windows-Manuelltest für Daniel

| Fall | Erwartung |
| --- | --- |
| Einrichtung und Passwort/TOTP | Benutzer wird angelegt, reale Anmeldung und Sperrung funktionieren |
| Passkey | Registrierung, Anmeldung, Abbruch und Wiederholung werden korrekt behandelt |
| Windows Hello | Registrierung, Abbruch und fehlende Hardware zeigen konkrete Fehlercodes |
| DPAPI | Neustart erhält Daten; ein zweiter Windows-Nutzer erhält keinen Zugriff |
| Zwei Profile | Kopplung, synthetischer Datenaustausch, Offline-Warteschlange und Wiederverbindung |
| Widerruf | Widerrufenes Profil erzeugt keine neuen autorisierten Änderungen |
| Unbekanntes Event | Wird als `rejected` und nicht als Erfolg angezeigt |
| SQLCipher | Diagnose bestätigt Verschlüsselung, Falschschlüssel- und Manipulationsablehnung |
| Recovery | Gesichertes synthetisches Backup lässt sich wiederherstellen; Fehler bleiben fail-closed |
| Installer | Aktueller Benutzer, Start, Beendigung und Deinstallation ohne Admin-Elevation |
| SmartScreen | Nicht signierter unbekannter Herausgeber wird transparent angezeigt |

Für jeden Fall Commit, Windows-Version, Gerät/TPM-Status, Profil, Ergebnis
`PASS`/`FAIL`/`SKIP`/`NOT_RUN`/`BLOCKED`, Grund und Nachweis protokollieren.
M2 ist erst nach dieser praktischen Abnahme durch Daniel abgeschlossen.
