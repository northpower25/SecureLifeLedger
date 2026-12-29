# Mermaid-Diagramme in der Dokumentation

Mermaid ist die verbindliche, direkt in Markdown gespeicherte Darstellung für
technische Architektur- und Ablaufdiagramme, bei denen eine Grafik den Text
verständlich ergänzt. Diagramme ersetzen die textliche Erklärung nicht.

## Wann ein Diagramm erforderlich ist

System- und Komponentenarchitekturen, Daten- und Eventflüsse, Security- und
Threat-Model-Dokumente, Nostr/Marmot-Synchronisation, Geräte-Lifecycle,
Authentifizierung, Kryptografie und Key Management, Plugin-Isolation und
Capabilities, Storage, Backup/Restore, Deployment sowie komplexe Roadmaps
erhalten grundsätzlich ein passendes Diagramm. Ein kurzer ADR oder eine reine
Textentscheidung darf ohne Grafik bleiben, wenn keine zusätzliche Aussage
entsteht. Diese Ausnahme ist kein Anlass für ein inhaltsleeres Diagramm.

## Diagrammtyp wählen

| Zweck | Mermaid-Typ |
| --- | --- |
| Architektur, Komponenten, Abhängigkeiten und Vertrauensgrenzen | `flowchart` |
| Kommunikation, Reihenfolge und Fehlerantworten | `sequenceDiagram` |
| Geräte-, Authentifizierungs- oder Workflow-Zustände | `stateDiagram-v2` |
| Datenbeziehungen | `erDiagram` |
| Zeitlich begründete Meilensteine | `gantt` |

Komplexe Inhalte werden auf mehrere Diagramme mit jeweils einem fachlichen Zweck
aufgeteilt. Die Leserichtung und Kantenbezeichnungen müssen die Aussage ohne
Farbunterscheidung vermitteln.

## Namen und Vertrauensgrenzen

- Verwende kurze, stabile technische Namen und verständliche deutsche
  Beschriftungen.
- Zeige die bestehende oder geplante Verantwortung pro Komponente, nicht nur
  den Produktnamen.
- Stelle Host-, Geräte-, Core-, Plugin-, Relay- und Cloud-Grenzen als
  beschriftete Subgraphs dar, sofern sie für die Aussage relevant sind.
- Unterscheide lokale Verarbeitung von verschlüsselter Speicherung und
  Übertragung. Zeichne keinen „Klartext“-Transport als verschlüsselt.
- Trenne Geräteidentität, Benutzeridentität, Authentifizierung, Autorisierung
  und Consent als unterschiedliche Konzepte.

## Status korrekt kennzeichnen

Jedes Diagramm mit nicht vollständiger Implementierung muss sichtbar machen,
welcher Status gilt:

- **implementiert und durch Code nachgewiesen**
- **implementiert, aber noch nicht ausreichend getestet**
- **Architekturentwurf**
- **geplant**
- **noch offen**

Ein Proposed-ADR oder RFC-Draft wird durch eine Grafik nicht zur akzeptierten
oder implementierten Architektur. Legacy-Funktionen außerhalb dieses
Repositories sind als Migrationskandidaten zu markieren; eine Übernahme oder
Sicherheitsfreigabe muss getrennt belegt werden.

## Diagramme schreiben

Speichere Mermaid direkt als Markdown-Fence:

<!-- mermaid-example -->
```mermaid
flowchart LR
  Quelle --> Ziel
```

Das vorstehende Kommentar-Attribut kennzeichnet dieses gültige Lernbeispiel als
Markdown-/Mermaid-Beispiel, nicht als Architekturdiagramm des Projekts. In
regulären Architekturdiagrammen wird dieser Kommentar weggelassen. Alternativ
kann ein Beispiel in `markdown`, `text` oder `mermaid-example` formatiert werden.
Äußere, längere Markdown-Fences können vollständige Dokumentbeispiele aufnehmen,
ohne deren innere Mermaid-Syntax als echtes Diagramm zu validieren.

Verwende keine extern gehosteten Bilder als einzige Quelle und keine
ASCII-Architekturbäume als Ersatz. SVG oder PNG darf ergänzend exportiert
werden. Verwende in Beispielen niemals echte Secrets, private Schlüssel,
Gesundheitsdaten oder andere vertrauliche Werte.

## Lokal validieren

Die Abhängigkeiten sind in `package-lock.json` gepinnt. Für Node.js 22 LTS:

```bash
npm ci
npm run test:mermaid-validation
npm run validate:mermaid
```

Der Validator kann einzelne Dateien oder Verzeichnisse prüfen:

```bash
npm run validate:mermaid -- docs/architecture docs/adr
```

Er parst Markdown-Fences mit `markdown-it` und rendert jedes echte
`mermaid`-Diagramm mit `@mermaid-js/mermaid-cli` tatsächlich als SVG. Der
Fehlerbericht nennt Datei, Zeilennummer und Diagrammnummer. Explizit markierte
Beispiele werden vom Architektur-Renderlauf ausgeschlossen und nicht
stillschweigend als gültige Projektaussage interpretiert: Sie sind syntaktisch
von echten Diagrammen unterschieden.

## Prüfung in GitHub Actions

`.github/workflows/mermaid-validation.yml` läuft bei Pull Requests und Pushes
auf den Standardbranch, wenn Markdown, Validator, Abhängigkeiten oder der
Workflow selbst geändert wurden. Er ist zusätzlich manuell ausführbar, hat nur
Leserechte, führt keine vollständigen Anwendungsbuilds aus und bricht bei
Parser-, Syntax- oder Renderfehlern mit einem Non-Zero-Exit-Code ab.

## Änderungen und typische Fehler

Bei Änderungen an Architektur, Schnittstellen, Datenflüssen oder
Zustandsübergängen müssen betroffene Diagramme im selben Pull Request
aktualisiert werden. Veraltete Diagramme gelten als Dokumentationsfehler.

- **Falscher Fence:** Verwende `mermaid`, nicht `text` oder `md`, für echte
  Diagramme.
- **Unklare Grenze:** Setze relevante Vertrauensbereiche in beschriftete
  Subgraphs.
- **Nur farbcodierte Aussage:** Ergänze Status und Richtung als Text.
- **Zu große Grafik:** Teile nach fachlichem Zweck auf.
- **Fehlerhafte Verbindung:** Prüfe Knoten-IDs und geschlossene, zu Mermaid
  passende Syntax.
- **Fehlender Status:** Markiere Architekturentwurf oder offenen Plan explizit.
- **Beispiel wird validiert:** Markiere es als `mermaid-example`, füge bei einem
  `mermaid`-Fence unmittelbar davor `<!-- mermaid-example -->` ein oder lagere
  das gesamte Markdown-Beispiel in einen äußeren Fence.
