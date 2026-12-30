# Governance

## Geltungsbereich und Projektstand

SecureLifeLedger ist ein leeres R0-Fundament. Dieses Dokument ist die
verbindliche Prozessquelle für Verantwortung, Reviews, Entscheidungen,
Freigaben und deren Widerruf. Es beschreibt keine bereits eingerichteten
GitHub-Schutzregeln und stellt keine Sicherheitszertifizierung dar.

Die hier beschriebenen Regeln gelten für alle künftigen RFCs, ADRs,
Gate-Bewertungen, Entwicklungs- und Releasefreigaben. Technische Inhalte
bleiben in ihren jeweiligen Dokumenten nachvollziehbar; Rollen und Statusregeln
werden nicht an mehreren Stellen abweichend definiert.

## Aktuelles Rollenmodell

Für die aktuelle Entwicklungsphase arbeitet Daniel als einziger menschlicher
Produktmanager und Maintainer mit GitHub Copilot als KI-Entwicklungsagent.
Zusätzliche menschliche Reviewer sind ein Zielmodell, aber noch kein vorhandenes
Team.

### Menschlicher Produktmanager / Maintainer

Daniel ist der menschliche Produktmanager und Maintainer. Er ist verantwortlich
für Produktvision, Prioritäten, Umfang, finale Architektur- und
Produktentscheidungen sowie die ausdrückliche Annahme oder Ablehnung von RFCs,
ADRs, Pull Requests und Gates. Ihm obliegen außerdem die R0-/R1- und spätere
Releasefreigabe, die Risikoakzeptanz innerhalb des dokumentierten Umfangs, die
Repository-Administration soweit berechtigt sowie die Unterstützung bei
manuellen und gerätebezogenen Tests.

### GitHub Copilot Coding Agent

Copilot erstellt technische Analysen, Vorschläge, Implementierungen,
automatisierte Tests, Security-Analysen, Threat Models, Dokumentation, Mermaid-
Diagramme, PR-Zusammenfassungen und Nachweise. Er benennt offene Risiken und
Prüflücken.

Copilot ist kein unabhängiger menschlicher Reviewer und besitzt keine
Freigabeautorität. Copilot darf weder RFCs noch ADRs als `Accepted` markieren,
keine Gate-, Produktions- oder Sicherheitsfreigabe erteilen und keine Risiken
für den menschlichen Maintainer akzeptieren. Mehrere KI-Durchläufe gelten
niemals als unabhängige Prüfung.

## Governance-Stufen

### Stufe A: Aktuelle R&D-Phase

Ein einzelner menschlicher Maintainer kann Entwicklungsentscheidungen treffen
und normale Dokumentations- oder Entwicklungs-Pull-Requests nach erfolgreicher
relevanter CI durch den menschlichen Merge abschließen. Dafür ist kein
zusätzliches formales Sign-off-Dokument erforderlich.
Synthetische Testdaten und nicht produktive Versuche sind in diesem Rahmen
zulässig. Copilot bereitet Analyse und Nachweise vor, ist aber kein
unabhängiger Reviewer. Risiken, nicht geprüfte Sicherheitsannahmen und
fehlende unabhängige Prüfungen bleiben sichtbar.

Die Entwicklungsfreigabe erlaubt weder den Einsatz mit echten schützenswerten
Daten noch eine Aussage über Produktions- oder Sicherheitsreife.

Die phasenbezogenen Freigaben sind gemäß ADR 0013 getrennt: R0-Entwicklungs-,
R1-Test-, Legacy-Migrations- und Produktiv-/Distributionsfreigabe. Eine
einzelne Freigabe überträgt sich nicht auf die nächste Phase. Insbesondere
bleiben ungeklärte Legacy-Rechte, unabhängige Sicherheitsprüfungen und
Distribution bis zu ihren jeweils eigenen Gates blockiert.

### Stufe B: Spätere Community- und Produktivphase

Der Übergang in Stufe B erfolgt ausschließlich durch eine ausdrückliche
Maintainer-Entscheidung. Zusätzliche menschliche Maintainer und unabhängige
Reviewer werden dann erst benannt und sind kein vorausgesetztes heutiges Team.
Nur ein benannter Mensch kann eine unabhängige Prüfung erbringen.
Sicherheitskritische Releases benötigen den im jeweiligen Releaseumfang
festgelegten unabhängigen Review. Externe Security- sowie gegebenenfalls
Lizenz- oder Rechtsprüfungen sind vor dem tatsächlich einschlägigen Gate
verpflichtend.

