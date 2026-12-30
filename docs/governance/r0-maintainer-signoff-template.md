# Vorlage: R0-Maintainer-Sign-off

**Vorlagenversion:** `1.0`

Diese Vorlage wird für jedes R0-Gate kopiert und als dauerhafter, versionierter
Entscheidungsnachweis gespeichert oder durch einen dauerhaften, unveränderlich
verlinkten GitHub-Beschluss ersetzt. Platzhalter werden vom menschlichen
Maintainer ausgefüllt. Copilot darf die menschliche Entscheidung nicht
ersetzen, antizipieren oder unterzeichnen.

## Identität und Scope

- **Gate-ID:**
- **Gate-Titel:**
- **Geltungsbereich und Nicht-Ziele:**
- **Referenzcommit (vollständige SHA):**
- **Referenz-PR und Issue:**
- **Prüfdatum und Zeitzone:**

## Evidenz

- **Evidenzlinks:**
  - <!-- PRs, Issues, ADR/RFC, Berichte, Artefakte und Commit -->
- **Ausgeführte Tests und manuelle Prüfungen:**
  - <!-- Befehl oder Verfahren, konkreter Stand und Ergebnis -->
- **Nicht ausgeführte oder übersprungene Prüfungen:**
  - <!-- Grund, Auswirkung und notwendiger Folgeschritt -->
- **GitHub-Schutzregelbefund:**
  - <!-- ACTIVE_VERIFIED, RECOMMENDED_NOT_CONFIGURED, NOT_VERIFIABLE oder BLOCKED -->

## Blocker und Risiken

- **Offene Blocker:**
- **Risiko und Auswirkungen:**
- **Akzeptiertes Restrisiko im ausdrücklich genannten Scope:**
- **Nicht akzeptiertes Risiko:**
- **Folge bei neuem kritischem Befund oder Regression:**

## Unabhängige Prüfungen

| Prüfgegenstand | Erforderlich | Unabhängige Person/Stelle | Scope und Stand | Ergebnis/Nachweis |
| --- | --- | --- | --- | --- |
|  | Ja / Nein, mit Begründung |  |  |  |

Fehlt eine erforderliche Prüfung, lautet der Freigabe- oder Umsetzungsstatus
`BLOCKED` oder `PENDING INDEPENDENT REVIEW`. Copilot-Self-Checks, mehrere
KI-Durchläufe und bestandene CI ersetzen keinen menschlichen unabhängigen
Review.

## Entscheidung des menschlichen Maintainers

- **Entscheidung:** <!-- APPROVED, CONDITIONAL oder REJECTED -->
- **Begründung:**
- **Bedingungen, Frist und Nachweis für die Bedingungserfüllung:**
- **Separates Gate-Ergebnis:** <!-- PASS, PARTIAL oder BLOCKED -->
- **Begründung des Gate-Ergebnisses:**
- **R0-Gesamtwirkung:**

`CONDITIONAL` ist eine bedingte Maintainer-Entscheidung und keine automatische
Gate-Erfüllung. Das Gate kann nur separat als `PASS` bewertet werden, wenn
alle tatsächlich geforderten Nachweise für den benannten Stand erfüllt sind.
Falls Bedingungen noch ausstehen, bleibt das Gate `PARTIAL` oder `BLOCKED`.

## Menschlicher Sign-off

- **Entscheider:**
- **Funktion/Rolle:**
- **Datum und Zeitzone:**
- **Erklärung:** Ich habe den benannten Stand, die Evidenz, Risiken, offenen
  Blocker und den unabhängigen Prüfbedarf geprüft und treffe die oben
  dokumentierte Entscheidung.
- **Entscheidungsnachweis:**
  - <!-- signierter Commit, dokumentierter Review-Kommentar, Beschluss-Issue oder Release-Datensatz -->

## Änderungs- und Widerrufsnachweis

- **Abgelöste Version oder Entscheidung:**
- **Änderungsgrund:**
- **Nachfolge-/Widerrufsnachweis:**

Ältere Entscheidungen bleiben historisch nachvollziehbar. Ein Widerruf oder
eine neue akzeptierte Entscheidung setzt den bisherigen Archivstatus nach dem
Prozess in [`GOVERNANCE.md`](../../GOVERNANCE.md) neu; Dateien werden nicht
unauffindbar gelöscht oder stillschweigend überschrieben.

