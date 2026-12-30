# Priorisierter Issue-Backlog (R0/R1)

<<<<<<< HEAD
Die bestätigten, tatsächlich angelegten R0-Blocker stehen mit GitHub-Nummern,
Abhängigkeiten und Abarbeitungsreihenfolge in
[`R0_BLOCKER_BACKLOG.md`](R0_BLOCKER_BACKLOG.md). Die nachfolgenden Einträge
sind weiterhin allgemeine Vorschläge und keine vollständige Issue-Liste.
=======
Der historische Arbeitsvorschlag unten ist keine Aussage über den aktuellen
Issue-Status. Die neue Abschlussbewertung, tatsächlich wiederverwendeten
Issues, offenen Blockern sowie `CREATED`- und `NOT_CREATED`-Entwürfen sind verbindlich
in [`R0_BLOCKER_BACKLOG.md`](R0_BLOCKER_BACKLOG.md) und
[`R0_ISSUE_DRAFTS.md`](R0_ISSUE_DRAFTS.md) verlinkt.
>>>>>>> refs/remotes/origin/main

Die folgenden Einträge sind konkrete Vorschläge für GitHub-Issues, keine
bereits angelegten Issues. **P0** blockiert das jeweilige Phasen-Exit-Gate;
**P1** ist für den Phasenabschluss erforderlich; **P2** ist nachgelagert.
Labels sind Vorschläge und müssen vor Verwendung im Repository vorhanden sein.

## R0 – Legacy-Audit, Governance, Architektur und Bootstrap

### P0 — Legacy-Bestand und Herkunft vollständig inventarisieren

- **Labels:** `R0`, `legacy`, `audit`
- **Beschreibung:** Alle verfügbaren Legacy-Repositories, Archive und
  übernommenen Artefakte erfassen. Je Bestand Quelle, Revision/Datum,
  Verantwortlichkeit, Lizenz-/Urheberhinweise, bekannte Abhängigkeiten,
  Tests, Datenformate und offene Rechte- oder Sicherheitsfragen dokumentieren.
  Unbekannte Angaben als ungeklärt markieren; bis zur Prüfung nichts als
  freigegeben oder übernehmbar behandeln.
- **Akzeptanz:** Inventar ist versioniert, jeder bekannte Bestand hat eine
  Herkunftsangabe und einen Prüfstatus, offene Lizenz-/Rechtefragen sind
  einzeln benannt, und Maintainer haben Übernahme, Quarantäne oder Ausschluss
  für jeden Bestand entschieden.

### P0 — R0-Governance und Architekturentscheidungen festhalten

- **Labels:** `R0`, `governance`, `architecture`
- **Beschreibung:** Zuständigkeiten und Entscheidungsweg, Sicherheits- und
  Beitragsverfahren sowie Architekturziele und Grenzen nachvollziehbar
  dokumentieren. Annahmen von bestätigten Entscheidungen trennen und
  Wechselwirkungen mit Legacy-Übernahme festhalten.
- **Akzeptanz:** Governance und Architekturentscheidungen sind im Repository
  auffindbar, benennen Alternativen und offene Fragen, enthalten keine
  unbelegten Produkt- oder Rechtszusagen und sind von Maintainerseite
  bestätigt.

### P1 — Repository-Bootstrap und Basisprüfungen reproduzierbar machen

- **Labels:** `R0`, `bootstrap`, `build`
- **Beschreibung:** Entwicklungsumgebung, nötige Werkzeuge und Versionen sowie
  den minimalen lokalen und automatisierten Prüfablauf festlegen. Nur Checks
  aufnehmen, die tatsächlich eingerichtet sind und aussagekräftige Ergebnisse
  liefern; keine Produktfunktionen oder Windows-Anwendung vorziehen.
- **Akzeptanz:** Eine Person kann einem sauberen Checkout folgen und den
  dokumentierten Bootstrap sowie die Basisprüfungen erfolgreich ausführen;
  Voraussetzungen, erwartete Ergebnisse und Grenzen sind dokumentiert.

### P1 — Lizenzstatus und Legacy-Übernahmeentscheidung klären