Fehlende unabhängige Reviewer dürfen nicht durch Copilot oder weitere
KI-Agenten ersetzt werden. Fehlt eine erforderliche Prüfung, lautet der
Freigabestatus `BLOCKED` oder `PENDING INDEPENDENT REVIEW`, niemals `PASS`.

`BLOCKED` und `PENDING INDEPENDENT REVIEW` sind Freigabe- und Umsetzungsstatus,
nicht zusätzliche RFC-/ADR-Status. Sie werden zusätzlich zum unverändert
historischen Dokumentstatus geführt. Eine akzeptierte Entscheidung bleibt
damit `Accepted`, während ihre Umsetzung oder Freigabe wegen eines neuen
Befunds blockiert wird. Sobald eine neue akzeptierte Entscheidung vorliegt,
wird die ältere Entscheidung wie unten beschrieben `Superseded`.

## RFCs und ADRs

Ein RFC untersucht ein bereichsübergreifendes Problem, Alternativen und deren
Folgen. Eine ADR hält eine konkrete Architektur- oder Produktentscheidung fest.
Kleine Entscheidungen mit lokalem, vollständig nachvollziehbarem Umfang dürfen
direkt als ADR dokumentiert werden. Verbindliche Entscheidungen werden nicht
nur in Gesprächen oder flüchtigen PR-Kommentaren getroffen.

Neue RFCs und ADRs beginnen mit dem folgenden Statusmodell. Das ältere
Vokabular in bereits vorhandenen Dokumenten wird über
[`docs/adr/README.md`](docs/adr/README.md) in den Bestand überführt.

| Status | Bedeutung |
| --- | --- |
| `Draft` | In Bearbeitung; unvollständig und nicht verbindlich |
| `Proposed` | Vollständiger Vorschlag zur Prüfung |
| `In Review` | Technische und fachliche Prüfung läuft |
| `Accepted` | Vom menschlichen Maintainer ausdrücklich und nachweisbar angenommen |
| `Rejected` | Mit Begründung abgelehnt |
| `Superseded` | Durch eine später akzeptierte Entscheidung ersetzt |
| `Withdrawn` | Zurückgezogen, ohne eine Ersatzentscheidung zu behaupten |

### Statusübergänge

Die folgende Prozessgrafik ist die verbindliche Dokumentation der
Zustandsübergänge. Sie beschreibt den Governance-Prozess, nicht den Stand
eines einzelnen RFCs oder einer ADR.

```mermaid
stateDiagram-v2
  [*] --> Draft: Entwurf anlegen
  Draft --> Proposed: vollständig und prüfbar
  Draft --> Withdrawn: nicht weiterverfolgt
  Proposed --> Draft: Überarbeitung nötig
  Proposed --> InReview: Review angefordert
  Proposed --> Withdrawn: zurückgezogen
  InReview --> Draft: wesentliche Überarbeitung
  InReview --> Accepted: menschliche Maintainer-Entscheidung
  InReview --> Rejected: begründet abgelehnt
  InReview --> Withdrawn: zurückgezogen
  Accepted --> Superseded: Nachfolger akzeptiert
  Rejected --> [*]
  Withdrawn --> [*]
  Superseded --> [*]
```

Nur ein menschlicher Maintainer darf `Accepted`, `Rejected` oder
`Superseded` setzen. `Accepted` ersetzt weder eine benötigte unabhängige
Sicherheitsprüfung noch eine Releasefreigabe. Ein abgelehntes oder
zurückgezogenes Dokument wird nicht erneut geöffnet; ein neuer Vorschlag
bekommt eine neue Identität. Eine akzeptierte Entscheidung bleibt historisch
lesbar, auch nachdem sie abgelöst wurde.

Vorhandene ADRs mit dem Status `Accepted`, die vor diesem Prozess entstanden
sind, werden inhaltlich nicht rückwirkend umgeschrieben. Für eine neue
wesentliche Architekturentscheidung ist eine versionierte ADR mit
nachvollziehbarer menschlicher Entscheidung erforderlich. Ein dauerhafter,
standbezogener PR-Kommentar des Maintainers kann diesen Nachweis enthalten;
ein separates Sign-off-Dokument ist nicht zusätzlich erforderlich.

