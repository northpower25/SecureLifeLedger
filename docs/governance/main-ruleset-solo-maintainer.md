# `main`-Ruleset für den Solo-Maintainer

## Zweck und aktueller Stand

Dieses vorbereitete Ruleset soll `main` im aktuellen Modell mit einem
menschlichen Maintainer und GitHub Copilot als KI-Entwicklungsagent schützen.
Es fordert keinen zweiten menschlichen Reviewer und ist noch nicht aktiv.

Am 2026-12-30 war `main protected: false`; es gab kein Repository-Ruleset.
Die aktive GitHub-App konnte Regeln lesen, aber das Erstellen nicht
administrativ durchführen (`403 Resource not accessible by integration`).
Der Benutzer `northpower25` besitzt am Repository Admin-Rechte. G0-03 und
Issue #22 bleiben bis zur manuellen Einrichtung und Verifikation `BLOCKED`.

## Einmalige Einrichtung im GitHub-Web-UI

1. Repository **Settings** → **Rules** → **Rulesets** öffnen.
2. **New ruleset** → **New branch ruleset** auswählen.
3. Name: `main - solo maintainer R0/R1`.
4. Enforcement: **Active**.
5. Target branches:
   - Include by pattern: `main`;
   - Exclude: leer.
6. Branch rules:
   - **Require a pull request before merging:** einschalten.
   - **Required approvals:** `0`.
   - **Require review from Code Owners:** aus.
   - **Dismiss stale approvals when new commits are pushed:** aus.
   - **Require approval of the most recent reviewable push:** aus.
   - **Require conversation resolution before merging:** ein.
   - **Require status checks to pass:** einschalten.
   - **Require branches to be up to date before merging:** einschalten.
   - Required checks exakt hinzufügen:
     - `validate`
     - `gitleaks`
     - `dependency-review`
   - **Block force pushes:** einschalten.
   - **Restrict deletions:** einschalten.
7. Bypass list:
   - keine Benutzer-, Team-, App- oder Administratorsonderausnahme eintragen;
   - insbesondere Copilot nicht als Bypass konfigurieren.
8. Ruleset mit **Create** bzw. **Save** aktivieren.

## Warum nur diese drei Status-Checks?

`validate`, `gitleaks` und `dependency-review` starten für jeden Pull Request.
Die Legacy-Regression ist absichtlich path-bedingt und würde auf PRs ohne
Toolchain-/Legacy-Dateien keinen passenden Check erzeugen. Sie bleibt für
Änderungen an

- `toolchain.json`,
- `scripts/legacy_bootstrap.py`,
- `scripts/preflight.py`,
- `.github/workflows/legacy-regression.yml`,
- `docs/testing/LEGACY_TEST_ENVIRONMENT.md`

erforderlich und wird in diesen PRs als eigener Nachweis geprüft. Sie darf
nicht durch einen unverschlüsselten SQLite- oder ungeprüften DLL-Fallback
ersetzt werden.

## Verifikation nach der Einrichtung

Ein berechtigter Administrator dokumentiert:

```bash
gh api repos/northpower25/SecureLifeLedger/rulesets
gh api repos/northpower25/SecureLifeLedger/rulesets/<RULESET_ID>
gh api repos/northpower25/SecureLifeLedger/branches/main \
  --jq '{name,protected,commit:.commit.sha}'
```

Der Detailabruf muss zeigen:

- `enforcement: active`;
- Ziel `main`;
- Pull-Request-Regel mit `required_approving_review_count: 0`;
- Required Checks `validate`, `gitleaks`, `dependency-review`;
- `strict_required_status_checks_policy: true`;
- `non_fast_forward`;
- `deletion`;
- `bypass_actors: []`.

Zusätzlich muss auf einem realen PR die Mergebox dieselben erfolgreichen
Pflichtchecks anzeigen. Bis die API-Details und ein praktischer PR-Nachweis
vorliegen, bleibt G0-03 `BLOCKED`; ein grüner PR alleine beweist noch keine
Regelwirksamkeit.

## Kompensations- und Restrisikogrenze

Die Konfiguration verlangt keinen zweiten menschlichen Reviewer. Daniel
bleibt alleinige menschliche Freigaberolle; Copilot liefert Analyse, Tests und
technische Review-Evidenz, besitzt aber keine Freigabeautorität. Keine
Bypass-Ausnahme, force-push- oder delete-Ausnahme und keine direkte Umgehung
der PR-Pflicht ist für normale Entwicklung vorgesehen.
