# Produktvision

## Zweck

SecureLifeLedger ist ein privater, lokaler Lebensdaten-Manager für sensible Dokumente, Termine, Notizen und Beziehungen. Das Produkt soll Menschen helfen, wichtige Informationen langfristig zu besitzen, zu schützen und kontrolliert auszutauschen, ohne von einem Anbieter, Konto oder Cloud-Dienst abhängig zu sein.

Die erste Priorität ist eine verlässliche Windows-Anwendung. Architektur und Datenformate werden von Beginn an so gestaltet, dass weitere Desktop- und Client-Plattformen möglich bleiben.

Spätere Plattformen können macOS, Linux, iOS und Android umfassen. Diese
Plattformen sind Teil der langfristigen Vision, nicht Teil einer bereits
zugesicherten oder implementierten R0-Unterstützung.

## Zielnutzerinnen und Zielnutzer

- Personen, die vertrauliche Lebensdaten sicher zusammenführen wollen.
- Familien, Betreuerinnen und Betroffene mit unterschiedlichen Informations- und Berechtigungsbedürfnissen.
- Menschen in unzuverlässigen Netzumgebungen oder mit besonderen Datenschutzanforderungen.
- Nutzerinnen und Nutzer, die lokale Kontrolle und späteren Datenexport wünschen.
- Selbsthosterinnen und Selbsthoster, die NAS-, Heimserver- oder eigene
  Speicherinfrastruktur bevorzugen.
- Personen, die ein einfaches Standardmodell wünschen, sowie fortgeschrittene
  Nutzerinnen und Nutzer, die Verbindungen, Schlüsselpflege und Erweiterungen
  im optionalen Expertenmodell steuern.

Das Standardmodell soll sichere, verständliche Voreinstellungen, lokale Nutzung
und minimale Entscheidungen bieten. Das Expertenmodell bleibt optional und
macht technische Details wie Speicherorte, Relays, Schlüsselverwaltung,
Backupquellen und Erweiterungsrechte explizit.

## Optionale externe Anbindung

Lokale Geräte können durch optionale, verschlüsselte NAS-, Selfhosting- oder
Cloud-Anbindungen ergänzt werden. Solche Anbindungen ersetzen die lokale
Datenhoheit nicht und dürfen keine Pflichtabhängigkeit für Kernfunktionen
erzeugen. Sie sollen nur mit expliziter Konfiguration aktiviert werden.
Geplante Datentransfers zu diesen externen Speicherorten sollen Ende-zu-Ende
verschlüsselt erfolgen; das technische Verfahren bleibt Proposed.

BYOK bedeutet **Bring Your Own Key**: Der Nutzer oder die Nutzerin behält die
Kontrolle über die verwendeten Schlüssel. Die konkrete Schlüsselverwaltung,
Verschlüsselung und Anbieteredition sind noch nicht festgelegt; externe
Speicher werden weder als vertrauenswürdig noch als für Metadaten oder Löschung
garantiert behandelt.

### Diagramm: Geplante Deployment-Modi

Alle externen Modi sind **geplant** und benötigen explizite Konfiguration. Der
lokale Modus bleibt für Kernfunktionen führend; kein externer Speicher wird zur
Pflichtvoraussetzung.

```mermaid
flowchart LR
  Local["Local Only<br/>führender Kernbetrieb"]
  Relay["Nostr Relay<br/>optionaler Austausch"]
  NAS["NAS / Selfhosting<br/>optionaler externer Speicher"]
  Cloud["BYOK Cloud<br/>optionaler externer Speicher"]
  Local -->|"explizit + geplantes verschlüsseltes Paket"| Relay
  Local -->|"explizit + Datenumfang sichtbar"| NAS
  Local -->|"explizit + BYOK-Schutz offen"| Cloud
  Relay -. "keine lokale Datenhaltung" .-> Local
  NAS -. "keine Pflichtabhängigkeit" .-> Local
  Cloud -. "keine Metadaten- oder Löschgarantie" .-> Local
```

Die Modi unterscheiden Anbindung, nicht die Autorität über lokale Daten.
Konkrete Schlüssel, Anbieterfunktionen und Restores müssen vor Nutzung
eigenständig spezifiziert und geprüft werden.

## Nutzen

1. **Eigentum:** Daten gehören der Nutzerin oder dem Nutzer und bleiben primär auf deren Geräten.
2. **Verfügbarkeit:** Kernfunktionen funktionieren ohne Internet.
3. **Kontrolle:** Teilen, Wiederruf und Löschung werden sichtbar und bewusst gesteuert.
4. **Ausdauer:** Daten können gesichert, migriert und unabhängig vom Originalhersteller weiter genutzt werden.
5. **Wachstum:** Erweiterungen werden als isolierte, nachprüfbare Module angeboten.

## Leitbild

> Vertraulichkeit durch lokal statt zentral, Kontrolle statt Abhängigkeit und offene Nachvollziehbarkeit statt undurchsichtiger Magie.

## Abgrenzung

SecureLifeLedger ist kein staatliches Register, kein Ersatz für Rechtsberatung, kein professionelles Aktenmanagement-System und kein Garant für die Rechtssicherheit einer Löschung. Es ist auch kein Kryptosystem: Die Dokumentation benennt bisher weder konkrete kryptografische Primitive noch beweist eine kryptografische Eignung.

## Nichtziele

- Kein Pflichtkonto und keine Pflicht-Cloud.
- Kein zentraler Betreiber für Kerndaten.
- Keine stillschweigende Weitergabe.
- Keine Behauptung, dass Relay-, Geräte- oder Backup-Löschung dauerhaft oder global verlässlich sei.
- Keine Implementierung oder Behauptung quantenresistenter Kryptografie vor einem beschlossenen, prüfbaren Entwurf.
- Keine universelle, automatisierte rechtliche oder organisatorische Löschgarantie.