## Entscheidungen und Nachweise

Jede verbindliche Entscheidung verlinkt:

- das Problem, den Umfang und die Alternativen;
- technische Evidenz und ausgeführte Prüfungen;
- bekannte Risiken, offene Fragen und Abhängigkeiten;
- den erforderlichen Reviewumfang und, falls zutreffend, eine belastbare
  Bewertung der Unabhängigkeit;
- bei Annahme eine dauerhafte menschliche Entscheidung.

Die Vorlage für ADRs, Phasen- und Releaseentscheidungen steht in
[`docs/governance/decision-signoff-template.md`](docs/governance/decision-signoff-template.md).
Der Nachweis muss die GitHub-Kennung des menschlichen Maintainers, Datum und
geprüften Stand erkennen lassen. Für normale Entwicklungs-PRs genügt die
Merge-Entscheidung des Maintainers; nur wesentliche Architektur-, Phasen- und
Releaseentscheidungen benötigen einen darüber hinausgehenden dauerhaften
Entscheidungsnachweis. Bestandene CI allein ist keine solche Entscheidung.
R0-Gate-Entscheidungen verwenden zusätzlich die versionierte
[`R0-Maintainer-Sign-off-Vorlage`](docs/governance/r0-maintainer-signoff-template.md).
Der Sign-off muss Name oder GitHub-Kennung des menschlichen Maintainers, Datum,
Entscheidung, geprüften Stand und gegebenenfalls akzeptierte Restrisiken
enthalten. Ein Link ausschließlich auf erfolgreich bestandene CI ist kein
Sign-off. Bestehende Dateien werden nur durch einen Commit oder dokumentierten
Merge auf den konkreten Stand verbindlich gemacht.

`CONDITIONAL` ist ein möglicher menschlicher Entscheidungsstatus, jedoch keine
automatische Erfüllung eines Gates. Die Gate-Bewertung bleibt davon getrennt
und darf erst nach Erfüllung sämtlicher Anforderungen `PASS` lauten. Die
evidenzbasierte G0-03-Prüfung und das Konformitätsmodell stehen in
[`docs/governance/g0-03-verification.md`](docs/governance/g0-03-verification.md).

## Reviewumfang und Freigabearten

