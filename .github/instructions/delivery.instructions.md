---
applyTo: "**"
---
# Durchgängige Entwicklung statt Mini-Aufträge
Ein klarer Feature-/Meilensteinauftrag umfasst Planung, Umsetzung, Integration, Tests, Dokumentation und einen zusammenhängenden PR. Der Agent plant intern und arbeitet weiter, solange kein echter Governance-/Security-/Rechtsblocker besteht.

1. Repository-Stand und Scope prüfen; Nutzerergebnis und überprüfbare Akzeptanzkriterien festlegen.
2. Bestehende Verträge verwenden, Routineentscheidungen selbst treffen; keine zusätzlichen RFCs für Kleinigkeiten.
3. Nutzbaren vertikalen Funktionsumfang implementieren, nicht nur Gerüste.
4. Positive, negative, Integrations-, Offline- und UX-Tests nach tatsächlichem Risiko ausführen.
5. Anfängeranleitung, Expertenreferenz und erforderliche Diagramme/Screenshots im selben PR erstellen.
6. Nur relevante Builds und CI ausführen; verpflichtende Gates nicht deaktivieren.
7. PR mit Ergebnissen, Risiken, Testevidenz, Dokumentationslinks und verbleibenden Aufgaben abschließen.

Nicht nach jedem Teilschritt um Freigabe bitten. Wenn eine menschliche Entscheidung wirklich nötig ist, nicht blockierte Arbeit fertigstellen und eine einzige konkrete Frage mit Empfehlung formulieren. Kein eigenständiges Merge, keine Gate- oder Risikoakzeptanz.
