# R0-Blocker-Backlog

Dieses Backlog ist die Abarbeitungsreihenfolge für bestätigte R0-Blocker.
Separate PRs sollen jeweils genau einen unabhängigen Blocker schließen. Die
Roadmap- oder Audit-Dokumentation in der R0-PR löst diese Blocker nicht.

`parallel` bedeutet, dass Issue-Bearbeitung parallel zur anderen
Kategorie möglich ist, nicht dass der Gate-Blocker danach automatisch besteht.

| Reihenfolge | Issue | Gate | Priorität | Abhängigkeit | Status | Parallelisierung |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | wird nach Issue-Erstellung ergänzt | G0-08 | P0 | R0-Repository-/Toolchain-Basis | offen | kann mit 2/3/4 technisch vorbereitend parallel laufen, Freigabe erst unabhängig belegt |
| 2 | wird nach Issue-Erstellung ergänzt | G0-05 | P0 | Legacy-Commit und Isolationsmodell | offen | Herkunft/Lizenz kann parallel zu 3 |
| 3 | wird nach Issue-Erstellung ergänzt | G0-04 | P0 | Nutzungs-/Verteilungsmodell und Befund 2 | offen | Entscheidungsvorbereitung parallel; Endentscheidung hängt von Legacy-/Drittkomponentenbefund ab |
| 4 | wird nach Issue-Erstellung ergänzt | G0-03 | P1 | Maintainer-Zuständigkeit; Entscheidungen 2/3 benötigen diesen Prozess | offen | Prozessentwurf parallel, Sign-off darf nicht rückdatiert werden |
| 5 | R0-Abschlussprüfung mit diesem Bericht und den geschlossenen Issues | G0-01–G0-12 | P0 | 1–4 geschlossen, CI-PR-Läufe nachgewiesen | offen | nicht vor 1–4 |

## Begründung

1. **Bootstrap und CI zuerst:** Ohne reproduzierbare Umgebung sind spätere
   Lizenz-, Review- oder Migrationsnachweise nicht stabil wiederholbar.
2. **Legacy-Rechte vor Übernahme:** Herkunft, Contributor- und
   Drittkomponentenrechte müssen vor jeder Reuse-Entscheidung geklärt werden.
3. **Projektlizenz nach Nutzungs- und Bestandsaufnahme:** Die Entscheidung hängt
   vom geplanten Verteilungsmodell und den tatsächlich zugelassenen Legacy-/
   Abhängigkeitsrechten ab.
4. **Governance und Review formal abschließen:** Jede der Entscheidungen
   braucht eine nachvollziehbare Rolle, Evidenz, Freigabe und ggf. Widerruf.
5. **R0 erneut prüfen:** Erst nach Schließung und belastbaren CI-Läufen kann der
   Maintainer `R0 READY FOR APPROVAL` dokumentieren. Das öffnet R1 nicht
   automatisch; es erfordert einen zusätzlichen Sign-off.

## Prioritätsregeln

- P0 blockiert ein Pflicht-Gate oder den sicheren Start von R1.
- P1 ist wichtig, aber R0-blockierend nur, wenn das betroffene Gate in der
  konkreten Abschlussprüfung als verpflichtend bestätigt wird. In diesem Audit
  ist G0-03 für belastbare Sicherheits- und Lizenzentscheidungen erforderlich
  und daher organisatorisch vor R1 zu schließen.
- R2–R7-Implementierungsfragen werden hier nicht als künstliche R0-Blocker
  geführt.

## Abschlusskriterium des Backlogs

Für jedes Pflicht-Issue: Definition of Done erfüllt, verknüpfte PR und
Prüfungen vorhanden, Gate-Bericht mit Commit/Nachweis aktualisiert,
Maintainer-Freigabe dokumentiert. Das bloße Schließen eines Issues ohne
nachprüfbare Evidenz genügt nicht.
