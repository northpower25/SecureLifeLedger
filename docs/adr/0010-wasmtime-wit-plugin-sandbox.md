# ADR 0010: Wasmtime und WIT-Plugin-Sandbox

- Status: Proposed
- Datum: 2026-12-29
- Umfang: Erweiterungsmodell

## Vorschlag

Plugins sollen in einer WebAssembly-Laufzeit mit WIT-Schnittstellen getestet werden. Wasmtime gilt als eine zu evaluierende Laufzeit. Extensions erhalten deklarative Capabilities und dürfen nicht direkt auf lokalen Speicher oder Transport zugreifen.

### Diagramm: Vorgeschlagener Plugin-Lifecycle

Die Laufzeit und jeder Zustandsübergang sind **Proposed**. Eine Installation
führt nicht ohne Prüfung zu Daten- oder Netzwerkzugriff.

```mermaid
flowchart LR
  Paket["Plugin-Paket"] --> Prüfung["Manifest, Herkunft und Version prüfen"]
  Prüfung -->|gültig| Installiert["Installiert, inaktiv"]
  Prüfung -->|ungültig| Blockiert["Abgelehnt / Quarantäne"]
  Installiert --> Berechtigung["Capabilities und Quotas prüfen"]
  Berechtigung -->|bestätigt| Aktiv["Aktiv in Sandbox"]
  Berechtigung -->|verweigert| Installiert
  Aktiv --> Update["Version oder Rechte geändert"]
  Update --> Berechtigung
  Aktiv --> Widerruf["Capability widerrufen / Fehler"]
  Widerruf --> Inaktiv["Inaktiv"]
  Inaktiv --> Entfernt["Entfernt"]
```

Paketfreigabe, Signaturmodell, Wasmtime-Version und WIT-Oberfläche bleiben
offen. Persistierung eines Plugin-Ergebnisses erfolgt nur nach Core-Prüfung.

## Kontext

Plugins erhöhen Funktionalität, erzeugen aber die größte externe Vertrauensfrage. Die Sandbox muss Prozess-, Speicher-, I/O- und Netzwerkgrenzen erzwingen.

## Bewerte Optionen

- Wasmtime/WIT-Sandbox.
- Native Plugins mit separatem Prozess.
- Script-/Interpreter-Plugins.
- Keine Plugin-Laufzeit; Erweiterungen nur als Kernmodule.

## Bedrohungen

- Capability-Escalation.
- Exfiltration sensibler Daten.
- Host-Schnittstellenfehler.
- Ressourcenerschöpfung.
- Manipulierte oder abgelaufene Plugin-Signatur.

## Vorgeschlagene Mitigations

- Keine Standardzugriffe auf Daten oder Netzwerk.
- Quotas für Speicher, Zeit und Dateien.
- Explicit capability grant pro Operation.
- Ergebnisse vor Persistenz validieren.
- Signatur-/Versionierung und updatefähige Pluginsperre evaluieren.
- Kein kryptografischer Schutz wird hier angenommen.

## Konsequenzen bei Annahme

- Eine stabile WIT-Oberfläche wird Teil der Produktversionierung.
- Plugins benötigen eigene Verpackungs- und Freigabeprozesse.
- Core muss Capability-Prüfung und Auditing implementieren.

## Offen

- Wird Wasmtime oder eine andere Laufzeit gewählt?
- Welche WIT-Welt wird zuerst unterstützt?
- Wie werden Signaturen und Pluginquellen verwaltet?
- Welche Ressourcenquoten gelten pro Betriebssystem?
