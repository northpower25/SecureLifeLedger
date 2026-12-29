# Initiales Bedrohungsmodell

## Zweck

Dieses Dokument beschreibt bekannte Bedrohungsgruppen, Angriffsziele und erste Gegenmaßnahmen für die Entwurfsphase. Es ist kein Penetrationstest und kein kryptografischer Prüfbericht.

## Schutzwerte

| Asset | Schutzbedarf | Primäre Bedrohung |
|---|---|---|
| Lebensdaten und Anhänge | Vertraulichkeit, Integrität, Verfügbarkeit | Unbefugtes Lesen oder Änderung |
| Kontakte und Beziehungen | Vertraulichkeit, minimale Offenlegung | Profiling und Netzwerkanalyse |
| Identitätsbezug | Echtheit, Missbrauchsverhinderung | Identitätsübernahme oder Verwechslung |
| Freigaben und Widerrufe | Autorisierung, Nachvollziehbarkeit | Wiederverwendung, zu breite Rechte |
| Lokale Backups | Vertraulichkeit, Integrität | Diebstahl, Ersatz, Korruption |
| Plugin-Code und Datenzugriffe | Isolation, Integrität | Datenexfiltration, Hostmissbrauch |
| Software-Updates | Echtheit, Konsistenz | Bösartige Ersatzpakete |
| Sync-Metadaten | Datenminimierung, Verfügbarkeit | Relay-Tracking und Zustellung zu falschen Geräten |

### Diagramm: Angriffswege und Schutzgrenzen

Das Diagramm ist ein **Bedrohungsmodell-Entwurf**, kein Penetrationstest. Die
markierten Gegenmaßnahmen sind zu entwerfen, zu implementieren und getrennt zu
prüfen.

```mermaid
flowchart LR
  LocalAttacker["Lokaler Angreifer"] --> Host["Host, UI oder Backup"]
  RelayAttacker["Netzwerk-/Relay-Angreifer"] --> Relay["Paket und Metadaten"]
  PluginAttacker["Bösartiges Plugin"] --> Capability["Capability-Fehler"]
  SupplyAttacker["Lieferketten-Angreifer"] --> Build["Build oder Update"]
  Recipient["Böswilliger Empfänger"] --> Copies["Empfangene lokale Kopie"]

  Host -->|"geplante Mitigation: Core-Policy, Datenbegrenzung"| Core["Schutzwerte"]
  Relay -->|"geplante Mitigation: Prüfung, Minimierung, mehrere Relays"| Core
  Capability -->|"geplante Mitigation: Sandbox, Quotas, Validierung"| Core
  Build -->|"geplante Mitigation: Signatur und Inventar"| Core
  Copies -->|"Grenze: kein globaler Widerruf möglich"| Core
```

Ein erfolgreicher Fluss zum Schutzwert ist ein Analysefall, kein Nachweis, dass
der Angriff im aktuellen Repository ausführbar oder die Gegenmaßnahme
implementiert ist.

## Angreiferklassen

### Lokaler Angreifer

Hat Zugriff auf Gerät, Benutzerprofil oder Backup. Kann Dateien, Prozesse und Netzwerk beobachten.

**Bedrohungen:** Datenextraktion, UI-Spoofing, manipulierte Wiederherstellung, lokal gebundene Schlüsselmissbrauch.

**Mitigations:** minimale lokale Rechte, lokale Schutzmaßnahmen, Backup-Trennung, Signaturprüfung und klare Statusmeldungen.

### Netzwerk-/Relay-Angreifer

Kann Verbindungen beobachten oder Relaydienste betreiben.

**Bedrohungen:** Metadatenanalyse, Paketblockade, Modifikation, Verzögerung, Wiederholung und Datenspeicherung über Löschwünsche hinaus.

**Mitigations:** paketweise Integritätsprüfung, Minimierung der Metadaten, mehrere Relays, Empfänger-/Geräteprüfung, Offline-Funktionen und transparente Relay-Grenzen.

### Böswillige Empfänger

Erhalten bewusst oder versehentlich Daten.

**Bedrohungen:** Weitergabe, Screenshot, lokale Exfiltration, Missbrauch von Widerrufen oder Kopien.

**Mitigations:** klare Freigabebereiche, zeitliche und rollenbezogene Rechte, minimierte Pakete, Widerrufsstatus und verständliche Hinweise.

### Lieferketten-/Update-Angreifer

Greift Abhängigkeiten, Build oder Paketierung an.

