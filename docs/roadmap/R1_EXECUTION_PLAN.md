# R1-Ausführungsplan

## Status und Grenze

**R1 ist nicht gestartet.** Der technische Bootstrap aus G0-08 erzeugt weder
einen R1-Start noch eine produktive Legacy-Übernahme. Die Gesamtentscheidung
lautet `R1_BLOCKED`, bis R0 durch Daniel abgeschlossen ist und alle
Auswahl-, Rechts- und Sicherheitsvoraussetzungen für den jeweiligen Kandidaten
vorliegen. Der spätere Start erfordert zusätzlich genau eine ausdrückliche
menschliche R1-Phasenentscheidung; Teil-Merges ersetzen sie nicht.

R0-Referenz: [`R0_EXIT_GATE_REPORT.md`](R0_EXIT_GATE_REPORT.md) und
[`R0_BLOCKER_BACKLOG.md`](R0_BLOCKER_BACKLOG.md).

## Readiness-Matrix

| Voraussetzung | Status | Prüfnachweis und Grenze | Erforderliche Folgeaktion |
| --- | --- | --- | --- |
| Fixierter Legacy-Referenzcommit | `R1_READY` | `northpower25/LifeLedger@5b703d54cab68a9f6ce818089e83441fe1c48a2e` in Inventar, Toolchain und Bootstrap gepinnt | Bei Änderung neuen Commit und Hash vollständig neu bewerten |
| Isolierte Legacy-Testumgebung | `R1_BLOCKED` | [`LEGACY_TEST_ENVIRONMENT.md`](../testing/LEGACY_TEST_ENVIRONMENT.md), PR #16 und #24; Linux-CI auf `a13775a` erfolgreich, Windows-Fehler im nachgelagerten Smoke-Test als Umgehung des isolierten DLL-Loaders eingegrenzt | Korrigierte Windows- und Linux-Regression auf demselben Abschluss-Commit nachweisen |
| Reproduzierbarer R0-Bootstrap | `R1_BLOCKED` | Foundation-CI #52641724964 auf `a13775a` erfolgreich; PR #24 korrigiert den Smoke-Test, aber Windows-/Linux-Nachweis auf demselben Abschluss-Commit steht aus | Ergebnisse am konkreten Abschluss-PR-Head wiederholen |
| Isolierte Nostr/Marmot- und echte Relay-Umgebung | `R1_PLANNED` | Nur isolierte Legacy-Tests und dokumentierte Grenzen vorhanden; echte Multi-Geräte-/Relay-Baseline fehlt | Entwurf `R1-01` (`NOT_CREATED`) mit kontrollierter Umgebung und Negativfällen |
| Sync-, Geräte-Lifecycle- und Konfliktregression | `R1_PLANNED` | Legacy-Fälle sind inventarisiert, aber keine R1-Baseline in diesem Repository eingerichtet | Offline, Widerruf, Wiederkopplung, Replay, Konflikte und Neustart als dauerhafte Matrix planen |
| Identity-, Passkey-, TOTP-, Windows-Hello- und DPAPI-Tests | `R1_BLOCKED` | Linux-Skip und Hardwaregrenzen sind dokumentiert; reale Windows-/Authenticator-Tests fehlen | Entwurf `R1-02` (`NOT_CREATED`); automatisierbare und manuelle Fälle sowie erforderliche Geräte trennen |
| Windows-Skeleton und Toolchain | `R1_PLANNED` | Rust/Node/Python-Toolchain und Windows-Legacy-Job vorhanden, aber kein baubares Anwendungsskeleton | Entwurf `R1-03` (`NOT_CREATED`); separater R1-PR ohne Produktfunktionen |
| Kandidatenrechte und Notices | `R1_BLOCKED` | G0-05 ist `BLOCKED`; technische Eignung ist keine Rechtefreigabe | Qualifizierte Rechtsprüfung und Kandidatenentscheidung aus G0-05 |
| Unabhängiger Security-Review | `R1_BLOCKED` | Alle sicherheitskritischen Legacy-Kandidaten stehen auf `PENDING INDEPENDENT REVIEW` | Issue-Entwurf `R1-04`; Scope, Prüfer und Befundbehandlung vor Migration festlegen |
| R0-Phasenentscheidung | `R1_BLOCKED` | Die einmalige R0-Entscheidung im Gate-Bericht ist leer | Kein impliziter Übergang; Daniel entscheidet auf konkretem Commit |

## Abhängigkeiten vor R1

