# Priorisierter R0-Blocker-Backlog

## Gesamtstatus

**R0 BLOCKED.** Die Tabelle ordnet jeden verbleibenden Pflichtblocker einem
realen aktuellen Issue zu. Die vollständigen Entwürfe und ihre
Duplikatzuordnung stehen in
[`R0_ISSUE_DRAFTS.md`](R0_ISSUE_DRAFTS.md). `CREATED` wird nur für nachweislich
vorhandene GitHub-Issues verwendet.

| Reihenfolge | Issue / Entwurf | Gate | Priorität | Abhängigkeiten | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | `R0-G0-03-01`; aktuell [#22](https://github.com/northpower25/SecureLifeLedger/issues/22), historisch #7 | G0-03 | P0 | keine technische Abhängigkeit; administrativer Zugriff | `BLOCKER OFFEN / CREATED` |
| 2 | `R0-G0-04-01` und `R0-G0-05-01`; aktuell [#21](https://github.com/northpower25/SecureLifeLedger/issues/21), historisch #8/#9 | G0-04/G0-05 | P0 | Inventur aus PR #12 und qualifizierte Rechtsprüfung | `BLOCKER OFFEN / CREATED` |
| 3 | `R0-G0-04-02`; aktuell [#21](https://github.com/northpower25/SecureLifeLedger/issues/21), historisch #9 | G0-04 | P0 | Rechtsbefund und Maintainer-Entscheidung aus #21 | `BLOCKER OFFEN / CREATED` |
| 4 | `R0-G0-08-01`; aktuell [#20](https://github.com/northpower25/SecureLifeLedger/issues/20), historisch #10 | G0-08 | P0 | DLL-Diagnose, abgeschlossener Windows-CI-Lauf und Artefakte | `BLOCKER OFFEN / CREATED` |
| 5 | [#19](https://github.com/northpower25/SecureLifeLedger/issues/19) / [PR #23](https://github.com/northpower25/SecureLifeLedger/pull/23) | G0-12 | P0 | Reihen 1–4 sowie Review des Tracking-Deltas; historisch #17/#18 | `IN BEARBEITUNG` |

## 1. Governance und Ruleset-Nachweis

- **Issue/Entwurf:** #22 / `R0-G0-03-01`
- **nächster konkreter Schritt:** Daniel prüft Governance und GitHub Rules; der
  vollständige Name/Commit/Umfang der Prüfung wird dauerhaft eingetragen.
- **parallel bearbeitbar:** Ja, parallel zur Rechts- und Bootstrap-Prüfung.
- **erforderlicher Maintainer-Sign-off:** Ja.
- **fehlender Nachweis:** datierter Sign-off; effektive Ruleset-/Branch-Regeln,
  Pflichtprüfungen und Review-Anforderungen des geprüften Stands.

## 2. Qualifizierte Rechtsprüfung der Lizenzstrategie

- **Issue/Entwurf:** #21 / `R0-G0-04-01` und `R0-G0-05-01`
- **nächster konkreter Schritt:** qualifizierte Stelle prüft die bedingte Core-,
  SDK- und Plugin-Strategie gegen Legacy, Third Parties und Verteilungsmodelle.
- **parallel bearbeitbar:** Ja, die G0-04- und G0-05-Evidenz wird in #21
  gemeinsam vorbereitet; Governance #22 und Windows #20 bleiben unabhängig.
- **erforderlicher Maintainer-Sign-off:** Ja, nach externer Prüfung.
- **fehlender Nachweis:** Prüfbericht, konkrete Geltung/Ausnahmen und Freigabe-
  oder Ausschlussentscheidung.

## 3. Legacy-Rechtekette und Notices

- **Issue/Entwurf:** #21 / `R0-G0-05-01`
- **nächster konkreter Schritt:** Rechte an Beiträgen, externe Vereinbarungen,
  Drittkomponenten und auszuliefernde Notices je Kandidat nachweisen.
- **parallel bearbeitbar:** Ja, mit `R0-G0-04-01`; Abschluss nicht ohne die
  Candidate-by-Candidate-Entscheidung.
- **erforderlicher Maintainer-Sign-off:** Ja.
- **fehlender Nachweis:** qualifizierter Rechtsbefund, vollständige Notice-/
  Copyright-Matrix und Entscheidung je Kandidat: freigeben, anpassen oder
  ausschließen.

## 4. Lizenz-, SPDX- und Notice-Implementierung

- **Issue/Entwurf:** #21 / `R0-G0-04-02`
- **nächster konkreter Schritt:** nach rechtlichem Befund Root-`LICENSE`,
  SPDX-Metadaten, Notices und Contributor-Regeln in einer kleinen PR umsetzen.
- **parallel bearbeitbar:** Nein; abhängig vom Rechtsbefund im selben Issue #21.
- **erforderlicher Maintainer-Sign-off:** Ja.
- **fehlender Nachweis:** geprüfte Lizenzartefakte und erfolgreiche CI der
  konkreten Lizenz-PR.

## 5. Windows- und Bootstrap-Gate-Sign-off

- **Issue:** #20 / `R0-G0-08-01`
- **nächster konkreter Schritt:** die Windows-Abhängigkeit des SQLCipher-
  Bindings aus Lauf #52641724995 diagnostizieren und beheben, den Lauf auf
  demselben Toolchain-Stand wiederholen und das aktualisierte Artifact prüfen.
- **parallel bearbeitbar:** Ja, vollständig unabhängig von Rechtsfragen.
- **erforderlicher Maintainer-Sign-off:** Ja.
- **fehlender Nachweis:** abgeschlossenes Windows-Ergebnis, Artefaktbezug und
  dokumentierte Akzeptanz der Plattformgrenzen.

## 6. Tatsächliches Issue-Tracking und Abschluss-Review

- **Issue:** #19, Abschluss-PR #23; historisch #17 und #18.
- **nächster konkreter Schritt:** Tracking-Dokumente reviewen, PR-CI am finalen
  Head abwarten und Daniel nur über `Refs #17` auf den weiterhin blockierten
  R0-Stand verweisen.
- **parallel bearbeitbar:** Nein; Abschluss folgt erst nach Review der
  Zuordnung, nicht nach der Behebung der G0-03/G0-04/G0-05/G0-08-Inhalte.
- **erforderlicher Maintainer-Sign-off:** Ja.
- **fehlender Nachweis:** Review/PR-CI des aktuellen Heads und separater
  finaler R0-Sign-off.

## R1-Voraussetzungen außerhalb des R0-Blockers

Die vollständigen Entwürfe `R1-01` bis `R1-04` bleiben `NOT_CREATED`, weil die
verfügbare GitHub-Schnittstelle keine Issue-Mutationsoperation bereitstellte.
Die Sperre ist im Auditbericht dokumentiert; Rechte wurden nicht umgangen und
keine Nummern erfunden. Sie dürfen nicht als R0-abgeschlossen gelten, sondern
verhindern die Auswahl oder Migration des jeweiligen R1-Kandidaten.

## Abschlussregel

Das Schließen der historischen Issues #7–#10 oder ihrer PRs entfernt keinen
Eintrag. Ein Blocker wechselt erst nach überprüfbarer Evidenz und menschlichem
Sign-off auf `DONE`.
