# Lizenzierungsstand

## Status

Mit `G0-04-LIC-001-v1` ist die Produktstrategie für den eigenen
SecureLifeLedger-Core bedingt auf `AGPL-3.0-only` festgelegt. ADR 0013 trennt
heute die R0-Entwicklungs- und R1-Testfreigabe von späterer Legacy-, Migrations-
und Distributionfreigabe. Die Root-`LICENSE` und Paket-/Workspace-SPDX gelten
für eigenentwickelten Software-, Konfigurations- und Automationsinhalt, nicht
für fremden oder Legacy-Code und nicht als vorweggenommene Dokumentlizenz.
Die Dokumentationslizenz, die endgültige SDK-Lizenz und die öffentliche
Lizenz-/Artefaktfreigabe sind weiter nicht genehmigt.

Dieses Dokument ist keine Rechtsberatung. Eine qualifizierte Prüfung bleibt
vor relevanter produktiver Legacy-Übernahme oder öffentlicher Distribution
`REQUIRED – PENDING`.

Maintainer sollen vor einer Entscheidung tatsächliche Verwendungs- und
Verteilungsmodelle, Beiträge und vorhandene Rechte prüfen und bei Bedarf
qualifizierten Rechtsrat einholen. Lizenzwirkungen hängen vom konkreten
Programm, den Beziehungen zwischen Komponenten, der Art der Kombination und
der Verteilung ab; Dateinamen, Plugin-Schnittstellen oder Prozessgrenzen
entscheiden die Frage nicht allein.

Der versionierte Nachweis ist die
[Lizenz- und Verteilungsentscheidung](../governance/g0-04-license-decision.md).
Sie legt `AGPL-3.0-only` für den eigenen Core mit Status `CONDITIONAL` fest,
führt `Apache-2.0` für ein unabhängig entwickeltes SDK als bevorzugte Strategie
und hält die qualifizierte Rechtsprüfung für Übernahme und Distribution auf
`REQUIRED – PENDING`. Der abgegrenzte R0-Lizenzteil ist nach ADR 0013
technisch erfüllt; das aggregierte G0-04 bleibt `PARTIAL`, weil ungeklärte
Legacy-Übernahmen und Verteilungen `BLOCKED` sind.

Die komponentenbezogenen Rechteketten, Verteilungsfragen, Prüferartefakte und
die fail-closed-Freigabematrix sind im
[Rechtsprüfungsdossier](../migration/legal-review-dossier.md) zusammengeführt.
Es verändert den bedingten Beschluss nicht und ist keine Rechtsprüfung.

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
- **Beiträge:** Beiträge zum eigenentwickelten Repository-Inhalt verwenden
  `AGPL-3.0-only`. Rechte an vorgeschlagenen Inhalten müssen nachvollziehbar
  sein; fremder oder Legacy-Code darf nicht als eigenentwickelter Code markiert
  werden. Bei Unsicherheit ist vor dem Einreichen der Maintainer einzubeziehen.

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

Die Roadmap und der Backlog setzen keine endgültige Lizenzimplementierung
voraus. Die qualifizierte Prüfung vor relevanter Legacy-Übernahme oder
öffentlicher Verteilung ist beschlossen, aber noch nicht durchgeführt. Ihr
Ergebnis und alle weiteren Freigabebedingungen bleiben im G0-04-Beschluss
nachvollziehbar.
