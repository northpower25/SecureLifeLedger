# Vorlage für RFC-/ADR-, Phasen- und Releaseentscheidungen

Diese Vorlage wird kopiert und in das zugehörige RFC bzw. die ADR übernommen.
Platzhalter werden durch nachweisbare Angaben ersetzt. Normale Dokumentations-
oder Entwicklungs-PRs verwenden diese Vorlage nicht. `Accepted` darf erst nach
der unten aufgeführten menschlichen Entscheidung gesetzt werden.

## Metadaten

- **Typ und Nummer:** <!-- RFC oder ADR; eindeutige Identität -->
- **Titel:**
- **Status:** <!-- Draft, Proposed, In Review, Accepted, Rejected, Superseded oder Withdrawn -->
- **Freigabe- / Umsetzungsstatus:** <!-- zulässig, BLOCKED oder PENDING INDEPENDENT REVIEW -->
- **Gate-Status:** <!-- getrennt nach PASS, PARTIAL oder BLOCKED; nur falls ein Gate betroffen ist -->
- **Erstellt am:**
- **Autor oder vorschlagende Rolle:**
- **Entscheidungsinhaber:** Menschlicher Produktmanager / Maintainer
- **Verwandte Issues, PRs und Dokumente:**
- **Bei `Superseded`: abgelöste Entscheidung:**

## Entscheidungspunkt

### Problem und Umfang

<!-- Was wird entschieden, was nicht und welche Abhängigkeiten bestehen? -->

### Optionen

<!-- Realistische Alternativen einschließlich Nichtstun beziehungsweise Ablehnung. -->

### Technische Evidenz und Prüfung

<!-- Kommandos, Prüfergebnisse, Tests, Diagramme und konkrete Commit- oder PR-Stände. -->

### Risiken und Auswirkungen

<!-- Sicherheits-, Datenschutz-, Lizenz-, Migrations-, Betriebs- und Rückfallfolgen. -->

### Benötigte unabhängige Prüfung

- **Erforderlich:** <!-- ja/nein, mit Begründung -->
- **Prüfgegenstand:**
- **Benannte unabhängige Person oder Stelle:**
- **Interessenkonflikte und Unabhängigkeit:**
- **Ergebnis und Nachweis:**
- **Wenn ausstehend:** `BLOCKED` oder `PENDING INDEPENDENT REVIEW`

## Entscheidung des menschlichen Maintainers

- **Ergebnis:** <!-- Accepted, Rejected oder Superseded -->
- **Begründung:**
- **Akzeptierte Restrisiken im Entwicklungsumfang:**
- **Nicht akzeptierte oder blockierende Risiken:**
- **Bedingungen für Umsetzung oder Freigabe:**
- **Gültiger Repositorystand oder Commit:**

## Menschliche Entscheidung

- **Name / GitHub-Kennung:**
- **Datum (UTC oder Datum mit Zeitzone):**
- **Bestätigung:** Ich habe den oben benannten Stand, die Evidenz, Risiken und
  den tatsächlich erforderlichen unabhängigen Reviewumfang geprüft. Die
  Entscheidung wird als oben angegeben verbindlich.
- **Entscheidungsform:** <!-- dauerhafter PR-Kommentar, Commit, Merge oder Freigabebeschluss -->
- **Dauerhafter Nachweis:**

Copilot oder ein anderer KI-Agent darf diesen Abschnitt nicht für den
<<<<<<< HEAD
menschlichen Maintainer ausfüllen. Für R0 und R1 wird jeweils genau eine
ausdrückliche Phasenentscheidung erfasst, nicht je Teilnachweis eine weitere
Unterschrift.
=======
menschlichen Maintainer ausfüllen oder unterzeichnen.

Eine bedingte Entscheidung ist kein automatisches Gate-`PASS`. Für R0-Gate-
Entscheidungen ist zusätzlich die
[`R0-Maintainer-Sign-off-Vorlage`](r0-maintainer-signoff-template.md) zu
verwenden.
>>>>>>> origin/main