- **Labels:** `R0`, `licensing`, `legacy`
- **Beschreibung:** Lizenz- und Rechtehinweise aller Kandidaten des
  Legacy-Audits prüfen und den Projekt-Lizenzentscheid anhand von
  `docs/architecture/licensing.md` vorbereiten. Apache-2.0, MPL-2.0 und
  AGPL-3.0 nicht pauschal als austauschbar oder für Plugins/Legacy
  automatisch anwendbar behandeln. Bis zu einer Entscheidung keine
  LICENSE-Datei und keine festgelegten SPDX-Metadaten ergänzen.
- **Akzeptanz:** Für jeden übernommenen oder ausgeschlossenen Bestand sind
  Rechte-/Lizenzstatus und Begründung dokumentiert; Maintainer-Beschluss zur
  Projektlizenz ist explizit. Nicht geklärte Bestände bleiben isoliert oder
  ausgeschlossen.

## R1 – Legacy-Isolation, Regressionstest-Harness und Windows-Skeleton

### P0 — Freigegebenen Legacy-Code isolieren

- **Labels:** `R1`, `legacy`, `isolation`
- **Beschreibung:** Nur die in R0 ausdrücklich freigegebenen
  Legacy-Bestandteile in einen klar abgegrenzten Bereich übernehmen. Ihre
  Herkunft, Lizenzhinweise und bekannte Einschränkungen erhalten; neue
  Anwendungskomponenten dürfen keine unbeabsichtigten Abhängigkeiten auf
  Legacy-Code erhalten. Nicht freigegebene oder ungeklärte Teile bleiben
  außerhalb des Build- und Laufzeitpfads.
- **Akzeptanz:** Isolationsgrenze und Abhängigkeitsrichtung sind dokumentiert
  und per Build-/Abhängigkeitsprüfung nachvollziehbar; Herkunftshinweise sind
  erhalten; nicht freigegebene Inhalte sind nicht eingebunden.

### P0 — Reproduzierbares Legacy-Regressionstest-Harness erstellen

- **Labels:** `R1`, `tests`, `legacy`
- **Beschreibung:** Für R0-inventarisierte und zur Prüfung freigegebene
  Altverhalten ein automatisierbares Harness aufsetzen. Repräsentative
  Eingaben, erwartete Ausgaben bzw. Invarianten und bekannte Lücken
  dokumentieren. Tests dürfen keine echten personenbezogenen Daten oder
  Geheimnisse enthalten.
- **Akzeptanz:** Harness ist mit dem dokumentierten Bootstrap ausführbar,
  meldet absichtliche Abweichungen fehlschlagend und liefert reproduzierbare
  Baselines; Umfang, Testdatenherkunft und nicht abgedeckte Verhaltensfälle
  sind nachvollziehbar dokumentiert.

### P1 — Windows-Anwendungsskeleton baubar und startbar bereitstellen

- **Labels:** `R1`, `windows`, `bootstrap`
- **Beschreibung:** Ein minimales Windows-Skeleton auf Grundlage der in R0
  bestätigten Architektur und Toolchain anlegen. Ziel ist ein baubares und
  startbares Anwendungsskelett ohne Dokumententresor, Synchronisation,
  Plugins oder sonstige vorgetäuschte Produktfunktionen.
- **Akzeptanz:** Frischer Checkout baut das Skeleton gemäß dokumentierter
  Windows-Toolchain; Anwendung startet auf der festgelegten Windows-Testbasis;
  Build- und Startprüfung sind automatisiert oder reproduzierbar dokumentiert.
  Unterstützte Windows-Versionen und verbleibende Einschränkungen sind
  ausdrücklich benannt.

### P1 — R1-Gates für Isolation, Tests und Windows-Build verknüpfen

- **Labels:** `R1`, `ci`, `quality`
- **Beschreibung:** Die freigegebenen Legacy-Isolationsprüfungen,
  Regressionstests und Windows-Skeleton-Build-/Startprüfungen in einen
  nachvollziehbaren Validierungsablauf integrieren. Pflichtstatus nur für
  tatsächlich eingerichtete Checks konfigurieren.
- **Akzeptanz:** Ein dokumentierter Lauf zeigt getrennte, verständliche
  Ergebnisse für Isolation, Regressionstests und Windows-Build; absichtlich
  fehlschlagende Prüfungen blockieren korrekt; Check-Namen und Grenzen sind
  dokumentiert.