1. Daniel schließt alle verpflichtenden R0-Gates mit dauerhaften Nachweisen
   und trifft danach genau eine R0-Phasenentscheidung.
2. Rechte, Lizenzen, Notices und Contributor-Herkunft der tatsächlich
   ausgewählten Komponenten sind je Kandidat entschieden.
3. Der unabhängige Security-Review ist für den jeweiligen sicherheitskritischen
   Kandidaten vorhanden oder dieser Bereich bleibt ausgeschlossen.
4. CI verweist auf abgeschlossene Läufe des konkreten R1-Standes; Skips und
   manuelle Hardwareprüfungen bleiben getrennt sichtbar.
5. Ein eigener R1-Beschluss grenzt Isolation, erste Migrationsmenge,
   Kompatibilitätsumfang und Datenformatwirkung ab.

## Ausführungsschritte nach Freigabe

| Reihenfolge | Schritt | Status | Abgrenzung / Abhängigkeit |
| --- | --- | --- | --- |
| 1 | R0-Gate, Blocker-Issues und einmalige R0-Phasenentscheidung abschließen | `R1_BLOCKED` | kein automatischer Übergang |
| 2 | Legacy-Kandidaten, Rechte, Notices und Ausschlüsse auswählen | `R1_BLOCKED` | kein ungeprüfter Code im Build |
| 3 | Nostr/Marmot-, Sync- und Lifecycle-Baseline errichten | `R1_PLANNED` | isoliert, synthetische Daten, kontrollierte Relays |
| 4 | Identity/Passkey/TOTP/DPAPI-Automation und manuelle Matrix erstellen | `R1_PLANNED` | Windows Hello nicht ohne echtes unterstütztes Gerät als PASS |
| 5 | Quarantäne- und Abhängigkeitsrichtung implementieren | `R1_PLANNED` | nur nach Rechts-/Security-Entscheidung |
| 6 | Minimales Windows-Skeleton bauen und starten | `R1_PLANNED` | ohne Tresor, Sync, Plugins oder vorgetäuschte Sicherheit |
| 7 | R1-CI und dauerhafte Baseline integrieren | `R1_PLANNED` | getrennte Linux-, Windows-, Hardware- und manuelle Ergebnisse |
| 8 | Einschlägige unabhängige Reviews und eine R1-Phasenentscheidung prüfen | `R1_BLOCKED` | Copilot ersetzt keine unabhängige Prüfung |

Schritte 3 und 4 können parallel geplant werden. Schritt 5 beginnt erst nach
Kandidatenauswahl. Das Windows-Skeleton aus Schritt 6 ist davon technisch
trennbar, darf aber den nicht freigegebenen Legacy-Stand nicht importieren.

## Datenformat- und Sicherheitsgrenze

Der isolierte `.bootstrap/`-Pfad ist weder Migrationsziel noch Quellmodul. Eine
spätere Übernahme muss Herkunft, Hash, Notices, Lizenz, Modulgrenze,
Security-Review und Kompatibilitätsfolgen in einem eigenen PR dokumentieren.
Jede Änderung an Speicher-, Schlüssel-, Geräte- oder Sync-Formaten benötigt eine
getrennte Migrationsevidenz; vorhandene Tests belegen keine stillschweigende
Kompatibilität.

## Vorgelegte R1-Issue-Entwürfe

Die vollständigen Entwürfe stehen in
[`R0_ISSUE_DRAFTS.md`](R0_ISSUE_DRAFTS.md). `R1-01` bis `R1-04` bleiben
`NOT_CREATED`, weil die verfügbare GitHub-Schnittstelle keine
Issue-Mutationsoperation bereitstellte. Der offene und der geschlossene
Issue-Bestand wurde gegen die Entwürfe geprüft. Zum späteren Anlegen sind
**`Issues: write`**, eine erneute Duplikatprüfung und anschließend die reale
Issue-Nummer sowie URL im Backlog erforderlich.

- `R1-01`: isolierte Nostr/Marmot- und Geräte-Lifecycle-Regressionsbasis
- `R1-02`: Identity-, Passkey-, TOTP-, Windows-Hello- und DPAPI-Testplanung
- `R1-03`: Windows-Skeleton und Toolchain
- `R1-04`: unabhängiger Security-Review für freigegebene Kandidaten

## Nicht Bestandteile dieses R1-Plans

Keine produktive Migration, keine Produktionskryptografie, keine
Authentifizierungsfreigabe, kein Relay-Betrieb, keine automatisierte
Rights-/Lizenzentscheidung und kein Release werden in dieser Abschluss-PR
durchgeführt.
