# G0-05: Maintainer-Entscheidungsbogen

## Zweck und Grenzen

Dieser Bogen bereitet die Entscheidung von Daniel vor. Copilot darf ihn nicht
für Daniel ausfüllen. Ein Verweis auf CI oder diese Analyse ist keine
menschliche, Rechts- oder Security-Freigabe.

Prüfgrundlage:

- [`LEGACY_MIGRATION_MATRIX.md`](LEGACY_MIGRATION_MATRIX.md)
- [`legacy-inventory.md`](legacy-inventory.md)
- [`legacy-dependency-sbom-report.md`](legacy-dependency-sbom-report.md)
- [`reuse-matrix.md`](reuse-matrix.md)
- [`open-questions.md`](open-questions.md)
- [`legal-review-dossier.md`](legal-review-dossier.md)
- Legacy-Commit
  [`5b703d54cab68a9f6ce818089e83441fe1c48a2e`](https://github.com/northpower25/LifeLedger/commit/5b703d54cab68a9f6ce818089e83441fe1c48a2e)

## Festgestellter Vorläufigstand

- Legacy-Root beansprucht `AGPL-3.0-only`.
- Contributor-/Rechtekette und vollständige Drittkomponenten-Notices sind
  nicht abschließend belegt.
- Die technische Empfehlung priorisiert `REFACTOR`/`ADAPT`; kein Kandidat ist
  rechte- oder security-seitig freigegeben.
- Issue #8 nennt 90 bestandene und einen übersprungenen Legacy-Test, während der
  versionierte Bericht am Referenzcommit `323 passed, 5 skipped, 0 failed`
  meldet. Diese abweichende Evidenz ist vor der Entscheidung zu klären und ist keine
  vollständige Sicherheitsprüfung.
- ADR 0013 trennt R0-/R1-Isolation von späterer Legacy-Migration. Das Root-
  `LICENSE` dieses Repositories gilt für eigenentwickelten Inhalt und ist keine
  Umlizenzierung des Legacy- oder Drittanbieterbestands.

## Entscheidungen, die Daniel treffen muss

ADR 0013 definiert den zulässigen R0-/R1-Scope: isolierte Regression mit
synthetischen Daten ist für eine spätere R1-Freigabe vorbereitet; produktive
Legacy-Übernahme oder öffentliche Distribution bleibt ohne qualifizierte
Prüfung blockiert. ADR 0013 erteilt selbst weder R0- noch R1-Freigabe. Die
folgenden Felder 2–10 bleiben für jede spätere Kandidaten- beziehungsweise
Distributionsentscheidung verbindlich.

| Nr. | Entscheidung | Mögliche Antwort / Nachweis |
| --- | --- | --- |
| 1 | Wird die Inventur als fachlich ausreichend für die weitere **Prüfung** anerkannt? | `PASS` für Inventur, `BLOCKED` oder `ÄNDERUNGEN ERFORDERLICH` |
| 2 | Welche identifizierten Komponenten dürfen überhaupt in eine spätere, isolierte Migrationsarbeit übergehen? | Kandidatenliste; Default: keine |
| 3 | Bleibt eine Komponente dauerhaft oder vorerst unter Quarantäne? | Kandidat, Grund und Wiederprüfung |
| 4 | Welche qualifizierte Rechts-/Lizenzprüfung wird für welche Verteilungsmodelle beauftragt? | Person/Stelle, Umfang, Unabhängigkeit, Nachweis |
| 5 | Welche unabhängige Security-Prüfung wird für kryptografische, Auth-, Nostr-/Marmot-, native und Recovery-Pfade benötigt? | Person/Stelle, Scope, Nachweis |
| 6 | Welche fehlenden Contributor-/Rechteunterlagen müssen vor jeder Übernahme beschafft werden? | Unterlagen, Quelle, Verantwortlicher |
| 7 | Welche Zielverteilungen sollen Issue #9 zugrunde legen? | Windows, Mobile, Browser, NAS/Docker, Cloud/Relay, Plugins |
| 8 | Ist G0-05 im Ergebnis `PARTIAL`, `BLOCKED` oder nach vollständiger Prüfung `PASS`? | Ergebnis und geprüfter Commit/PR |
| 9 | Welche Komponenten und Distributionen sind nach qualifiziertem Rechtsbefund konkret freigegeben, bedingt freigegeben, quarantänisiert oder ausgeschlossen? | Je Kandidat: Status, Bedingungen, Source-/Notice-Pflichten, geprüfter Artefaktstand |
| 10 | Welche Copyright-, Notice-, Source-, Patent- und Contributor-Fragen wurden beantwortet, und welche bleiben blockierend? | Referenz auf Prüferbericht und betroffene Komponenten |

## Ergebnis des menschlichen Maintainers

- **Name / GitHub-Kennung:**
- **Datum und Zeitzone:**
- **Geprüfter PR-/Commit-Stand:**
- **Inventurentscheidung:** <!-- PASS, BLOCKED oder ÄNDERUNGEN ERFORDERLICH -->
- **G0-05-Ergebnis:** <!-- PARTIAL, BLOCKED oder PASS -->
- **Freigegebene Kandidaten:** <!-- oder "keine" -->
- **Quarantänisierte Kandidaten:**
- **Akzeptierte Restrisiken nur für den Entwicklungsumfang:**
- **Nicht akzeptierte / blockierende Risiken:**
- **Benötigte unabhängige Rechtsprüfung und Nachweis:**
- **Benötigte unabhängige Security-Prüfung und Nachweis:**
- **Bedingungen für spätere Migration:**
- **Qualifizierte Rechtsprüfung:** <!-- Prüfstelle, Unabhängigkeit, Datum, Scope -->
- **Freigegebene Distributionen:** <!-- einzeln; Default: keine -->
- **Bedingt freigegebene Kandidaten und Bedingungen:**
- **Quarantänisierte oder ausgeschlossene Kandidaten mit Grund:**
- **Erforderliche Copyright-, Notice-, Source- und Patentmaßnahmen:**
- **Bezug zum aktuellen Issue #21; historische Issues #8/#9:**
- **Dauerhafter Entscheidungsnachweis:**

## Mindestvalidierung vor `PASS`

- [ ] Rechte-/Lizenzprüfung qualifiziert abgeschlossen.
- [ ] Contributor-/Rechtekette und relevante Notices nachvollziehbar belegt.
- [ ] Source- und Artifact-SBOM gegen konkrete Builds geprüft.
- [ ] Windows-, Mobile-, NAS-/Docker-, SDK-/Plugin- und Hosting-Scope einzeln
      bewertet und entschieden.
- [ ] Jede Freigabe nennt Kandidat, Version/Commit, Artifact, Bedingungen und
      Ausschlüsse.
- [ ] Alle sicherheitskritischen Kandidaten unabhängig geprüft, soweit für Scope
      erforderlich.
- [ ] Kein ungeprüfter Legacy-Code in produktiven Build-/Releasepfaden.
- [ ] Maintainer-Entscheidung dauerhaft und auf konkreten Stand referenzierbar.

Die qualifizierte Rechtsprüfung aus
[Issue #21](https://github.com/northpower25/SecureLifeLedger/issues/21) bleibt
verpflichtend. Bis zu den Nachweisen bleibt G0-05 `PARTIAL` beziehungsweise
`BLOCKED`; der Bogen liefert Evidenz für die einzige R0-Phasenentscheidung und
keine zusätzliche Einzelunterschrift.
