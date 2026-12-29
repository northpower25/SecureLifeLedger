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
[G0-04-Lizenz- und Verteilungsentscheidung](../governance/g0-04-license-decision.md)
hält den bedingten Maintainer-Beschluss fest: `AGPL-3.0-only` als
Produktstrategie für den eigenen Core, `Apache-2.0` als bevorzugte spätere
Lizenz für ein unabhängig entwickeltes SDK und eigene kompatible Lizenzen für
Community-Plugins.

Der Beschluss dokumentiert Lizenzalternativen, Zielverteilungen, Plugin- und
SDK-Abgrenzung sowie offene G0-05-Nachweise. Die qualifizierte Rechtsprüfung
ist als `REQUIRED – PENDING` beschlossen. Es gibt keine Root-`LICENSE`, keine
festgelegten projektweiten SPDX-Kennzeichnungen und keine Freigabe von
Legacy-Bestand.

Die endgültige Lizenzfreigabe ist `NOT APPROVED`. G0-04 bleibt bis zum Abschluss
der qualifizierten Rechtsprüfung, zur Erfüllung aller Bedingungen und zu einem
erneuten Maintainer-Sign-off `BLOCKED`. Die technische Umsetzung folgt danach
in einer separaten kleinen PR.

R0 bleibt blockiert, bis alle Exit-Gates erfüllt und durch den menschlichen
Maintainer ausdrücklich freigegeben sind.

## G0-08: Reproduzierbarer Bootstrap und Legacy-Testumgebung

**Technischer Zwischenstand:** `READY FOR MAINTAINER REVIEW` ist nur nach
nachgewiesenen erfolgreichen Linux- und Windows-CI-Läufen des konkreten
PR-Stands zulässig. Bis dahin bleibt der technische Gate-Status
`BLOCKED – WINDOWS/CI EVIDENCE PENDING`.

Der neue R0-Pfad pinnt Node, npm, Python und Rust, führt `npm ci`, negative
Bootstrap-Tests, Mermaid- und Repository-Prüfungen sowie Cargo-Metadaten aus.
Der Legacy-Pfad lädt ausschließlich den festgelegten Referenzcommit, prüft den
Quellarchiv-Hash, baut in einer lokalen venv und führt die priorisierten Tests
aus. Ein Import reicht nicht: Version, OpenSSL-Provider, Native-Binding-Hash
und ein tatsächlich verschlüsselter Datei-Roundtrip werden geprüft.

Nachweise und Grenzen:

- [Bootstrap-Anleitung](../development/BOOTSTRAP.md)
- [Toolchain-Pins](../development/TOOLCHAIN.md)
- [isolierte Legacy-Testumgebung](../testing/LEGACY_TEST_ENVIRONMENT.md)
- [R1-Übergang](R1_EXECUTION_PLAN.md)

Die historischen 90 bzw. 323 erfolgreichen Tests sind keine aktuelle Aussage
über diesen neuen Testumfang. Skips, Hardwaregrenzen und alle Fehlschläge
müssen aus den JUnit-CI-Artefakten übernommen werden. Windows Hello und
hardwaregebundene Passkeys bleiben manuell `NOT_RUN`.

Der lokale Linux-Clean-Run vom 2026-12-29 bestand mit Node 22.13.0, npm 10.9.2,
Python 3.12.3 und Rust 1.100.1. Elf negative Bootstrap-Tests, zwölf
Mermaid-Validator-Tests und 19 Diagramme in 47 Markdown-Dateien bestanden;
`package-lock.json` blieb bei Wiederholung unverändert. Der leere Cargo-
Workspace lieferte gültige Metadaten.

Der isolierte Linux-Legacy-Lauf erreichte **90 PASS, 0 FAIL, 1 SKIP** in
177,893 Sekunden. Der einzige Skip ist der Windows-DPAPI-Test
`test_identity_state_uses_windows_user_protection`. SQLCipher 4.17.0,
`sqlcipher3 0.6.3` und OpenSSL 3.0.13 bestanden den Binding-, Provider-,
Inventar- und Datei-Verschlüsselungsnachweis. PEP 668 trat nicht auf, da alle
Python-Installation in der lokalen venv stattfand.

Die PR-Workflows
[`52610287615`](https://github.com/northpower25/SecureLifeLedger/actions/runs/52610287615),
[`52610287173`](https://github.com/northpower25/SecureLifeLedger/actions/runs/52610287173)
und
[`52610287279`](https://github.com/northpower25/SecureLifeLedger/actions/runs/52610287279)
endeten für Commit `c40b232` ohne gestartete Jobs mit `action_required`.
Das ist ausstehende Maintainer-Freigabe und weder PASS noch FAIL. Windows-CI
und aktuelle PR-CI bleiben daher als Folgeschritt offen.

G0-08 darf auf `PASS` nur durch Daniels Sign-off gesetzt werden. Bestandene
CI, Copilot-Prüfungen oder dieser Bericht sind weder Gate-, Sicherheits- noch
Lizenzfreigabe.

## Erforderlicher menschlicher Sign-off

- **Name / GitHub-Kennung:**
- **Datum:**
- **Geprüfter Commit / PR-Stand:**
- **Ergebnis:** <!-- PASS, BLOCKED oder PENDING MAINTAINER SIGN-OFF -->
- **Bewertung der Nachweise und Restrisiken:**
- **Dauerhafter Nachweis:**
