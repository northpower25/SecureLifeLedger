# Priorisierter R0-Blocker-Backlog

## Gesamtstatus

**R0 BLOCKED.** Die Tabelle ordnet jeden verbleibenden Pflichtblocker einem
historischen Issue und, soweit noch kein aktuelles Issue existiert, einem
vollständigen Entwurf in
[`R0_ISSUE_DRAFTS.md`](R0_ISSUE_DRAFTS.md) zu. `NOT_CREATED` bedeutet, dass in
diesem Lauf keine schreibfähige GitHub-Issue-Schnittstelle verfügbar war; es
wird ausdrücklich keine erfundene Issue-Nummer oder URL angegeben.

| Reihenfolge | Issue / Entwurf | Gate | Priorität | Abhängigkeiten | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | [#22](https://github.com/northpower25/SecureLifeLedger/issues/22); historische Ablage `R0-G0-03-01` und [#7](https://github.com/northpower25/SecureLifeLedger/issues/7) | G0-03 | P0 | keine technische Abhängigkeit; administrativer Zugriff | `BLOCKER OFFEN / IN BEARBEITUNG` |
| 2 | `R0-G0-04-01`; historisch [#9](https://github.com/northpower25/SecureLifeLedger/issues/9) | G0-04 | P0 | Ergebnisse #8 und qualifizierte Rechtsprüfung | `BLOCKER OFFEN / NOT_CREATED` |
| 3 | `R0-G0-05-01`; historisch [#8](https://github.com/northpower25/SecureLifeLedger/issues/8) | G0-05 | P0 | Inventur aus PR #12 und qualifizierte Rechtsprüfung | `BLOCKER OFFEN / NOT_CREATED` |
| 4 | `R0-G0-04-02`; historisch [#9](https://github.com/northpower25/SecureLifeLedger/issues/9) | G0-04 | P0 | `R0-G0-04-01` und Maintainer-Entscheidung | `BLOCKER OFFEN / NOT_CREATED` |
| 5 | `R0-G0-08-01`; historisch [#10](https://github.com/northpower25/SecureLifeLedger/issues/10) | G0-08 | P0 | abgeschlossener Windows-CI-Lauf und Artefakte | `BLOCKER OFFEN / NOT_CREATED` |
| 6 | [#17](https://github.com/northpower25/SecureLifeLedger/issues/17) / [PR #18](https://github.com/northpower25/SecureLifeLedger/pull/18) | G0-12 | P0 | Reihen 1–5 sowie reale Issue-Nummern/URLs | `IN BEARBEITUNG` |

## 1. Governance und Ruleset-Nachweis

- **Issue/Entwurf:** [#22](https://github.com/northpower25/SecureLifeLedger/issues/22),
  Verifikationsnachweis in
  [`g0-03-verification.md`](../governance/g0-03-verification.md)
- **nächster konkreter Schritt:** Daniel prüft Governance und GitHub Rules; der
  vollständige Name/Commit/Umfang der Prüfung wird dauerhaft eingetragen.
- **parallel bearbeitbar:** Ja, parallel zur Rechts- und Bootstrap-Prüfung.
- **separater Sign-off:** Nein; menschlicher Review/Merge, danach in die eine R0-Phasenentscheidung übernehmen.
- **fehlender Nachweis:** menschlicher Review/Merge; effektive Ruleset-/Branch-Regeln,
  Pflichtprüfungen und Review-Anforderungen des geprüften Stands.

## 2. Qualifizierte Rechtsprüfung der Lizenzstrategie

- **Issue/Entwurf:** `R0-G0-04-01`
- **nächster konkreter Schritt:** qualifizierte Stelle prüft die bedingte Core-,
  SDK- und Plugin-Strategie gegen Legacy, Third Parties und Verteilungsmodelle.
- **parallel bearbeitbar:** Ja, mit Rechtskette G0-05; beide benötigen teilbare
  Evidenz, dürfen sich aber nicht gegenseitig als erledigt behandeln.
- **separater Sign-off:** Nein; qualifizierte Rechtsprüfung aus Issue #21 und Ergebnis sind Nachweis für die spätere R0-Phasenentscheidung.
- **fehlender Nachweis:** Prüfbericht, konkrete Geltung/Ausnahmen und Freigabe-
  oder Ausschlussentscheidung.

## 3. Legacy-Rechtekette und Notices

- **Issue/Entwurf:** `R0-G0-05-01`
- **nächster konkreter Schritt:** Rechte an Beiträgen, externe Vereinbarungen,
  Drittkomponenten und auszuliefernde Notices je Kandidat nachweisen.
- **parallel bearbeitbar:** Ja, mit `R0-G0-04-01`; Abschluss nicht ohne die
  Candidate-by-Candidate-Entscheidung.
- **separater Sign-off:** Nein; Kandidatenentscheidung wird in die eine R0-Phasenentscheidung übernommen.
- **fehlender Nachweis:** qualifizierter Rechtsbefund, vollständige Notice-/
  Copyright-Matrix und Entscheidung je Kandidat: freigeben, anpassen oder
  ausschließen.

## 4. Lizenz-, SPDX- und Notice-Implementierung

- **Issue/Entwurf:** `R0-G0-04-02`
- **nächster konkreter Schritt:** nach rechtlichem Befund Root-`LICENSE`,
  SPDX-Metadaten, Notices und Contributor-Regeln in einer kleinen PR umsetzen.
- **parallel bearbeitbar:** Nein; abhängig von `R0-G0-04-01`.
- **separater Sign-off:** Nein; die geprüfte Implementierungs-PR genügt, die Rechtsprüfung aus Issue #21 bleibt Voraussetzung.
- **fehlender Nachweis:** geprüfte Lizenzartefakte und erfolgreiche CI der
  konkreten Lizenz-PR.

## 5. Windows- und Bootstrap-Nachweis

- **Issue/Entwurf:** `R0-G0-08-01`
- **nächster konkreter Schritt:** die Windows-Abhängigkeit des SQLCipher-
  Bindings aus Lauf #52641724995 diagnostizieren und beheben, den Lauf auf
  demselben Toolchain-Stand wiederholen und das aktualisierte Artifact prüfen.
- **parallel bearbeitbar:** Ja, vollständig unabhängig von Rechtsfragen.
- **separater Sign-off:** Nein; Lauf und Plattformgrenzen fließen in die eine R0-Phasenentscheidung ein.
- **fehlender Nachweis:** abgeschlossenes Windows-Ergebnis, Artefaktbezug und
  dokumentierte Akzeptanz der Plattformgrenzen.

## 6. Tatsächliches Issue-Tracking und Abschluss-Review

- **Issue:** #17, Abschluss-PR #18.
- **nächster konkreter Schritt:** Entwürfe nach Prüfung auf Duplikate tatsächlich
  anlegen; Issue-Nummern und URLs hier und im Gate-Bericht eintragen.
- **parallel bearbeitbar:** Nein; Abschluss folgt erst nach den
  G0-03/G0-04/G0-05/G0-08-Nachweisen oder ihrer expliziten Blockade.
- **separater Sign-off:** Nein; Abschluss erfolgt nur durch die eine R0-Phasenentscheidung.
- **fehlender Nachweis:** reale Issues für alle offenen Pflichtblocker, neue
  Head-CI und die einzige R0-Phasenentscheidung.

## R1-Voraussetzungen außerhalb des R0-Blockers

Die vollständigen `NOT_CREATED`-Entwürfe `R1-01` bis `R1-04` sind im
R1-Ausführungsplan referenziert. Sie dürfen nicht als R0-abgeschlossen gelten,
sondern verhindern nur die Auswahl oder Migration des jeweiligen R1-Kandidaten.

## Abschlussregel

Das Schließen der historischen Issues #7–#10 oder ihrer PRs entfernt keinen
Eintrag. Ein Blocker wechselt erst nach überprüfbarer Evidenz auf `DONE`;
Zuständig bleiben die eine R0-Phasenentscheidung und, soweit einschlägig,
unabhängige Security- oder Rechtsprüfung.
