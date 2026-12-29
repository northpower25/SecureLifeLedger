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
