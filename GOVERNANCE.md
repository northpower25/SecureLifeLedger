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

## Verbindliche Teamstruktur

Das Team besteht derzeit aus zwei Beteiligten.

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

Ein einzelner menschlicher Maintainer kann Entwicklungsentscheidungen
treffen und Entwicklungs-Pull-Requests nach prüfbarer Evidenz freigeben.
Synthetische Testdaten und nicht produktive Versuche sind in diesem Rahmen
zulässig. Copilot bereitet Analyse und Nachweise vor, ist aber kein
unabhängiger Reviewer. Risiken, nicht geprüfte Sicherheitsannahmen und
fehlende unabhängige Prüfungen bleiben sichtbar.

Die Entwicklungsfreigabe erlaubt weder den Einsatz mit echten schützenswerten
Daten noch eine Aussage über Produktions- oder Sicherheitsreife.

### Stufe B: Spätere Community- und Produktivphase

Der Übergang in Stufe B erfolgt ausschließlich durch einen ausdrücklich
unterzeichneten Maintainer-Beschluss. Zusätzliche menschliche Maintainer und
unabhängige Reviewer sind benannt; nur ein benannter Mensch kann dafür eine
unabhängige Prüfung erbringen. Sicherheitskritische Releases benötigen den im
Releaseumfang festgelegten unabhängigen Review. Externe Security- sowie
gegebenenfalls Lizenz- oder Rechtsprüfungen sind vor dem entsprechenden
Release-Gate verpflichtend.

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
  InReview --> Accepted: menschlicher Sign-off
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
sind, werden inhaltlich nicht rückwirkend umgeschrieben. Vor ihrer Verwendung
als Umsetzungs- oder Releasegrundlage muss der Maintainer den Bestand jedoch
ausdrücklich ratifizieren und dies mit der unten beschriebenen Sign-off-
Vorlage festhalten.

## Review und Sign-off

Jede verbindliche Entscheidung verlinkt:

- das Problem, den Umfang und die Alternativen;
- technische Evidenz und ausgeführte Prüfungen;
- bekannte Risiken, offene Fragen und Abhängigkeiten;
- den erforderlichen Reviewumfang und eine belastbare Bewertung der
  Unabhängigkeit;
- bei Annahme einen dauerhaften menschlichen Sign-off.

Die kopierbare Vorlage steht in
[`docs/governance/decision-signoff-template.md`](docs/governance/decision-signoff-template.md).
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

Für R0 und die Stufe A genügt für normale Dokumentations- und
Entwicklungsarbeiten ein menschlicher Maintainer-Sign-off. Copilot liefert
dafür technische Nachweise. Der Maintainer dokumentiert, welche Risiken
akzeptiert und welche als Blocker offen bleiben.

Sicherheitskritische Funktionen, produktive Kryptografie, Authentifizierung,
produktive Nostr/Marmot-Kommunikation, Storage-Migrationen sowie
Veröffentlichungen und Security-Releases benötigen zusätzlich eine
vordefinierte unabhängige Prüfung, sobald sie für Stufe B vorgesehen sind.
Falls die Prüfung nicht identifiziert oder nicht verfügbar ist, bleibt die
Freigabe blockiert. Rechts- oder Lizenzfragen gehen an eine entsprechend
qualifizierte unabhängige Prüfung, wenn das betroffene Gate dies verlangt.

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
   dokumentierte Neubewertung und den erforderlichen Sign-off voraus.

Kritische Befunde blockieren Implementierung und Freigabe. Bereits
veröffentlichte Entscheidungen und Versionen bleiben historisch nachvollziehbar.

## Pull Requests und Entwicklungsfreigaben

Änderungen fließen über kleine, thematisch zusammenhängende Pull Requests ein.
Ein PR benennt Ziel, Risiken, Prüfungen, erforderlichen Entscheidungsstand und
offene Punkte. Der Maintainer verwendet
[`/.github/R0_PR_REVIEW_CHECKLIST.md`](.github/R0_PR_REVIEW_CHECKLIST.md),
soweit der Gegenstand R0 betrifft.

Ein erfolgreicher PR, bestandene CI oder das Schließen eines Issues gilt nicht
als Gate- oder Releasefreigabe. G0-03 bleibt bis zu menschlichem Review und
Sign-off `PENDING MAINTAINER SIGN-OFF`; R0 bleibt bis zur Erfüllung aller
Exit-Gates blockiert. R1 beginnt nicht automatisch.

## GitHub-Branch-Protection und Rulesets

Die GitHub-Branchauflistung meldete am 2026-12-29 für `main` den Wert
`protected: false`. Das bestätigt keine Aussagen über Rulesets oder deren
detaillierte Regeln. Der lesende Abruf liefert insbesondere keinen
nachgewiesenen Prüfstatus für Ruleset-Regeln, required Status Checks,
Review-Anforderungen oder Administratorausnahmen. Eine spätere API-Abfrage mit
unzureichenden Rechten ist keine Bestätigung.

Vor einer Verschärfung prüft ein berechtigter Repository-Administrator manuell:

1. Settings → Rules → Rulesets für Regeln mit Ziel `main` und deren Priorität;
2. erforderliche Pull Requests, Reviews, Merge-Methoden und das Verwerfen
   veralteter Freigaben;
3. tatsächlich eingerichtete, eindeutig benannte Pflichtprüfungen;
4. Blockade bei fehlgeschlagenen Checks oder ungelösten Review-Unterhaltungen;
5. Schutz vor Force-Push und Löschung;
6. bewusst gesetzte Administratorausnahmen und ihre Dokumentation.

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

Der menschliche Maintainer überprüft diese Regeln bei einer Änderung der
Teamstruktur, vor Stufe B, vor dem ersten Produktionsrelease und nach
wesentlichen Governance- oder Sicherheitsvorfällen. Änderungen werden wie
verbindliche Entscheidungen vorgeschlagen, geprüft und mit menschlichem
Sign-off angenommen.