| Änderungsart | Mindestnachweis | Unabhängige Prüfung |
| --- | --- | --- |
| Normale Dokumentation oder lokale Entwicklungsarbeit ohne Sicherheits- oder Rechtefreigabe | Relevante erfolgreiche CI und menschlicher PR-Merge | Nein |
| Wesentliche Architekturentscheidung | Versionierte ADR, technische Evidenz und ausdrückliche menschliche Entscheidung, etwa in einem PR-Kommentar | Nur wenn ein konkretes Sicherheits- oder Release-Gate dies verlangt |
| Sicherheitskritische Implementierung oder Kandidat für reale Nutzung | Negativ-/Missbrauchstests, Bedrohungsanalyse und definierte Befundbehandlung | Vor dem einschlägigen Security-/Release-Gate; davor offen als `PENDING INDEPENDENT REVIEW` führen |
| Rechts-, Lizenz- oder Legacy-Rechteentscheidung | Versionierter Entscheidungsnachweis und qualifizierte Prüfung | Ja; die qualifizierte Rechtsprüfung aus [Issue #21](https://github.com/northpower25/SecureLifeLedger/issues/21) bleibt `REQUIRED – PENDING` |
| R0- oder R1-Phasenentscheidung | Erfüllte bzw. bewusst begrenzte Exit-Gates und eine einzige ausdrückliche Maintainer-Entscheidung je Phase | Nur für die im jeweiligen Gate tatsächlich geforderten Gegenstände |
| Öffentlicher Security- oder Produktivrelease | Releaseumfang, CI, behobene Blocker und dokumentierte Restrisiken | Im vordefinierten Release-Gate |

Nicht einschlägige Reviews werden nicht prophylaktisch als fehlend behandelt.
Wo eine unabhängige Prüfung tatsächlich erforderlich, aber noch nicht benannt
oder verfügbar ist, bleibt nur der betroffene Gate- oder Releaseumfang
`BLOCKED` bzw. `PENDING INDEPENDENT REVIEW`. Ihre Erbringung darf nicht durch
Copilot oder weitere KI-Durchläufe vorgetäuscht oder ersetzt werden.

## Widerspruch, Widerruf und Eskalation

1. **Widerspruch:** Ein Einwand wird im zugehörigen Issue, RFC, ADR oder PR
   mit Bezug auf Evidenz, Risiko und gewünschte Folge dokumentiert. Das
   Dokument bleibt in `In Review`, bis der menschliche Maintainer entschieden
   hat.
2. **Neue Erkenntnisse oder Regression:** Bei einem Befund wird der betroffene
   Freigabe- und Umsetzungsstatus auf `BLOCKED` gesetzt; die Entscheidung
   bleibt zusätzlich in ihrer bisherigen Historie dokumentiert. Eine neue
   Entscheidung bleibt offen. Tests werden gegen den konkreten Stand erneut
   ausgeführt und verlinkt.
3. **Widerruf:** Eine akzeptierte Entscheidung wird nicht gelöscht. Eine neue
   ADR oder ein neuer RFC benennt die abgelöste Identität, die neuen Gründe und
   Folgen. Nach der Annahme wird die alte Entscheidung `Superseded`.
4. **Interessen-/Unabhängigkeitskonflikt:** Betroffene Reviewer legen die
   Beziehung offen, ziehen sich zurück und benennen eine unabhängige Prüfung.
   Ist keine möglich, wird dies als Blocker dokumentiert; Copilot ersetzt den
   fehlenden Menschen nicht.
5. **Sicherheitsvorfall oder dringende Sperrmaßnahme:** Betroffene Arbeit,
   Freigabe oder Verteilung wird sofort gestoppt. Details bleiben gemäß
   [SECURITY.md](SECURITY.md) privat. Die Wiederaufnahme setzt eine
   dokumentierte Neubewertung und die im Matrixumfang erforderliche menschliche
   Entscheidung voraus.

Kritische Befunde blockieren Implementierung und Freigabe. Bereits
veröffentlichte Entscheidungen und Versionen bleiben historisch nachvollziehbar.

## Pull Requests und Entwicklungsfreigaben

Änderungen fließen über kleine, thematisch zusammenhängende Pull Requests ein.
Ein PR benennt Ziel, Risiken, Prüfungen, erforderlichen Entscheidungsstand und
offene Punkte. Der Maintainer verwendet
[`/.github/R0_PR_REVIEW_CHECKLIST.md`](.github/R0_PR_REVIEW_CHECKLIST.md),
soweit der Gegenstand R0 betrifft.

Für normale PRs genügt die bestandene relevante CI zusammen mit dem Merge durch
Daniel; dafür sind weder eine zweite Person noch ein Sign-off-Formular
erforderlich. Ein erfolgreicher PR, bestandene CI oder das Schließen eines
Issues ist keine Phasen- oder Releasefreigabe. G0-03 kann nach menschlichem
Review und Merge als erfüllt dokumentiert werden. R0 und R1 benötigen jeweils
eine einzige ausdrückliche Maintainer-Phasenentscheidung. Einzelne
Teilnachweise und PR-Merges sind keine wiederholten Einzelunterschriften. R0
bleibt bis zur Erfüllung aller Exit-Gates blockiert, und R1 beginnt nicht
automatisch.

## GitHub-Branch-Protection und Rulesets

Die GitHub-Branchauflistung meldete am 2026-12-30 für `main` den Wert
`protected: false`. Der lesende Workflow-Abruf bestätigte aktive Workflows für
Repository-Validierung, Secret-Scan und isolierte Legacy-Regression; das
belegt nicht, dass diese als Pflichtchecks in einem Ruleset oder einer
Branch-Protection-Regel konfiguriert sind. Die detaillierten Rulesets,
Pflichtprüfungen, Review-Anforderungen und Administratorausnahmen waren mit
den verfügbaren lesenden Rechten nicht nachprüfbar und bleiben `UNKNOWN`.

Vor einer Verschärfung prüft ein berechtigter Repository-Administrator manuell:

1. Settings → Rules → Rulesets für Regeln mit Ziel `main` und deren Priorität;
2. erforderliche Pull Requests, Reviews, Merge-Methoden und das Verwerfen
   veralteter Freigaben;
3. tatsächlich eingerichtete, eindeutig benannte Pflichtprüfungen;
4. Blockade bei fehlgeschlagenen Checks oder ungelösten Review-Unterhaltungen;
5. Schutz vor Force-Push und Löschung;
6. bewusst gesetzte Administratorausnahmen und ihre Dokumentation.

Das praktische Zielmodell für die Solo-Maintainer-Phase ist: Änderungen nach
Möglichkeit über Pull Requests, erfolgreiche für den Gegenstand relevante
Pflichtchecks und anschließend der menschliche Merge durch Daniel. Da Daniel
einziger menschlicher Maintainer ist, darf die Konfiguration nicht zusätzlich
eine fremde Approval-Instanz verlangen. Das fordert nicht, vorhandene Regeln
zu umgehen; bewusst unbekannte oder technisch nicht verifizierbare Regeln
bleiben sichtbar `UNKNOWN`, bis ein Berechtigter sie geprüft hat.

Bis zur manuellen Prüfung dürfen weder Branch-Protection noch Rulesets als
wirksam behauptet werden. Contributors umgehen keine vorhandenen Regeln.
Schutzregelbefunde verwenden ausschließlich `ACTIVE_VERIFIED`,
`RECOMMENDED_NOT_CONFIGURED`, `NOT_VERIFIABLE` oder `BLOCKED`; ein erreichter
Workflow oder eine Codeowners-Datei beweist keine Pflichtregel. Einfachheitshalber
soll die normale Entwicklung weiterhin über Pull Requests erfolgen.

## Versions- und Releasekonzept

Das Konzept ist vorläufig; es begründet keine Zusage, dass oder wann ein
Release erscheint. Solange das Projekt vor Version 1.0 ist, ist das
vorgesehene Schema `0.MINOR.PATCH` (zum Beispiel `0.1.0`). Änderungen an
öffentlichen Schnittstellen oder Datenformaten können innerhalb der 0.x-Reihe
inkompatibel sein und müssen in den Release-Notizen ausdrücklich benannt
werden. Patch-Releases sind für Fehlerkorrekturen ohne beabsichtigte
inkompatible Änderung vorgesehen; tatsächliche Abweichungen sind zu
dokumentieren. Version 1.0 erfordert einen gesonderten Maintainer-Beschluss
mit definierten Stabilitätszusagen.

Release-Notizen enthalten mindestens:

- unterstützte Windows-Versionen und die Testbasis;
- unterstützte Datenformate, Migrations-/Upgradepfade und bekannte Grenzen;
- Kompatibilitätsstatus öffentlicher Schnittstellen und des gegebenenfalls
  vorhandenen Plugin-SDK;
- Änderungen, bekannte Probleme sowie Sicherheits- und Lizenzhinweise.

Ein Release-Tag verwendet `v` und eine Versionsnummer, etwa `v0.1.0`. Tags
werden erst nach Freigabe als unveränderliche, annotierte Git-Tags auf den
geprüften Commit gesetzt. Vorabversionen sind ausdrücklich keine stabilen
Releases.

Vor einer öffentlichen Freigabe müssen alle folgenden Gates erfüllt sein:

1. **Freigabe:** Der Maintainer prüft Umfang und Release-Notizen und
   dokumentiert die Freigabe des konkreten Kandidaten.
2. **Tests und Build:** Die festgelegten Prüfungen bestehen. Fehlende Checks
   gelten nicht als bestanden.
3. **Sicherheit:** Der nötige Review ist dokumentiert, blockierende Befunde
   behoben und Restrisiken ausdrücklich bewertet. Bei Stufe B ist die
   unabhängige Prüfung Teil dieses Gates.
4. **Lizenzierung:** Die Projektlizenz sowie Rechte- und Lizenzhinweise für
   Legacy- und Drittkomponenten sind geprüft. Ungeklärte Rechte stoppen die
   Freigabe des betroffenen Inhalts.

Das Setzen eines Tags oder das Erstellen eines Releases löst kein
automatisches Deployment aus. Veröffentlichung und Verteilung benötigen einen
separaten, dokumentierten Maintainer-Schritt.

## Überarbeitung

Der menschliche Maintainer überprüft diese Regeln bei einer Änderung des
Rollenmodells, vor Stufe B, vor dem ersten Produktionsrelease und nach
wesentlichen Governance- oder Sicherheitsvorfällen. Änderungen an diesen
Regeln werden wie andere wesentliche Governance-Entscheidungen vorgeschlagen
und durch die menschliche Merge- oder dokumentierte Entscheidungsfreigabe
angenommen.
