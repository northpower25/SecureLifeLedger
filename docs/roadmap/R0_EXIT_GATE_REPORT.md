# R0 Exit-Gate-Bericht

## Bewertungsstand

Dieser Bericht dokumentiert die vorbereiteten Nachweise für R0. Er ist keine
Gate-Freigabe. G0-03 bleibt nach diesem Pull Request
`PENDING MAINTAINER SIGN-OFF`, bis Daniel den konkreten Stand geprüft und
unterschrieben hat.

## G0-03: Governance, RFC/ADR-Review und Freigabe

**Vorläufige Empfehlung:** Nach menschlicher Prüfung und Sign-off als `PASS`
bewerten.

Die Governance dokumentiert:

- die tatsächliche Zwei-Beteiligten-Struktur und getrennte menschliche/KI-Rollen;
- Stufe A für die Ein-Maintainer-R&D-Phase und einen nicht automatischen
  Übergang zu Stufe B;
- den RFC-/ADR-Lebenszyklus einschließlich zulässiger Übergänge;
- verpflichtenden menschlichen Sign-off für verbindliche Entscheidungen;
- getrennte Entwicklungs-, unabhängige Security- und Produktivfreigabe;
- Widerspruch, Widerruf, Superseding, Interessenkonflikte und
  Sicherheitsekalation;
- die Blockerkennzeichnung `BLOCKED` beziehungsweise
  `PENDING INDEPENDENT REVIEW`.

Primärnachweise:

- [`GOVERNANCE.md`](../../GOVERNANCE.md)
- [`Entscheidungs- und Sign-off-Vorlage`](../governance/decision-signoff-template.md)
- [`ADR-Index`](../adr/README.md)
- [`RFC-Index`](../rfc/README.md)
- [R0-PR-Review-Checkliste](../../.github/R0_PR_REVIEW_CHECKLIST.md)

## Branch-Protection und Rulesets

Die lesende Branchabfrage am 2026-12-29 meldete für `main`
`protected: false`. Das ist ein belastbarer Teilergebnis für den klassischen
Branch-Protection-Indikator dieses API-Abrufs, kein Nachweis über Rulesets und
deren Regeln. Die Governance enthält deshalb eine manuelle Admin-Checkliste.
Bis zur Prüfung durch einen berechtigten Administrator bleiben Rulesets und
wirksame Schutzregeln als nicht vollständig verifiziert ausgewiesen.

## Abhängigkeiten und R0-/R1-Auswirkung

Der dokumentierte Prozess ist die Grundlage für die Issues #8 und #9. Der
technische Bootstrap aus #10 darf parallel vorbereitet werden, seine Freigabe
obliegt weiter dem menschlichen Maintainer. Der erfolgreiche PR, die CI oder
das Schließen von #7 lösen weder R1 noch ein Release aus.

## G0-05: Legacy-Herkunft, Rechte und Lizenz

Die [Legacy-Migrationsmatrix](../migration/LEGACY_MIGRATION_MATRIX.md) und der
[G0-05-Entscheidungsbogen](../migration/g0-05-maintainer-decision.md)
dokumentieren den Referenzstand des ursprünglichen LifeLedger-Commits,
Abhängigkeiten, Notices, technische Migrationsoptionen und getrennte
Freigabestatus. Der Legacy-Root beansprucht `AGPL-3.0-only`; Rechtekette,
vollständige Drittkomponenten-Inventur, qualifizierte Rechtsprüfung und
unabhängige Security-Prüfung sind nicht abgeschlossen.

G0-05 bleibt daher `PARTIAL` / `BLOCKED`. Kein Legacy-Kandidat ist in einen
produktiven Build- oder Releasepfad aufgenommen worden. Issue #9 kann die
Evidenz für seine spätere Projektlizenzentscheidung verwenden, erhält durch
dieses Inventar aber keine Lizenzfreigabe.

## G0-04: Projektlizenz und Verteilungsmodell

Die versionierte
[G0-04-Lizenz- und Verteilungsentscheidungsvorlage](../governance/g0-04-license-decision.md)
übernimmt die Produktmanager-Präferenz mit Status `PROPOSED`: vorzugsweise
`AGPL-3.0-only` für den Core, `Apache-2.0` für ein unabhängig entwickeltes SDK
und eigene kompatible Lizenzen für Community-Plugins.

Die Vorlage dokumentiert Lizenzalternativen, Zielverteilungen, Plugin- und
SDK-Abgrenzung, offene G0-05-Nachweise, rechtliche Risiken und die gesonderte,
noch ausstehende Entscheidung zur qualifizierten Rechtsprüfung. Sie erstellt
keine Root-`LICENSE`, setzt keine projektweiten SPDX-Kennzeichnungen fest und
gibt keinen Legacy-Bestand frei.

G0-04 bleibt bis zu Daniels datiertem, standbezogenem Sign-off und allen für
den beschlossenen Umfang erforderlichen Nachweisen `BLOCKED`. Die technische
Umsetzung folgt danach in einer separaten kleinen PR.

R0 bleibt blockiert, bis alle Exit-Gates erfüllt und durch den menschlichen
Maintainer ausdrücklich freigegeben sind.

## Erforderlicher menschlicher Sign-off

- **Name / GitHub-Kennung:**
- **Datum:**
- **Geprüfter Commit / PR-Stand:**
- **Ergebnis:** <!-- PASS, BLOCKED oder PENDING MAINTAINER SIGN-OFF -->
- **Bewertung der Nachweise und Restrisiken:**
- **Dauerhafter Nachweis:**