**Bedrohungen:** manipulierte Binärdateien, Datenzugriff in Updates oder Backdoors.

**Mitigations:** reproduzierbare Builds wo machbar, überprüfbare Paket-Signaturen, Abhängigkeitsinventar und begrenzte Berechtigungen.

### Bösartige oder fehlerhafte Plugins

Nutzen Erweiterungsrechte oder Fehlkonfigurationen.

**Bedrohungen:** Exfiltration, Ressourcenerschöpfung, manipulierte Ergebnisse.

**Mitigations:** Wasmtime/WIT-Sandbox als vorgeschlagene Grenze, deklarative Capabilities, Quotas und Validierung aller Ergebnisse.

## STRIDE-Orientierte Bedrohungsübersicht

| Kategorie | Konkrete Bedrohung | Erste Mitigation |
|---|---|---|
| Spoofing | Falsche Identität oder gefälschtes Gerät | Identitäts- und Gerätebindungsentscheidung in separater ADR |
| Tampering | Manipulation lokaler oder empfangener Daten | Integritätsprüfung und Konfliktquarantäne |
| Repudiation | Nutzerbestätigung oder Freigabe wird bestritten | Nachweisbare lokale Ereignisse, keine stillen Aktionen |
| Information Disclosure | Lokale Daten, Metadaten oder Backup-Export offen | Datensparsamkeit, lokale Schutzmaßnahmen und Verschlüsselungsentwurf |
| Denial of Service | Große oder korrupte Pakete, Relayausfall | Größenbegrenzung, Quotas, lokale Fallback-Daten |
| Elevation of Privilege | Plugin oder UI erhält Kernrechte | Core-Policy, Sandbox und Capability-Prüfung |

## Konkrete Angriffssequenzen

### 1. Relay speichert gelöschte Nachricht

**Vorbedingung:** Daten wurden über ein Relay synchronisiert.  
**Angriff:** Nutzer löscht lokal, Relay ignoriert oder verzögert die Löschung.  
**Auswirkung:** Datenbleiben auf Drittservern erhalten.  
**Mitigation:** Löschstatus anzeigen, Relay-Löschgrenzen dokumentieren, kein garantiertes Recht auf weltweite Löschung behaupten.

### 2. Plugin exfiltriert Dokumente

**Vorbedingung:** Plugin besitzt zu breite Datenrechte.  
**Angriff:** Plugin liest persönliche Felder oder Anhänge und sendet sie.  
**Auswirkung:** Vertraulichkeitsbruch.  
**Mitigation:** keine Datenzugriffsrechte ohne konkrete Capability, Netzwerkstandard sperren, Ressourcenbegrenzung.

### 3. Angreifer ersetzt lokales Backup

**Vorbedingung:** Backup-Pfad ist nutzerzugänglich.  
**Angriff:** Korrupte oder fremde Datei wird zur Wiederherstellung gewählt.  
**Auswirkung:** Datenverlust oder Schadobjekte.  
**Mitigation:** Backup-Verifikation, Quarantäne, Vorschau, unabhängige Integritätsprüfung.

### 4. UI täuscht Löschung vor

**Vorbedingung:** UI zeigt Status ohne Backendbezug.  
**Angriff:** Lokaler Zustand wird als globaler Löschstatus dargestellt.  
**Auswirkung:** falsche Nutzerannahme.  
**Mitigation:** getrennte Status: lokal, Backup, Geräte, Relay; keine globalen Löschbehauptungen.

### 5. Empfangsgerät wird kompromittiert

**Vorbedingung:** Daten wurden erfolgreich geteilt.  
**Angriff:** Fremder Prozess oder Nutzer liest Daten auf dem Zielgerät.  
**Auswirkung:** Verlust der Vertraulichkeit außerhalb der lokalen Kontrolle.  
**Mitigation:** minimale Freigabe, Widerruf, Zielstatus und klare Empfängerbestätigung.

## Offenlegung und Nichtimplementierung

Bis Entscheidungen und Implementierungen bestehen:

- keine kryptografischen Schutzgarantien,
- keine nachprüfbaren Geräte- oder Relay-Identitäten,
- keine Plugin-Signatur- oder Marketplace-Garantie,
- keine forensisch sichere Löschung,
- keine verlässliche PQ-Schutzbehauptung,
- keine vollautomatische Backup-Wiederherstellung,
- kein abgeschlossenes Secure-Update-System.

Diese Punkte sind nicht als erfüllt zu kennzeichnen.
