# R0-Blocker-Backlog

Dieses Backlog ist die Abarbeitungsreihenfolge für bestätigte R0-Blocker.
Separate PRs sollen jeweils genau einen unabhängigen Blocker schließen. Die
Roadmap- oder Audit-Dokumentation in der R0-PR löst diese Blocker nicht.

`parallel` bedeutet, dass Issue-Bearbeitung parallel zur anderen
Kategorie möglich ist, nicht dass der Gate-Blocker danach automatisch besteht.

| Reihenfolge | Issue | Gate | Priorität | Abhängigkeit | Status | Parallelisierung |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [#7](https://github.com/northpower25/SecureLifeLedger/issues/7) | G0-03 | P0 | Maintainer-Zuständigkeit | offen | kann parallel zu #8 und technischer Vorbereitung von #10 bearbeitet werden |
| 2 | [#8](https://github.com/northpower25/SecureLifeLedger/issues/8) | G0-05 | P0 | Legacy-Commit und Isolationsmodell; Sign-off gemäß #7 | offen | Herkunft/Lizenz parallel zu #7 |
| 3 | [#10](https://github.com/northpower25/SecureLifeLedger/issues/10) | G0-08 | P0 | technischer Vorlauf; Abschluss nach #7 und #8 | offen | Vorbereitung sofort parallel; finaler Sign-off nach 1/2 |
| 4 | [#9](https://github.com/northpower25/SecureLifeLedger/issues/9) | G0-04 | P0 | Nutzungs-/Verteilungsmodell, #8 und #7 | offen | Entscheidungsvorbereitung parallel; Endentscheidung wartet auf 1/2 |
| 5 | R0-Abschlussprüfung mit diesem Bericht und den geschlossenen Issues | G0-01–G0-12 | P0 | 1–4 geschlossen, CI-PR-Läufe nachgewiesen | offen | nicht vor 1–4 |

## Begründung

1. **Governance und Review zuerst:** Jede spätere Entscheidung braucht eine
   nachvollziehbare Rolle, Evidenz und dokumentierte Freigabe.
2. **Legacy-Rechte vor Übernahme:** Herkunft, Contributor- und
   Drittkomponentenrechte müssen vor jeder Reuse-Entscheidung geklärt werden.
3. **Bootstrap mit freigegebenem Umfang abschließen:** Ohne reproduzierbare
   Umgebung sind spätere Lizenz-, Review- oder Migrationsnachweise nicht stabil
   wiederholbar; technische Vorbereitung darf parallel zu 1/2 erfolgen.
4. **Projektlizenz nach Nutzungs- und Bestandsaufnahme:** Die Entscheidung hängt
   vom geplanten Verteilungsmodell, #8 und dem in #7 festgelegten Sign-off ab.
5. **R0 erneut prüfen:** Erst nach Schließung und belastbaren CI-Läufen kann der
   Maintainer `R0 READY FOR APPROVAL` dokumentieren. Das öffnet R1 nicht
   automatisch; es erfordert einen zusätzlichen Sign-off.

## Prioritätsregeln

- P0 blockiert ein Pflicht-Gate oder den sicheren Start von R1.
- P1 ist wichtig, aber nicht unmittelbar R0-blockierend. Kein bestätigter
  Pflichtblocker dieses Audits erfüllt diese niedrigere Einstufung; daher
  tragen alle vier Issues P0.
- R2–R7-Implementierungsfragen werden hier nicht als künstliche R0-Blocker
  geführt.

## Abschlusskriterium des Backlogs

Für jedes Pflicht-Issue: Definition of Done erfüllt, verknüpfte PR und
Prüfungen vorhanden, Gate-Bericht mit Commit/Nachweis aktualisiert,
Maintainer-Freigabe dokumentiert. Das bloße Schließen eines Issues ohne
nachprüfbare Evidenz genügt nicht.
