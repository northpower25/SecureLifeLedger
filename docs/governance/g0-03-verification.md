# G0-03: Verifikation von Governance-Durchsetzung und Sign-off

## Ergebnis und Prüfstand

**Historischer Status am Stand `69548da`: `BLOCKED`.**

Diese Verifikation prüft den gemergten `main`-Stand
[`69548dad5410da01fbd56466934c18aa67930f5d`](https://github.com/northpower25/SecureLifeLedger/commit/69548dad5410da01fbd56466934c18aa67930f5d)
zum 30.12.2026. Sie bestätigt die Dokumentation der Governance, ersetzt aber
keinen menschlichen Sign-off. Ein Dokument, ein gemergter Pull Request oder
bestandenes CI ist weder eine Gate- noch eine Sicherheits- oder Releasefreigabe.

Die Zwei-Beteiligten-Struktur ist in [`GOVERNANCE.md`](../../GOVERNANCE.md)
korrekt beschrieben: Daniel entscheidet als menschlicher Maintainer, Copilot
bereitet Analyse und Evidenz vor. CODEOWNERS benennt ausschließlich
[`@northpower25`](../../.github/CODEOWNERS). Copilot bleibt kein unabhängiger
menschlicher Reviewer.

## Folgebewertung vom 30.12.2026

Der Prozessanteil von G0-03 ist im aktuellen Solo-Maintainer-Modell `PASS`.
PR #26 und PR #28 wurden durch `@northpower25` in `main` gemergt; `GOVERNANCE.md`
verlangt für normale
Entwicklungs-PRs genau diesen menschlichen Merge. Ein zweiter menschlicher
Reviewer ist weder vorhanden noch für diesen R0-Scope erforderlich.

Die klassische Branch-Protection-Einstellung lautet weiterhin
`protected: false`; Rulesets sind mit der verfügbaren Integration nicht
verifizierbar. Dieser administrative Zustand bleibt ein R0-Restrisiko und eine
spätere Härtungsaufgabe, ist aber nach der verbindlichen Governance nicht als
vierter menschlicher Reviewer oder zusätzliche G0-03-Bedingung umzudeuten.

## Tatsächliche Nachweise

| Gegenstand | Tatsächlicher Nachweis | Governance-Bewertung |
| --- | --- | --- |
| Ursprungsprozess G0-03 | [Issue #7](https://github.com/northpower25/SecureLifeLedger/issues/7), [PR #11](https://github.com/northpower25/SecureLifeLedger/pull/11), Merge durch `@northpower25` | Prozessdokumente wurden versioniert. Ein PR-Merge ohne aufgezeichnete Review-Kommentare oder getrennten Sign-off ist kein G0-03-PASS. |
| Menschliche Produktentscheidung | [Issue #14](https://github.com/northpower25/SecureLifeLedger/issues/14) und `G0-04-LIC-001-v1` in [g0-04-license-decision.md](g0-04-license-decision.md) | Prüferfähiges Beispiel für einen bedingten Maintainer-Beschluss. Die Entscheidung ist bewusst keine Rechts-, Lizenz- oder Gatefreigabe. |
| ADR-Bestand | [`docs/adr/README.md`](../adr/README.md): 0001–0004 `Accepted`, 0005–0012 `Proposed` | Die historischen `Accepted`-Status sind Bestand, aber keine Ratifizierung nach dem neuen Prozess. Vor neuer Verwendung ist ein standbezogener Sign-off erforderlich. |
| RFC-Bestand | [`docs/rfc/README.md`](../rfc/README.md) | Keine RFC vorhanden; Annahme, Ablehnung, Widerruf und Ablösung wurden daher noch nicht anhand eines RFC-Falls praktisch nachgewiesen. |
| Aktueller G0-03-Blocker | [Issue #22](https://github.com/northpower25/SecureLifeLedger/issues/22), [PR #26](https://github.com/northpower25/SecureLifeLedger/pull/26) | Das aktuelle, deduplizierte Folge-Issue bildet den noch fehlenden G0-03-Nachweis ab. Es ersetzt die veraltete Aussage, `R0-G0-03-01` sei nicht angelegt worden. |
| R0-Gesamtstand | [R0 Exit-Gate-Bericht](../roadmap/R0_EXIT_GATE_REPORT.md) | R0 und R1 bleiben blockiert; diese Verifikation startet oder genehmigt keine Phase. |

## Abweichungen und offene Nachweise

1. PR #11 wurde durch den Maintainer gemergt, enthält aber keine
   Review-Freigabe und keinen separat verlinkten G0-03-Sign-off. Merge und
   Governance-Einhaltung werden deshalb getrennt.
2. Die Regeln decken Annahme, Ablehnung, Zurückziehung, Ablösung und
   Interessenkonflikte ab. Ein realer Widerrufs- oder `Superseded`-Fall ist im
   aktuellen Bestand jedoch nicht vorhanden und bleibt eine Prozessprüfung,
   kein Durchsetzungsnachweis.
3. Die historischen ADRs 0001–0004 besitzen keinen sichtbaren,
   standbezogenen Ratifizierungsnachweis nach Einführung der Sign-off-Pflicht.
4. Die vorhandene Sign-off-Vorlage war für RFCs und ADRs geeignet, aber nicht
   vollständig gate-spezifisch. Die versionierte
   [R0-Maintainer-Sign-off-Vorlage](r0-maintainer-signoff-template.md)
   schließt diese Lücke.
5. Die administrative Wirksamkeit von Rulesets, Pflichtprüfungen und
   Review-Anforderungen ist mit den verfügbaren Lesedaten nicht belegbar.

`CONDITIONAL`, wie bei `G0-04-LIC-001-v1`, dokumentiert einen
Maintainer-Beschluss mit Bedingungen. Es erfüllt ein verpflichtendes Gate
nicht automatisch; ein Gate-Bericht muss separat alle Anforderungen prüfen.

## Evidenzkette für verbindliche Entscheidungen

### Diagramm: Entscheidung ohne vorweggenommene Freigabe

Das Diagramm zeigt den vorgeschriebenen Ablauf. Es behauptet nicht, dass die
unabhängigen oder menschlichen Prüfungen für G0-03 bereits stattgefunden haben.

```mermaid
flowchart LR
  A["Entwurf oder Analyse"] --> B["Vollständige Evidenz, Risiken und Prüfumfang"]
  B --> C{"Menschliche Entscheidung erforderlich?"}
  C -->|nein| D["Unverbindliche Arbeitsunterlage"]
  C -->|ja| E{"Menschlicher Maintainer-Sign-off?"}
  E -->|fehlt| F["PENDING MAINTAINER SIGN-OFF"]
  E -->|vorhanden| G{"Unabhängige Prüfung erforderlich?"}
  G -->|nein| H["Entscheidung dokumentiert; Gate separat bewerten"]
  G -->|ja| I{"Nachweis vollständig?"}
  I -->|nein| J["BLOCKED / PENDING INDEPENDENT REVIEW"]
  I -->|ja| H
  H --> K["Getrennte Gate-, Release- oder Umsetzungsbewertung"]
```

## Governance-Konformitätsmatrix

| Fall | Darf vorbereiten | Darf entscheiden | Erforderliche Nachweise | Unabhängige Prüfung | Status bei fehlendem Nachweis | Dokumentationsort |
| --- | --- | --- | --- | --- | --- | --- |
| 1. Normale Dokumentations-PR | Copilot und Maintainer | Daniel für Merge bzw. Entwicklungsfreigabe | Scope, Diff, ausgeführte Checks, Risiken | Nein, sofern keine Spezialfreigabe betroffen ist | PR bleibt offen; ggf. `PENDING MAINTAINER SIGN-OFF` | PR, Review-Checkliste |
| 2. Architektur-ADR | Vorzugsweise Copilot oder Beitragende; Daniel prüft | Ausschließlich Daniel für `Accepted`, `Rejected`, `Superseded` | Alternativen, Stand, Tests/Evidenz, Folgen, dauerhafter Sign-off | Je Sicherheits-, Crypto-, Auth- oder sonstigem Scope | `In Review` plus `BLOCKED` bei Pflichtprüfung; kein `Accepted` ohne Sign-off | Nummerierte ADR, Sign-off-Vorlage |
| 3. Sicherheitskritische Codeänderung | Copilot nach dokumentiertem Scope | Daniel für Entwicklungsentscheidung; benannte Freigaberolle für Security-Gate | Threat Model, Negativtests, Befunde/Retest, konkreter Commit, Restrisiken | Pflicht, wenn in Stufe B, vor Produktiv- oder Securityfreigabe gefordert | `BLOCKED` oder `PENDING INDEPENDENT REVIEW` | PR, Security-Evidenz, Entscheidungsnachweis |
| 4. Legacy-Codeübernahme | Copilot für Inventur | Daniel je Kandidat nach qualifizierter Prüfung | Provenienz, Rechte, Notices, SBOM, Security-Evidenz, Kandidatenentscheidung | Rechtsprüfung; zusätzlich Security-Review je kritischem Scope | `BLOCKED` / `PENDING INDEPENDENT REVIEW`; Quarantäne | G0-05-Entscheidungsbogen, Issue/PR, Migrationsdokumente |
| 5. `G0-04-LIC-001-v1` | Copilot | Daniel für bedingte Produktstrategie; Rechtsfreigabe separat | Issue #14, Version, Scope, Bedingungen und Restrisiken | Qualifizierte Rechtsprüfung vor Übernahme/Verteilung | `CONDITIONAL`, aber G0-04 `BLOCKED` | Versionierte Lizenzentscheidung #14 |
| 6. Qualifizierte Rechtsprüfung | Copilot sammelt technische Unterlagen | Qualifizierte unabhängige Fachperson bewertet; Daniel entscheidet anschließend im Produktumfang | Person/Stelle, Unabhängigkeit, Versionen, Scope, Ergebnis, Ausschlüsse | Die Rechtsprüfung selbst ist die unabhängige Prüfung | `PENDING INDEPENDENT REVIEW` | Externer Prüfbericht plus versionierter Maintainer-Beschluss |
| 7. R0-Exit-Gate-Sign-off | Copilot stellt Evidenz und Bericht vor | Daniel | Referenzcommit/PR, Tests, Blocker, Risiken, Reviews, Gate-Bericht | Nur nach Gegenstand des Gates; fehlende Pflichtprüfung blockiert | `PENDING MAINTAINER SIGN-OFF` oder `BLOCKED` | R0-Gate-Sign-off und Gate-Bericht |
| 8. R1-Startfreigabe | Copilot bereitet Readiness-Nachweise vor | Daniel nach R0-Abschluss | Expliziter R0-Sign-off und erfüllte R1-Voraussetzungen | Je vorgesehenem Security-/Lizenzscope | `BLOCKED`; kein automatischer Start | R1-Entscheidung und Roadmap/Gate-Bericht |
| 9. Release mit echten sensiblen Daten | Copilot liefert Build-, Test- und Risikoevidenz | Daniel für Release; erforderliche unabhängige Fachrollen bewerten Teilgates | Artefakt, Threat Model, Datenschutz, Security, Rechte/Lizenzen, Restrisiken | Pflicht für Security- und gegebenenfalls Datenschutz-/Rechtsfragen | `BLOCKED` | Release-Sign-off, Artefaktnachweise, Sicherheits-/Lizenzentscheidungen |
| 10. Widerruf/Ablösung | Jede Rolle meldet Evidenz; Daniel oder designierter Autor entwirft Nachfolger | Daniel | Alte Identität, neue Erkenntnisse, Folgen, neuer Sign-off | Erneut nach betroffenem Risikoscope | Altes Dokument bleibt historisch; Umsetzung `BLOCKED`; Nachfolger `In Review` | Neuer RFC/ADR oder Beschluss; alte Version wird `Superseded` |

## GitHub-Schutzregeln

Die lesbare Branch-Liste meldete am 30.12.2026 für `main` eindeutig
`protected: false`. Rulesets und deren effektive Regeln sind über den
verfügbaren lesenden API-Umfang nicht verifizierbar.

| Prüfgegenstand | Klassifikation | Beleg und Folge |
| --- | --- | --- |
| Klassische Branch Protection von `main` | `RECOMMENDED_NOT_CONFIGURED` | API-Branch-Befund `protected: false`; klassischer PR-/Review-/Pushschutz ist nicht eingerichtet. |
| Rulesets für `main` | `NOT_VERIFIABLE` | Keine mit den verfügbaren Rechten verifizierte Ruleset-Antwort. Daraus darf nicht auf „keine“ oder „aktive“ Rules geschlossen werden. |
| Required Status Checks | `NOT_VERIFIABLE` | Workflowdateien belegen angebotene Checks, nicht deren Pflichtstatus. |
| Required Reviews und Up-to-date-Branch-Regel | `NOT_VERIFIABLE` | Kein belastbarer administrativer Nachweis über den lesenden API-Umfang. |
| Force-Push-/Löschschutz und Bypass-Ausnahmen | `NOT_VERIFIABLE` | Wirksame Regeln und Ausnahmen sind nicht sichtbar belegt. |
| Wirksame G0-03-Schutzwirkung insgesamt | `BLOCKED` | Ohne administrative Bestätigung darf keine Durchsetzung als aktiv behauptet werden. |

### Manuelle Prüfliste für Daniel

Die exakte, aktuelle Konfigurationsanleitung mit den Required-Check-Namen und
den API-Verifikationsbefehlen steht in
[`main-ruleset-solo-maintainer.md`](main-ruleset-solo-maintainer.md).

Ein berechtigter Administrator dokumentiert Prüfdatum, Prüfer, Zielbranch,
Regel-/Ruleset-Namen sowie Links oder Screenshots:

1. **Rules → Rulesets:** alle auf `main` anwendbaren Regeln und ihre Priorität
   auflisten.
2. **Pull Requests:** erforderliche Reviews, Codeowner-Review, Genehmigungen,
   Verwerfen veralteter Reviews und Merge-Methoden erfassen.
3. **Pflichtchecks:** exakte Check-Namen, erforderliche Branch-Aktualität und
   Verhalten bei fehlgeschlagenen oder erwarteten Checks erfassen.
4. **Unterhaltungen:** Auflösung von Review-Threads vor Merge prüfen.
5. **Verletzungsschutz:** Force-Push- und Löschschutz sowie Linear-History- oder
   Signaturregeln dokumentieren.
6. **Ausnahmen:** Administrator-/App-/Bypass-Rechte einschließlich Begründung
   und kompensierender Kontrolle erfassen.
7. **Wirksamkeitsnachweis:** Die tatsächliche Blockade anhand eines nicht
   freigegebenen Teststands prüfen, ohne Schutzregeln abzuschwächen oder zu
   umgehen.
8. Das Ergebnis in Issue #22 und dem R0-Gate-Sign-off mit dem konkreten
   Commit verknüpfen.

## Gate-Entscheidung für G0-03

Die Dokumentationsanforderungen und der menschliche Governance-Merge sind
vorhanden. Der Prozessanteil ist im R0-Scope daher `PASS`; das aggregierte
G0-03 bleibt wegen des unbestätigten Enforcement-Restrisikos `PARTIAL`. Die
fehlende klassische Branch-Protection und nicht verifizierbare Rulesets bleiben sichtbar; sie
ersetzen weder die Governance noch eine spätere R1-/Releaseentscheidung.

Der Governance-Prozessanteil ist erledigt; Issue #22 bleibt ausschließlich
für die Branchschutz-/Ruleset-Restentscheidung geöffnet. Weitere eigenständige
Abweichungen benötigen eine Duplikatprüfung und einen Eintrag im
[`R0-Blocker-Backlog`](../roadmap/R0_BLOCKER_BACKLOG.md).
