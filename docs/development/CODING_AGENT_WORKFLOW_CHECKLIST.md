# Coding-Agent-Workflow: Checkliste

> Diese Checkliste ist eine einmalige Konfigurations- und Abnahmehilfe für zusammenhängende Entwicklungsaufträge. Sie soll **nicht** als manuell zu unterschreibendes Formular pro Commit dienen. Status bei Prüfung des Repositorys verifizieren, nicht aus der Existenz dieser Datei ableiten.

## A. Einmalig für das Repository einrichten
- [ ] Copilot Cloud Agent für das Repository aktiviert und mit passenden Schreibrechten ausgestattet.
- [ ] `.github/copilot-instructions.md` und thematische `.github/instructions/*.instructions.md` committed und im verwendeten Copilot-Client wirksam.
- [ ] `GOVERNANCE.md`, R0/R1-Phasengrenzen, Issue #21 und Branch Protection bleiben verbindlich.
- [ ] Agent kann Rust-Toolchain, erforderliche Validatoren und Tests im gewählten Runner ausführen; falls nötig `.github/workflows/copilot-setup-steps.yml` einrichten.
- [ ] Actions-Berechtigungen und externe Netzwerkzugriffe auf das Notwendige beschränkt; keine produktiven Secrets/Testdaten im Agent-Workspace.
- [ ] CI trennt Dokumentations-/Mermaid-/Linkchecks von späteren Rust-/Desktop-/Mobile-Builds; nur relevante Jobs, außer bei Pflichtgates.
- [ ] Mermaid-Validierung und Markdown-Linkprüfung funktionieren für betroffene Dokumente.
- [ ] Dokumentationsnavigation für Einsteiger, Experten, Architektur, Sicherheit und Entwicklung ist im README auffindbar.
- [ ] PR-Vorlage oder Agentenbericht enthält Nutzerergebnis, Dokumentation/Grafiken, tatsächlich ausgeführte Tests, Risiken und offene Blocker.
- [ ] Eindeutige menschliche Merge-/Release-/Security-Verantwortung festgelegt; Copilot ersetzt keine unabhängige Prüfung.

## B. Einmal pro größerem Feature oder Meilenstein (vom Agenten selbstständig)
- [ ] Nutzerziel und vollständige End-to-End-Nutzerreise aus Auftrag und Roadmap abgeleitet.
- [ ] Relevante Architektur, ADRs, Bedrohungsmodell und Modulgrenzen geprüft.
- [ ] Angemessener zusammenhängender Lieferumfang mit Akzeptanzkriterien definiert, ohne künstliche Mini-PRs.
- [ ] Reversible technische Detailentscheidungen eigenständig getroffen und dokumentiert.
- [ ] Implementierung einschließlich Fehlerbehandlung, Recovery und Berechtigungen integriert.
- [ ] Relevante funktionale, negative, Security-, Offline- und Accessibility-Tests ausgeführt.
- [ ] Anfängeranleitung: Zweck, Voraussetzungen, Schrittfolge, Datenschutz, Fehler und Rückweg.
- [ ] Expertenreferenz: APIs, Datenflüsse, Trust Boundaries, technische Grenzen und Testnachweise.
- [ ] Passende Mermaid-Diagramme und, bei realer UI, geeignete Screenshots mit synthetischen Daten ergänzt.
- [ ] Dokumentation, Grafiken, Beispiele und Code stimmen überein; Links/Diagramme geprüft.
- [ ] PR beschreibt nutzbares Ergebnis, tatsächliche Prüfungen, bekannte Risiken und etwaige Blocker.

## C. Nur bei echter Eskalation
- [ ] Wesentliche neue Architekturentscheidung benötigt eine ADR und menschliche Maintainer-Entscheidung.
- [ ] Lizenz-/Rechtsfrage, echte personenbezogene Daten oder produktive Verarbeitung benötigt einschlägige Freigabe.
- [ ] Sicherheits-/Release-Gate erfordert gegebenenfalls unabhängige Prüfung; `PENDING INDEPENDENT REVIEW` statt erfundener Freigabe.
- [ ] Agent hat sichere unabhängige Arbeit abgeschlossen und stellt nur eine gebündelte, konkrete Entscheidungsfrage.

## D. Fertig, wenn
Ein nutzbarer End-to-End-Abschnitt vorliegt, relevante Tests und beide Dokumentationsebenen vorhanden sind und der PR ehrlich über verbleibende Grenzen berichtet. **Ein grüner Build allein reicht nicht; eine zusätzliche menschliche Zwischenabnahme pro Teilaufgabe ist aber ebenfalls nicht erforderlich.**
