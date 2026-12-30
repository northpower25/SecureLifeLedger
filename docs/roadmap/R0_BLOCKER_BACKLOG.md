# Priorisierter R0-Blocker-Backlog

## Gesamtstatus

Nach der Maintainer-Phasenpräzisierung in ADR 0013 gibt es im R0-Scope keine
offene technische R0-Pflichtlücke mehr. Der Phasenabschluss selbst ist nicht
automatisch: erst finaler PR-/Merge-CI und Daniels `R0`-Entscheidung.

## Abschlusscheck

| Reihenfolge | Gegenstand | Gate | Status | Nächster Nachweis |
| --- | --- | --- | --- | --- |
| 1 | ADR 0013, `LICENSE`, `NOTICE.md`, SPDX-Metadaten | G0-04 | `IN PR` | Foundation-CI und menschlicher Merge |
| 2 | Gate-Report, Roadmap und R1-Plan aktualisiert | G0-11/G0-12 | `IN PR` | Links, Mermaid und Issue-Nummern prüfen |
| 3 | Finale R0-Entscheidung | alle G0 | `PENDING MAINTAINER` | konkreter Commit, Restrisiken, expliziter Sign-off |
| 4 | Branchschutz-Restrisiko akzeptieren oder härten | G0-03 | `PENDING MAINTAINER` | `main protected: false` und Ruleset-Status im Sign-off |

Die App konnte das vorhandene Repository lesen, aber das Ruleset nicht
administrativ schreiben. Die konkrete manuelle Konfiguration und
Verifikation steht in
[`main-ruleset-solo-maintainer.md`](../governance/main-ruleset-solo-maintainer.md).

## Erledigte frühere Blocker

| Gegenstand | Evidenz und aktuelle Bedeutung |
| --- | --- |
| Governance | Prozessdokumente belegt; #22 bleibt für die Branchschutz-/Ruleset-Restentscheidung offen. `main protected: false` bleibt Restrisiko. |
| Windows/SQLCipher | #20 geschlossen; Lauf #52675543171 auf Linux und Windows erfolgreich. |
| Foundation-CI | #52680058539 und #52680058498 auf `main` `39a03f2` erfolgreich. |
| R1-Tracking | reale Issues #29–#32; keine erfundenen Nummern und keine `NOT_CREATED`-Entwürfe. |

## Offene spätere Gates

| Kategorie | Issue | Blockiert |
| --- | --- | --- |
| Rechts/Lizenz und Legacy-Rechte | #21 | produktive Legacy-Übernahme und öffentliche Distribution |
| Security Review | #30 | Übernahme eines sicherheitskritischen Kandidaten |
| R1 Identity-/Hardwarematrix | #29 | Vollständiger Plattformsicherheitsnachweis |
| R1 Windows-Skeleton | #31 | R1-Abschluss, nicht R1-Planung |
| R1 Legacy-Regression | #32 | R1-Baseline, nicht isolierte R0-Infrastruktur |

## Trackingregel

Ein geschlossenes Issue beweist kein Gate. #21 und #22 bleiben offen, bis der
Rechts-/Kandidatenumfang beziehungsweise das Branchschutz-Restrisiko entschieden
ist. #20 ist nur für den konkret belegten technischen SQLCipher-Auftrag erledigt.
Productive Migration, Distribution und unabhängige Reviews besitzen weiterhin
eigene offene Nachweise.
