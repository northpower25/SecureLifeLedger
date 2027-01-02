# SecureLifeLedger – zentrale Copilot-Anweisungen

## Repository-Wahrheit und Verbindlichkeit
- Dieses Repository enthält ein R0-Fundament und einen internen, nur mit
  synthetischen Daten verwendbaren Windows-M2-Entwicklungs-/Testhost. Es ist
  kein produktionsfreigegebenes oder verteilbares Produkt. Der dokumentierte Zustand
  und der reale Code sind maßgeblich, nicht die breite Zielvision.
- `GOVERNANCE.md` ist verbindlich. Prüfe vor jeder Arbeit einschlägige
  Dokumentation, Status von ADRs/RFCs, den tatsächlichen Code, Tests und
  aktuelle GitHub-Gates. `Accepted`, `Proposed` und geplante Architektur nicht
  verwechseln.
- Windows Desktop ist das erste Ziel. Local-first, ohne verpflichtende Cloud,
  gilt als Richtung. VitaFabric, LifeWeaver, Nostr/Marmot und Legacy-Code sind
  keine pauschal freigegebenen Implementierungsentscheidungen.

## Vollständige Lieferung
- Behandle einen klaren Produktmeilenstein als End-to-End-Auftrag:
  Akzeptanzkriterien, vertikaler Nutzwert, Integration, Fehlerpfade, positive
  und negative Tests, Laien-/Experten-Dokumentation, Grafiken, CI und ein
  zusammenhängender PR.
- Triff gewöhnliche technische, UI-, Test- und Refactoring-Entscheidungen
  reversibel selbst. Kein Gerüst, Platzhalter oder Mockup als vollständige
  Lieferung. Keine wiederholten Zwischenfreigaben und keine künstlichen
  Mini-PRs.
- Bei einem echten Governance-, Security-, Rechts- oder Administrationsblocker
  nicht blockierte Arbeit abschließen und eine gebündelte Frage mit Empfehlung
  und Konsequenzen stellen.

## Qualität und Sicherheit
- Sichere Defaults, Least Privilege, Default Deny, Datenminimierung und
  Fail-closed-Verhalten erzwingen. Keine eigene Kryptografie, echten Secrets
  oder personenbezogenen Testdaten; keine unbewiesenen Sicherheitsversprechen.
- Security, Privacy, UX und Dokumentation sind Teil derselben Lieferung.
  Deutsch ist Standardsprache; Übersetzbarkeit und WCAG 2.2 AA vorbereiten.
- Keine RFC-/ADR-Statusänderung zu `Accepted`, `Rejected` oder `Superseded`,
  keine Produktions-/Security-/Risiko-/Rechtsfreigabe und keinen menschlichen
  Review durch Copilot beanspruchen.

## Nachweise
- Nur tatsächlich ausgeführte Prüfungen berichten. Bei sicherheitsrelevantem
  Verhalten Negativ- und Missbrauchsfälle ergänzen. Zwingende GitHub-Checks
  nicht schwächen, umgehen oder durch lokale Teilergebnisse ersetzen.
- Dokumentation mit Code synchronisieren; interne Links und Mermaid prüfen.
  UI-Funktionen nur mit echten Screenshots synthetischer Daten belegen.
