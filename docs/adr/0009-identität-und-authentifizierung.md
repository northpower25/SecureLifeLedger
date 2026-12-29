# ADR 0009: Identität und Authentifizierung

- Status: Proposed
- Datum: 2026-12-29
- Umfang: Identitäts-, Geräte- und Sitzungsmodell

## Vorschlag

Eine Produktidentität soll von einer Geräteidentität getrennt werden. Jede Gerätebindung, Freigabe und Wiederherstellung benötigt sichtbare Zustands- und Widerrufsinformation. Die konkrete Schlüssel- und Authentisierungsform bleibt offen.

### Diagramm: Vorgeschlagener Geräte-Lifecycle

Das Zustandsmodell ist **Proposed** und dient der Spezifikation offener
Übergänge. Es ist keine Behauptung über eine vorhandene Pairing- oder
Revocation-Implementierung in diesem Repository.

```mermaid
stateDiagram-v2
  [*] --> Unbekannt
  Unbekannt --> PairingAusstehend: Kopplung angefordert
  PairingAusstehend --> Aktiv: lokale und Gerätebestätigung
  PairingAusstehend --> Abgewiesen: Bestätigung fehlt
  Aktiv --> Widerrufen: Verlust, Entzug oder Policy
  Aktiv --> Entkoppelt: bestätigte Entkopplung
  Widerrufen --> RePairingAusstehend: neue explizite Prüfung
  RePairingAusstehend --> Aktiv: erneute Bindung bestätigt
  RePairingAusstehend --> Abgewiesen: Prüfung gescheitert
  Aktiv --> RecoveryAusstehend: Gerät oder Schlüssel verloren
  RecoveryAusstehend --> Aktiv: Recovery verifiziert
  RecoveryAusstehend --> Widerrufen: Recovery gescheitert oder Nutzerentscheid
  Entkoppelt --> [*]: lokale Registrierungsdaten entfernt
```

Löschung der lokalen Registrierung ist vom Widerruf alter Freigaben zu trennen.
Passkey, Windows Hello, TOTP, Benutzername und Recovery sind mögliche
Authentisierungsfaktoren aus dem priorisierten Legacy-Inventar; Kombination,
Hardwareprüfung und Autorisierungsvertrag sind noch offen.

## Kontext

Ein Benutzerkonto ist nicht erforderlich. Trotzdem benötigen Geräte und Empfänger nachvollziehbare Identitätsbeziehungen. Die Identität darf nicht still aus einem Nostr-Ansatz oder Betriebssystemkonto abgeleitet werden.

## Bewerte Optionen

- Lokale Benutzeridentität plus getrennte Geräteidentitäten.
- Ein selbstverwalteter Nostr-Identitätsbezug.
- Lokale Identität ohne Fernsync.
- Externe Identitätsdienste als optionales Bindungssystem.

## Bedrohungen

- Identitätsübernahme oder Verwechslung.
- Geräteverlust und unbefugter Zugriff.
- Wiederherstellung durch Fremde.
- Dauerhafte Gültigkeit kompromittierter Geräte.
- Mangelhafte Trennung von Identitäts-, Geräte- und Freigabestatus.

## Vorgeschlagene Mitigations

- Human-readable Geräte- und Empfängeranzeigen.
- Explizite Gerätebindung, Bestätigung und Widerruf.
- Sicherheitsentscheidungen an einem Core statt in der UI.
- Wiederherstellungszweck und Ablauf klar anzeigen.
- Keine externe Identität als Pflichtkonto.

## Konsequenzen bei Annahme

- Ein Identitätsobjektmodell wird Teil des Datenexports.
- Widerruf und Backup benötigen kompatible Zustandslogik.
- Transportmodule erhalten Identitätsstatus vom Core.

## Offen

- Welche lokale und Fernauthentisierung ist erforderlich?
- Wie erfolgt Geräteerstanbindung?
- Wie werden Verlust, Wiederherstellung und Entzug geprüft?
- Welche Identitätsdaten müssen in Export und Backup enthalten sein?
