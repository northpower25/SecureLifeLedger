# R0-PR-Review- und Freigabecheckliste

Diese Checkliste unterstützt menschliche Reviews; sie ersetzt weder den
Sign-off noch die Governance in [`GOVERNANCE.md`](../GOVERNANCE.md).
Copilot kann Nachweise vorbereiten, aber keine Kästchen als menschliche
Freigabe unterzeichnen.

## Umfang und Evidenz

- [ ] Ziel, Issue, Umfang und Nicht-Ziele sind eindeutig.
- [ ] R0-Fundament wird nicht als implementiertes Produkt dargestellt.
- [ ] Entscheidungsrelevante Alternativen, Abhängigkeiten und Risiken sind
      im zugehörigen RFC, ADR, Issue oder PR nachvollziehbar.
- [ ] Ausgeführte Tests und manuelle Prüfungen nennen konkrete Ergebnisse.
- [ ] Fehlende oder fehlerhafte Checks werden nicht als bestanden behandelt.

## Governance und Unabhängigkeit

- [ ] Copilot wurde nur als Vorschlags-, Analyse- und Prüfinstanz geführt.
- [ ] Erforderliche menschliche Entscheidung und Sign-off sind dauerhaft
      verlinkt.
- [ ] Entwicklungsfreigabe wurde nicht als Sicherheits-, Lizenz- oder
      Produktivfreigabe bezeichnet.
- [ ] Benötigte unabhängige Reviews sind vorhanden oder als `BLOCKED` bzw.
      `PENDING INDEPENDENT REVIEW` dokumentiert.
- [ ] Interessenkonflikte, Widerruf und offene Rückfragen wurden geprüft.

## R0-Risiken

- [ ] Keine Produktionslogik für Kryptografie, Nostr/Marmot,
      Authentifizierung, Storage oder Anwendungsmodule wurde unbelegt ergänzt.
- [ ] Rechte-, Lizenz-, Datenschutz- und Sicherheitsfragen sind sichtbar.
- [ ] Branch-Protection und Rulesets wurden nur mit nachgewiesenem Stand
      beschrieben; unbelegte Konfiguration wurde nicht behauptet.
- [ ] Der PR startet R1 oder ein Release weder ausdrücklich noch implizit.

## Menschlicher Reviewnachweis

- **Reviewer / Maintainer:**
- **Datum:**
- **Geprüfter Commit / PR-Stand:**
- **Entscheidung:** <!-- Freigabe für Entwicklung, blockiert oder Änderungen nötig -->
- **Akzeptierte Restrisiken:**
- **Offene Blocker:**
- **Dauerhafter Nachweis:**
