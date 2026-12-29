# R1-Ausführungsplan

## Status und Grenze

Dieser Plan ist **nicht gestartet**. Die technische Bootstrap- und
Testvorbereitung aus G0-08 erzeugt weder einen R1-Start noch eine produktive
Legacy-Übernahme. R0 bleibt bis zum vollständigen, menschlich freigegebenen
Exit-Gate-Stand blockiert.

## Voraussetzungen vor R1

1. Daniel prüft den konkreten Bootstrap- und Legacy-PR-Stand und hält den
   formalen Sign-off dauerhaft fest.
2. Rechte, Lizenzen, Scope und Contributor-Herkunft der tatsächlich
   ausgewählten Komponenten sind je Kandidat entschieden.
3. Die unabhängige Security-Prüfung für sicherheitskritische Kandidaten ist
   vorhanden oder der jeweilige Bereich bleibt `BLOCKED`.
4. CI verweist auf bestandene Läufe mit sauber getrennten R0- und
   Legacy-Ergebnissen; Hardware- und Windows-Hello-Lücken bleiben sichtbar.
5. Eine kleine, neue R1-Entscheidung grenzt Isolation, erste Migrationsmenge
   und Datenformatwirkung ab.

## Ausführungsschritte

| Schritt | Status | Abgrenzung |
| --- | --- | --- |
| R0-Gate und Maintainer-Sign-off | `BLOCKED` | kein automatischer Übergang |
| Legacy-Kandidaten und Notices auswählen | `BLOCKED` | #8/#9 und Kandidatenentscheidung |
| Quarantäne und Abhängigkeitsrichtung umsetzen | `NOT_RUN` | eigener R1-PR |
| fokussierte Regression als dauerhafte Baseline | `NOT_RUN` | Ergebnis aus G0-08 dient nur als Evidenz |
| Windows-Skeleton | `NOT_RUN` | keine Produktfunktion vorziehen |
| unabhängige Security-/Rechtsprüfung | `PENDING INDEPENDENT REVIEW` | nicht durch CI oder Copilot ersetzbar |

Der isolierte `.bootstrap/`-Pfad ist weder Migrationsziel noch Quellmodul.
Eine spätere Übernahme muss Herkunft, Hash, Notices, Modulgrenze und
Kompatibilitätsfolgen in einem eigenen PR dokumentieren.
