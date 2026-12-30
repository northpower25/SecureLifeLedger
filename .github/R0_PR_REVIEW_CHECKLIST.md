<<<<<<< HEAD
# R0-PR-Review-Checkliste

Diese Checkliste ist für die unmittelbare Maintainer-Prüfung in GitHub
bestimmt. Abgehakte Punkte benötigen einen nachvollziehbaren Nachweis im PR,
in einem Issue, im Commit oder in einem CI-Lauf.

## A. Umfang und Änderungsdisziplin

- [ ] Die PR betrifft ausschließlich R0-Audit, Roadmap, Dokumentation,
      Testspezifikation und Issue-Tracking.
- [ ] Kein produktiver Kryptografie-, Nostr-, Authentifizierungs- oder
      Storage-Code wurde ungefragt geändert.
- [ ] Bestehende Copilot-Anweisungen und Sicherheitsvorgaben wurden erhalten.
- [ ] Keine unzusammenhängenden Änderungen wurden aufgenommen.

## B. Nachweise

- [ ] Jedes R0-Gate besitzt einen nachvollziehbaren Status.
- [ ] Jeder `PASS` verweist auf konkrete Evidenz.
- [ ] `PARTIAL` und `BLOCKED` sind nicht als erfüllt dargestellt.
- [ ] Historische Reviews werden nicht als aktueller Testnachweis verwendet.
- [ ] Fehlender Legacy-Zugriff wird transparent ausgewiesen.

## C. Legacy-Migration

- [ ] Nostr/Marmot ist vollständig im geplanten Auditumfang erfasst.
- [ ] Pairing, Unpairing, Re-Pairing, Revocation und Deletion sind berücksichtigt.
- [ ] Benutzername, Passkeys, Windows Hello und TOTP sind berücksichtigt.
- [ ] Quellen, Lizenzstatus und Commits sind nachgewiesen oder ausdrücklich
      ungeklärt.
- [ ] Keine Legacy-Komponente wurde ohne Freigabe übernommen oder ersetzt.

## D. Architektur und Sicherheit

- [ ] Nostr-Transport und LifeLedger-Identitätsautorität sind getrennt.
- [ ] Schlüsselhierarchie und Recovery sind nicht als beschlossen dargestellt,
      solange entsprechende ADRs fehlen.
- [ ] Lokale Offline-Fähigkeit bleibt verpflichtend.
- [ ] Security-Gates vor R3/R4 sind korrekt berücksichtigt.
- [ ] Keine nicht belegten Sicherheitsgarantien werden behauptet.

## E. Roadmap und Mermaid

- [ ] R0–R7 bleiben erhalten.
- [ ] Phasenabhängigkeiten und Exit-Gates sind konsistent.
- [ ] Die priorisierte Legacy-Wiederverwendung ist sichtbar.
- [ ] Mermaid-Diagramme sind verständlich und syntaktisch geprüft.
- [ ] Geplante Komponenten sind nicht als implementiert dargestellt.

## F. GitHub-Issues

- [ ] Jeder bestätigte offene R0-Blocker besitzt ein verknüpftes Issue.
- [ ] Es wurden keine doppelten Issues angelegt.
- [ ] Issues haben überprüfbare Akzeptanzkriterien.
- [ ] P0- und P1-Prioritäten sind begründet.
- [ ] Issues sind in einer nachvollziehbaren Bearbeitungsreihenfolge angeordnet.
- [ ] Tatsächlich erstellte Issues sind mit gültigen URLs verlinkt.
- [ ] Fehlende Berechtigungen oder nicht erstellte Issues sind offengelegt.

## G. CI und Freigabe

- [ ] Relevante CI-Prüfungen sind erfolgreich oder als blockiert dokumentiert.
- [ ] Keine GitHub-Actions-Sicherheitsregeln wurden abgeschwächt.
- [ ] Der PR-Diff wurde auf Secrets und personenbezogene Daten geprüft.
- [ ] Die Maintainer-Entscheidung ist noch offen, solange keine ausdrückliche
      Freigabe vorliegt.
- [ ] R1 wird nicht automatisch gestartet.
=======
# R0-PR-Review- und Freigabecheckliste

Diese Checkliste unterstützt menschliche Reviews; sie ersetzt die Governance
in [`GOVERNANCE.md`](../GOVERNANCE.md) nicht.
Copilot kann Nachweise vorbereiten, aber keine Kästchen als menschliche
Freigabe bestätigen.

## Umfang und Evidenz

- [ ] Ziel, Issue, Umfang und Nicht-Ziele sind eindeutig.
- [ ] R0-Fundament wird nicht als implementiertes Produkt dargestellt.
- [ ] Entscheidungsrelevante Alternativen, Abhängigkeiten und Risiken sind
      im zugehörigen RFC, ADR, Issue oder PR nachvollziehbar.
- [ ] Ausgeführte Tests und manuelle Prüfungen nennen konkrete Ergebnisse.
- [ ] Fehlende oder fehlerhafte Checks werden nicht als bestanden behandelt.

## Governance und Unabhängigkeit

- [ ] Copilot wurde nur als Vorschlags-, Analyse- und Prüfinstanz geführt.
- [ ] Bei normaler Entwicklung ist der menschliche PR-Merge die ausreichende
      Freigabe; bei wesentlicher Architektur ist ADR plus menschliche
      Entscheidung dauerhaft verlinkt.
- [ ] Entwicklungsfreigabe wurde nicht als Sicherheits-, Lizenz- oder
      Produktivfreigabe bezeichnet.
- [ ] Nur an einschlägigen Sicherheits-, Release- oder Rechts-Gates benötigte
      unabhängige Reviews sind vorhanden oder als `BLOCKED` bzw.
      `PENDING INDEPENDENT REVIEW` dokumentiert.
- [ ] Interessenkonflikte, Widerruf und offene Rückfragen wurden geprüft.

## R0-Risiken

- [ ] Keine Produktionslogik für Kryptografie, Nostr/Marmot,
      Authentifizierung, Storage oder Anwendungsmodule wurde unbelegt ergänzt.
- [ ] Rechte-, Lizenz-, Datenschutz- und Sicherheitsfragen sind sichtbar.
- [ ] Branch-Protection und Rulesets wurden nur mit nachgewiesenem Stand
      beschrieben; unbelegte Konfiguration wurde nicht behauptet.
- [ ] Der PR startet R1 oder ein Release weder ausdrücklich noch implizit.

## Menschlicher PR-Review (optional bei normalem Merge)

- **Reviewer / Maintainer:**
- **Datum:**
- **Geprüfter Commit / PR-Stand:**
- **Entscheidung:** <!-- Freigabe für Entwicklung, blockiert oder Änderungen nötig -->
- **Akzeptierte Restrisiken:**
- **Offene Blocker:**
- **Dauerhafter Nachweis, falls über den PR-Merge hinaus benötigt:**
>>>>>>> refs/remotes/origin/main
