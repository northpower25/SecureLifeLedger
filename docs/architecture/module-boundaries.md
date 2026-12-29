# Modulgrenzen

## Grenzmodell

Jedes Modul besitzt einen klaren Zweck und darf Daten nur über definierte Schnittstellen weitergeben. Grenzüberschreitungen müssen erlaubt, begrenzt und protokollierbar sein.

## Modul: Benutzeroberfläche

**Verantwortung:** Eingabe, Darstellung, Benutzerfreigabe, Status und lokale Navigation.

**Darf:** Benutzeraktionen auslösen und lokale Eingaben übertragen.

**Darf nicht:** Geheimnisse eigenständig verwalten, Transportdienste direkt umgangen adressieren oder lokale Lösch- oder Berechtigungsstatus erfunden darstellen.

**Angriffsflächen:** Eingaben, beschädigte Darstellung, Download-/Dateiauswahl, Session-Hijacking und injizierte Inhalte.

## Modul: Rust Core

**Verantwortung:** Validierung, Geschäftsregeln, Berechtigungsprüfung, Schlüsselbezug über festgelegte Schnittstellen, Synchronisationskoordination und Plugin-Policy.

**Darf:** Alle legitimen lokalen Datenoperationen ausführen und Capabilities erteilen.

**Darf nicht:** Ein Plugin oder UI zum impliziten Vollzugriff auf alle Daten berechtigen.

**Angriffsflächen:** Unsichere Deserialisierung, fehlerhafte Berechtigungen, Speicherfehler und Abhängigkeitsrisiken.

## Modul: Lokale Ablage

**Verantwortung:** Persistenz von Datensätzen, Indizes und Blobs.

**Darf:** Nur über Core-Operationen Daten lesen oder schreiben.

**Darf nicht:** Einem Plugin oder Transportmodule direkten Schlüsselzugriff gewähren.

**Angriffsflächen:** lokaler Betriebssystemzugriff, Kopien, Backups, Datenbankabsturz, Metadatenexfiltration und Medienrestores.

## Modul: Transport

**Verantwortung:** Nostr-Protokolle, Relaiswahl, Paketversand und Empfang.

**Darf:** Austauschpakete erstellen und empfangene Pakete an den Core zur Prüfung übergeben.

**Darf nicht:** Rohdaten unbeobachtet an Dritte senden oder Eingangsübernahme ohne Core-Validierung.

**Angriffsflächen:** Relay-Masquerading, Metadatenlecks, Wiederholungsangriffe, Zustellungstrennung und Relay-Löschung.

## Modul: Plugin-Runtime

**Verantwortung:** Ausführung isolierter Erweiterungen mit deklarativen, vom Core geprüften Fähigkeiten.

**Darf:** Nur ausdrücklich erlaubte Dateien, Felder und Netzoperationen.

**Darf nicht:** Ungeprüften Speicherzugriff, Host-Prozesse oder versteckte Nebenkanäle verwenden.

**Angriffsflächen:** Capability-Fehler, Speicherfehler in Host-Integration, Supply-Chain-Komponente und Ressourcenerschöpfung.

## Schnittstellenregeln

- Keine Weitergabe von Geheimnissen in unspezifischen allgemeinen JSON-Schnittstellen.
- Einmalige, zeitlich begrenzte Capability statt dauerhafter Rechte.
- Daten werden vor Ablage oder Weitergabe gegen Schema und Grenzen geprüft.
- Rückgabewerte enthalten Status, Fehlerklasse und Betroffene, nicht unnötige Inhalte.
- Fehler dürfen keine lokalen oder Fernzugriffe offenlegen.
- Jede Moduleinbindung benötigt ADR und Bedrohungsanalyse.
