# Lizenzierungsentscheidung (offen)

## Status

Die Projektlizenz ist **noch nicht entschieden**. Dieses Dokument ist ein
allgemeiner Vergleich und keine Rechtsberatung. Es ist keine LICENSE-Datei
vorhanden oder durch dieses Dokument gemeint. Bis zur dokumentierten
Entscheidung darf das Projekt weder eine der folgenden Lizenzen als seine
Lizenz ausgeben noch einen SPDX-Lizenzidentifikator als festgelegt eintragen.

Maintainer sollen vor einer Entscheidung tatsächliche Verwendungs- und
Verteilungsmodelle, Beiträge und vorhandene Rechte prüfen und bei Bedarf
qualifizierten Rechtsrat einholen. Lizenzwirkungen hängen vom konkreten
Programm, den Beziehungen zwischen Komponenten, der Art der Kombination und
der Verteilung ab; Dateinamen, Plugin-Schnittstellen oder Prozessgrenzen
entscheiden die Frage nicht allein.

Die versionierte Arbeitsgrundlage für G0-04 ist die
[Lizenz- und Verteilungsentscheidungsvorlage](../governance/g0-04-license-decision.md).
Sie übernimmt die vorläufige Produktmanager-Präferenz mit Status `PROPOSED`,
trennt Core, SDK, Plugins, Dokumentation und Drittbestandteile und hält
G0-04 sowie ungeklärte Legacy-Übernahmen auf `BLOCKED`. Sie ist keine
Angabe einer bereits gewählten Projektlizenz.

## Grober Vergleich

| Lizenz | Allgemeiner Ansatz | Für die Entscheidung zu untersuchen |
| --- | --- | --- |
| Apache License 2.0 | Permissive Lizenz mit Bedingungen, unter anderem zu Hinweisen und einer ausdrücklichen Patentlizenz mit festgelegten Beendigungsfolgen bei bestimmten Patentklagen. | Wie Lizenzhinweise, NOTICE-Inhalte und Patentbestimmungen für eigene Beiträge und eingebundene Komponenten erfüllt werden. |
| Mozilla Public License 2.0 | Schwache Copyleft-Lizenz, deren Quelloffenlegungspflichten insbesondere an Änderungen MPL-lizenzierter Dateien anknüpfen; Verteilung und Kombination bleiben im konkreten Fall zu prüfen. | Welche Dateien unter die Lizenz fallen, wie modifizierte Dateien verteilt werden und wie andere Teile eines größeren Werks behandelt werden. |
| GNU Affero General Public License 3.0 | Copyleft-Lizenz für das lizenzierte Werk; enthält unter bestimmten Voraussetzungen bei Interaktion mit einer modifizierten Version über ein Netzwerk Anforderungen, den entsprechenden Quellcode Nutzenden anzubieten. | Ob und wie ein Betrieb über ein Netzwerk stattfindet, was als modifizierte Version des lizenzierten Werks gilt, sowie Verteilung und Lizenzkompatibilität. Die konkrete Anwendbarkeit muss anhand der tatsächlichen Architektur bewertet werden. |

Diese Kurzbeschreibungen sind keine abschließende Auslegung und keine
Empfehlung für eine bestimmte Lizenz. Maßgeblich sind der vollständige
Lizenztext und die konkreten Umstände.

## Plugins und Legacy-Code

- **Plugins:** Eine Plugin-Schnittstelle macht ein Plugin oder Hostprogramm
  nicht automatisch zu einem unabhängigen Werk und legt auch nicht automatisch
  fest, dass beide ein kombiniertes Werk bilden. Relevant können unter anderem
  Codeübernahme, Kopplung, gemeinsame interne Strukturen, Austauschmechanismus,
  Verteilung und tatsächliche Nutzung sein. Keine pauschale Aussage über
  Lizenzpflichten allein aus dynamischem Laden, APIs, separaten Prozessen oder
  Plugin-Markierungen ableiten.
- **Legacy-Code:** Für vorhandenen oder später übernommenen Code müssen
  Herkunft, Rechteinhaber, anwendbare Lizenzversion und mitgelieferte
  Hinweise geprüft werden. Bestehende Lizenzbedingungen und Urheberhinweise
  nicht entfernen und nicht annehmen, dass ein Projektentscheid fremde
  Beiträge oder Altbestand rückwirkend umlizenziert. Für eine Änderung der
  Lizenz an fremden Beiträgen können zusätzliche Rechte oder Zustimmungen
  erforderlich sein.
- **Drittkomponenten:** Vor Verwendung sind Lizenztext, Versionsstand,
  Herkunft, Hinweise und Kompatibilität mit einer späteren Projektlizenz zu
  erfassen. Keine Komponente allein aufgrund einer ähnlichen Bezeichnung oder
  einer automatischen Scanner-Meldung als freigegeben ansehen.
- **Beiträge:** Bis zur Lizenzentscheidung dürfen Beiträge nicht mit einem
  noch unbestätigten SPDX-Identifier oder einer erfundenen Lizenzfreigabe
  versehen werden. Rechte an vorgeschlagenen Inhalten müssen nachvollziehbar
  sein; bei Unsicherheit vor dem Einreichen mit Maintainer abstimmen.

## Vorgehen zur Entscheidung

1. Geplante Nutzung, Hosting, Verteilung, Plugin-Modell und Legacy-Bestände
   erheben.
2. Abhängigkeiten und ihre Lizenzbedingungen dokumentieren.
3. Gewünschte Rechte, Pflichten, Patentbedingungen und Kompatibilität mit
   Beiträgen und Kombinationen anhand der vollständigen Lizenztexte vergleichen.
4. Die Entscheidung samt Begründung, Umfang und etwaigen Ausnahmen in einem
   nachvollziehbaren Maintainer-Beschluss dokumentieren.
5. Erst danach erforderliche Lizenztexte und Hinweise ergänzen und den
   passenden SPDX-Identifier für die tatsächlich gewählte Lizenz verwenden.

Die Roadmap und der Backlog setzen keine dieser Alternativen voraus. Eine
endgültige Auswahl sollte bei erheblichen Rechtsfragen qualifiziert geprüft
werden. Die Entscheidung über Art und Umfang einer solchen Prüfung bleibt
beim menschlichen Maintainer und ist in der G0-04-Vorlage als eigener
offener Entscheidungspunkt dokumentiert.
