# GitHub-Issue-Entwürfe für R0-Abschluss und R1-Readiness

## Status und Berechtigung

**Die R0-Entwürfe sind realen GitHub-Issues zugeordnet. Die vier
R1-Voraussetzungen sind als #29, #30, #31 und #32 angelegt.**

Die nachfolgenden Auftragsentwürfe bleiben als historische Arbeitsgrundlage
erhalten. Wo sie ältere Status wie `R0_BLOCKER` oder `BLOCKED` nennen, ist deren
heutige Bedeutung nach [ADR 0013](../adr/0013-r0-r1-lizenz-und-freigabephasen.md)
maßgeblich: G0-04/G0-05 sind im R0-/R1-Isolationsscope erledigt; #21 hält
ausschließlich die spätere Legacy-/Distributionsfreigabe offen.
Die vorhandenen offenen und geschlossenen Issues sowie die PRs #6, #11, #12,
#13, #15, #16, #18, #23 und #24 wurden auf Duplikate geprüft. Historische Issues #7–#10
decken die ursprünglichen Arbeitspakete ab, sind aber geschlossen, obwohl
jeweils ein verbindlicher Nachweis oder eine menschliche Entscheidung fehlt.

Die tatsächlichen Folge-Issues [#20](https://github.com/northpower25/SecureLifeLedger/issues/20),
[#21](https://github.com/northpower25/SecureLifeLedger/issues/21) und
[#22](https://github.com/northpower25/SecureLifeLedger/issues/22) wurden anhand
von Titel, Scope und Evidenz gegengeprüft. Issue #20 ersetzt den Windows-Entwurf;
#21 fasst die eng gekoppelten G0-04/G0-05-Entwürfe zusammen; #22 ersetzt den
Governance-Entwurf. Die R1-Entwürfe wurden nach der Maintainer-Phasenpräzisierung
angelegt. Ihre Nummern und URL stehen nun im
[`R0_BLOCKER_BACKLOG.md`](R0_BLOCKER_BACKLOG.md) und
[`R0_EXIT_GATE_REPORT.md`](R0_EXIT_GATE_REPORT.md) einzutragen.

---

## `R0-G0-03-01` — [R0][G0-03][P0] Governance-Review und wirksame Repository-Regeln nachweisen

**Status:** [#22](https://github.com/northpower25/SecureLifeLedger/issues/22),
`OPEN` nur für Branchschutz-/Ruleset-Restentscheidung
**Klassifikation:** `R0_BLOCKER`

### Problem und tatsächlicher Befund

Governance, RFC-/ADR-Lebenszyklus, Freigabegrenzen und Entscheidungsvorlage sind
durch PR #11 dokumentiert. Das damalige Issue #7 wurde geschlossen, aber die
dauerhafte G0-03-Entscheidung sowie die tatsächliche Wirksamkeit der Rulesets,
Pflichtprüfungen und Review-Regeln sind nicht nachgewiesen.

### Betroffene Komponenten

- `GOVERNANCE.md`
- `docs/governance/decision-signoff-template.md`
- `docs/adr/README.md`, `docs/rfc/README.md`
- `.github/R0_PR_REVIEW_CHECKLIST.md`
- PRs #11 und #18; historisches Issue #7

### Auswirkung

Ohne menschlichen Review und Merge des Governance-PRs bleibt G0-03 für die
konkrete Überarbeitung offen. Nicht prüfbare Repository-Einstellungen werden
als `UNKNOWN` geführt; das ist keine Behauptung ihrer Wirksamkeit. R0 darf nicht
als abgeschlossen bewertet werden.

### Lösungsschritte

1. Governance auf dem konkreten Commit lesen und verbleibende Entscheidungen
   benennen.
2. Durch einen berechtigten Administrator Rulesets, Ziel `main`,
   Pflichtprüfungen, Reviews, Force-Push-/Delete-Schutz und Ausnahmen prüfen.
3. Name, Datum, Commit, bekannte Regeln und Restrisiken im PR-Nachweis
   festhalten; ein zusätzliches Sign-off-Formular ist nicht erforderlich.
4. Gate-Bericht aktualisieren, ohne bestandene CI als menschliche Freigabe zu
   behandeln.

### Verantwortung

Copilot bereitet Evidenz und Dokumentation vor. Daniel trifft die
Governance-Entscheidung durch Review und Merge; ein berechtigter Administrator
prüft die wirksamen Repository-Regeln.

### Akzeptanzkriterien

- [ ] Governance-Evidenz wurde auf den konkreten Commit bezogen.
- [ ] Wirksame Ruleset-/Branch-Regeln sind mit Prüfdaten dokumentiert.
- [ ] Fehlende Regeln oder bewusste Ausnahmen sind nicht als aktiv behauptet.
- [ ] Daniels menschlicher Review und Merge sind dauerhaft verlinkt.
- [ ] G0-03 ist anschließend ohne offene Pflichtlücke neu bewertet.

### Referenzen

R0-Gate-Bericht, Abschluss-PR #18, PR #11 und Issue #7.

---

## `R0-G0-04-01` — [R0][G0-04][P0] Bedingte Lizenzstrategie qualifiziert rechtlich prüfen

**Status:** `OPEN` im gemeinsamen Rechtsprüfungs-Issue
[#21](https://github.com/northpower25/SecureLifeLedger/issues/21), jetzt
späteres Legacy-/Distributionsgate
**Klassifikation:** `R0_BLOCKER`

### Problem und tatsächlicher Befund

`G0-04-LIC-001-v1` ist `CONDITIONAL`. Die bevorzugte Strategie trennt
AGPL-3.0-only Core, Apache-2.0 SDK und kompatible Plugin-Lizenzen. Eine
qualifizierte Rechtsprüfung ist `REQUIRED – PENDING`; das geschlossene Issue #9
beendet diese Pflicht nicht.

### Betroffene Komponenten

- `docs/governance/g0-04-license-decision.md`
- `docs/architecture/licensing.md`
- `docs/migration/LEGACY_MIGRATION_MATRIX.md`
- PRs #13/#15; historisches Issue #9

### Auswirkung

G0-04 bleibt `BLOCKED`. Ungeprüfte Umsetzung kann Rechte, Copyleft-,
Notice-, Source-Angebots- oder Distributionspflichten verletzen.

### Lösungsschritte

1. Qualifizierten rechtlichen Prüfer und konkreten Scope benennen.
2. Core, unabhängig entwickeltes SDK, Plugins, Legacy und Drittkomponenten
   getrennt gegen die geplanten Verteilungen prüfen.
3. Geltung, Ausschlüsse, Bedingungen und offene Fragen je Modell dokumentieren.
4. Daniel trifft nach Vorlage des Prüfergebnisses die G0-04-Entscheidung.

### Verantwortung

Copilot strukturiert Evidenz und technische Modelle. Eine qualifizierte
unabhängige Rechtsprüfung bewertet Rechte und Pflichten; Daniel trifft auf
dieser Grundlage die menschliche Entscheidung.

### Akzeptanzkriterien

- [ ] Prüfer, Unabhängigkeit, Datum, Scope und geprüfte Versionen sind benannt.
- [ ] Core-, SDK-, Plugin-, Legacy- und Third-Party-Folgen sind getrennt.
- [ ] Windows-, NAS/Docker-, Cloud-/Relay- und Quell-/Notice-Pflichten sind bewertet.
- [ ] Entscheidung, Bedingungen und Ausschlüsse sind dauerhaft dokumentiert.
- [ ] Copilot- oder CI-Ergebnis wird nicht als Rechtsfreigabe bezeichnet.

### Referenzen

Gate G0-04, `G0-04-LIC-001-v1`, Abschluss-PR #18, PR #15 und Issue #9.

---

## `R0-G0-04-02` — [R0][G0-04][P0] Lizenz, SPDX und Notices nach Rechtsprüfung implementieren

**Status:** `OPEN` im gemeinsamen Rechtsprüfungs-Issue
[#21](https://github.com/northpower25/SecureLifeLedger/issues/21), jetzt
auf späteren SDK-/Artefakt-/Distributionsscope begrenzt
**Klassifikation:** `R0_BLOCKER`

### Problem und tatsächlicher Befund

Das Repository besitzt weder Root-`LICENSE` noch final festgelegte projektweite
SPDX-/Notice-Regeln. Die technische Implementierung darf erst nach
`R0-G0-04-01` erfolgen.

### Betroffene Komponenten

- Root-`LICENSE`, vorgesehene `NOTICE`-/Third-Party-Dateien
- Paket- und Quellmetadaten
- `CONTRIBUTING.md`, `README.md`, CI-Lizenzprüfung
- PR #18 und historisches Issue #9

### Auswirkung

G0-04 bleibt trotz bedingter Strategie nicht bestanden; Verteilung und Beiträge
haben keinen konsistenten rechtlich geprüften Lizenzstand.

### Lösungsschritte

1. Rechtsbefund `R0-G0-04-01` in eine konkrete Artefaktliste übersetzen.
2. Root-Lizenz, SPDX, Notices und Beitragsregeln konsistent umsetzen.
3. Scope für SDK, Plugins und ausgeschlossene Legacy-Bestandteile maschinenlesbar
   und dokumentiert trennen.
4. Prüfungen und PR-Review auf dem konkreten Commit ausführen.

### Verantwortung

Copilot implementiert und testet nach festgelegtem Rechtsentscheid. Daniel
bestätigt Scope und PR; die Rechtsprüfung übernimmt die Stelle aus
`R0-G0-04-01`.

### Akzeptanzkriterien

- [ ] `R0-G0-04-01` ist abgeschlossen und verlinkt.
- [ ] Geprüfte `LICENSE`-, SPDX- und Notice-Artefakte sind vorhanden.
- [ ] Ausgeschlossene Legacy-/Third-Party-Inhalte sind kenntlich.
- [ ] Dokumentation, Tests und CI stimmen mit dem Freigabeumfang überein.
- [ ] G0-04 wurde auf einem konkreten Commit neu entschieden.

### Referenzen

`R0-G0-04-01`, Gate G0-04, `G0-04-LIC-001-v1`, PR #15 und Abschluss-PR #18.

---

## `R0-G0-05-01` — [R0][G0-05][P0] Legacy-Rechtekette und Contributor-Provenienz abschließen

**Status:** `OPEN` im gemeinsamen Rechtsprüfungs-Issue
[#21](https://github.com/northpower25/SecureLifeLedger/issues/21), Rechte
bleiben vor produktiver Legacy-Übernahme blockiert
**Klassifikation:** `R0_BLOCKER`

### Problem und tatsächlicher Befund

PR #12 inventarisierte Pfade, Commit, Abhängigkeiten und technische
Migrationsoptionen. Rechteinhaber, externe Contributor-Vereinbarungen,
vollständige native/binäre Notices und rechtlicher Umgang mit den Prioritäts-
kandidaten sind nicht belegt. Issue #8 war technisch vorbereitet und wurde
geschlossen, ohne diese Pflichtentscheidungen aufzulösen.

### Betroffene Komponenten

- `docs/migration/LEGACY_MIGRATION_MATRIX.md`
- `docs/migration/legacy-inventory.md`
- `docs/migration/legacy-dependency-sbom-report.md`
- `docs/migration/open-questions.md`
- Legacy-Commit `5b703d54...`; PR #12; historisches Issue #8

### Auswirkung

G0-05 bleibt `BLOCKED`. Technisch geeignete Kandidaten dürfen nicht migriert,
relizenziert oder als freigegeben behandelt werden.

### Lösungsschritte

1. Contributor- und externe Rechtevereinbarungen je priorisiertem Kandidaten
   ermitteln oder als unbekannt ausschließen.
2. Direkte/transitive, vendorte, generierte, statisch eingebettete und binäre
   Komponenten mit Copyright, Lizenz und Notice-Pflicht vervollständigen.
3. Qualifizierten Rechtsbefund je Kandidat und Verteilungsmodell dokumentieren.
4. Daniel dokumentiert freigeben, anpassen/quarantänisieren oder ausschließen.

### Verantwortung

Copilot ergänzt nachvollziehbare technische Evidenz. Eine qualifizierte
Rechtsprüfung bewertet die Rechtekette; Daniel trifft die konkrete
Kandidatenentscheidung. Ein Security-Review bleibt ein getrenntes R1-Gate.

### Akzeptanzkriterien

- [ ] Jeder priorisierte Kandidat besitzt Quelle, Commit, Rechte- und Notice-Status.
- [ ] Fehlende DCO/CLA/Assignments oder Rechte sind sichtbar entschieden.
- [ ] Relevante direkte/transitive/native/binäre Komponenten sind abgedeckt.
- [ ] Freigabe, Quarantäne oder Ausschluss ist je Kandidat datiert und begründet.
- [ ] Keine Produktionsübernahme erfolgt allein durch Tests oder die Inventur.

### Referenzen

Gate G0-05, PR #12, Issue #8, Abschluss-PR #18 und `R0-G0-04-01`.

---

## `R0-G0-08-01` — [R0][G0-08][P0] Abgeschlossene Windows-Evidenz und Bootstrap-Nachweise dokumentieren

**Status:** `CLOSED` — [Issue #20](https://github.com/northpower25/SecureLifeLedger/issues/20), [PR #24](https://github.com/northpower25/SecureLifeLedger/pull/24), Lauf #52675543171
**Klassifikation:** `R0_BLOCKER`

### Problem und tatsächlicher Befund

PR #16 stellte Bootstrap, negative Tests und Linux/Windows-Workflows bereit.
Auf dem gemergten `main`-Commit `a13775a` war der Linux-Job von
Lauf #52641724995 erfolgreich, während Windows beim Funktionsnachweis scheiterte:
`ImportError: DLL load failed while importing _sqlite3`. Der relevante
Mensch-/Windows-Nachweis für die spätere R0-Entscheidung fehlt; historische
`action_required`-Läufe sind keine Evidenz für den gemergten Stand.

### Betroffene Komponenten

- `scripts/bootstrap.py`, `scripts/legacy_bootstrap.py`, `toolchain.json`
- `.github/workflows/legacy-regression.yml`
- `docs/development/BOOTSTRAP.md`
- `docs/testing/LEGACY_TEST_ENVIRONMENT.md`
- PR #16; historisches Issue #10

### Auswirkung

G0-08 bleibt `BLOCKED`; ohne abgeschlossene Windows- und Linux-Ergebnisse auf
demselben Commit ist der
Gate-Nachweis nicht vollständig.

### Diagnose und aktueller Stand

Der fehlgeschlagene Hauptlauf zeigte, dass Build, CPython-ABI, Binding-Hash,
Inventar und gepinnte OpenSSL-DLL erfolgreich geprüft wurden. Der anschließende
Funktionsnachweis importierte `sqlcipher3.dbapi2` direkt und umging damit
`lifeledger.sqlcipher_driver`, der unter Windows die konfigurierte DLL mit
`os.add_dll_directory` registriert. PR #24 stellt den Smoke-Test auf diesen
isolierten Loader um und ergänzt eine Falschschlüssel- sowie
Standard-`sqlite3`-Prüfung. Windows- und Linux-CI bleiben bis zum
Abschluss-Commit offen.

### Lösungsschritte

1. Windows- und Linux-Läufe mit dem korrigierten Smoke-Test auf demselben
   Commit ausführen und Ergebnis, Artefakte, Skips sowie Dauer nachweisen.
2. Prüfungen am konkreten Abschluss-Commit erneut ausführen.
3. Windows-Hardware-/Hello-Grenzen separat belassen und G0-08 als Nachweis
   für die einzige R0-Phasenentscheidung schließen oder blockieren.

### Verantwortung

Copilot führt automatisierbare Prüfungen aus und dokumentiert Artefakte. Daniel
unterstützt Hardwaretests und berücksichtigt die Evidenz in der einen
R0-Phasenentscheidung.

### Akzeptanzkriterien

- [ ] Linux- und Windows-Job des gleichen Commit sind abgeschlossen.
- [ ] Testergebnisse, Versionen, Skips und Artefakte sind verlinkt.
- [ ] Hardware-/Windows-Hello-Lücken sind nicht als automatischer PASS dargestellt.
- [ ] Negative Bootstrap-Tests bleiben erfolgreich.
- [ ] Daniels G0-08-Entscheidung ist auf denselben Commit bezogen.

### Referenzen

Gate G0-08, Lauf #52641724995, PR #16, Issue #10 und Abschluss-PR #18.

---

## `R1-01` — [R1][P0] Isolierte Nostr/Marmot- und Geräte-Lifecycle-Regressionsbasis erstellen

**Status:** [#32](https://github.com/northpower25/SecureLifeLedger/issues/32), `OPEN`
**Klassifikation:** `R1_PREREQUISITE`

### Problem und tatsächlicher Befund

Der Legacy-Commit und isolierte Jobs sind fixiert, aber eine dauerhafte R1-
Baseline für kontrollierte Relays, Offline-Zustellung, Gerätewiderruf,
Wiederkopplung, Outbox, Replay, Konflikte und Neustart fehlt.

### Betroffene Komponenten

`nostr_sync.py`, `marmot_bridge.py`, Sync-/Device-Koordinatoren aus dem
Legacy-Referenzcommit, `docs/testing/LEGACY_TEST_ENVIRONMENT.md`,
`docs/roadmap/R1_EXECUTION_PLAN.md`.

### Auswirkung

Ohne Baseline kann kein Nostr/Marmot- oder Lifecycle-Kandidat für R1 ausgewählt,
regressionsgesichert oder sicher migriert werden.

### Lösungsschritte

1. Isolierte synthetische Zwei-Geräte-/Relay-Umgebung festlegen.
2. Normale und negative Zustandsübergänge sowie Offline-/Restart-Pfade planen.
3. Beobachtbare Invarianten, Skips und erwartete Fehlerfälle dokumentieren.
4. Tests erst nach Rechts- und Kandidatenauswahl in eine R1-CI integrieren.

### Verantwortung

Copilot plant und implementiert die Testbasis nach Freigabe. Daniel legt Scope
und Kandidaten fest. Ein unabhängiger Security-Review bleibt Pflicht für die
sicherheitskritische Integration.

### Akzeptanzkriterien

- [ ] Kontrollierte Umgebung verwendet nur synthetische Daten.
- [ ] Relays, Geräte, Offline, Widerruf, Replay und Konflikte sind abgedeckt.
- [ ] Fehlverhalten blockiert sichtbar; keine stillen Fallbacks.
- [ ] Lauf ist reproduzierbar und vom G0-08-Bootstrap abgegrenzt.
- [ ] Rechts-/Security-Freigabe wird als separate Voraussetzung verlinkt.

### Referenzen

G0-05/G0-11, PR #12/#16, R1-Ausführungsplan, Abschluss-PR #18.

---

## `R1-02` — [R1][P0] Identity-, Passkey-, TOTP-, Windows-Hello- und DPAPI-Testplanung festlegen

**Status:** [#29](https://github.com/northpower25/SecureLifeLedger/issues/29), `OPEN`
**Klassifikation:** `R1_PREREQUISITE`

### Problem und tatsächlicher Befund

Automatisierbare Linux-/Windows-Legacy-Tests sind vorbereitet, aber reale
Windows-Hello-/TPM-/DPAPI- und Authenticator-Grenzen sowie Recovery/Lockout-
Szenarien sind nicht vollständig als R1-Matrix festgelegt.

### Betroffene Komponenten

Legacy Identity Store, Passkey, TOTP, Windows Login/Hello, DPAPI-Pfade,
`docs/migration/open-questions.md`, R1-Ausführungsplan.

### Auswirkung

Ohne klare Plattformmatrix können R1-Tests fälschlich als vollständiger
Authentifizierungs- oder Recovery-Nachweis gelten.

### Lösungsschritte

1. Automatisierte, simulierte, hardwaregebundene und manuelle Fälle trennen.
2. Windows-Version, Gerät, TPM/Hello und Authenticator-Voraussetzungen benennen.
3. Recovery-, Faktorverlust-, Sperr-/Wiederholungs- und Negativfälle planen.
4. Evidenzformat und Definition von PASS/SKIP/NOT_RUN festlegen.

### Verantwortung

Copilot dokumentiert und automatisiert den verfügbaren Teil. Daniel führt oder
organisiert reale Windows-Hardwaretests; unabhängige Security-Prüfung bleibt
vor produktiver Übernahme erforderlich.

### Akzeptanzkriterien

- [ ] Jede Plattform- und Hardwarevoraussetzung ist benannt.
- [ ] DPAPI/Hello/Passkey-Fälle sind eindeutig automatisiert oder manuell.
- [ ] Recovery, Lockout und Replay/Missbrauch enthalten Negativtests.
- [ ] Kein SKIP/NOT_RUN wird als PASS ausgegeben.
- [ ] Artefaktformat und Prüfer-Nachweis sind definiert.

### Referenzen

G0-05/G0-08/G0-11, PR #12/#16, Issue #10 und Abschluss-PR #18.

---

## `R1-03` — [R1][P1] Baubares Windows-Skeleton und Toolchain abgrenzen

**Status:** [#31](https://github.com/northpower25/SecureLifeLedger/issues/31), `OPEN`
**Klassifikation:** `R1_PREREQUISITE`

### Problem und tatsächlicher Befund

R1 verlangt ein minimales baubares und startbares Windows-Skeleton. Vorhanden
sind lediglich Toolchain-Pins und Legacy-Tests, kein Anwendungsskeleton.

### Betroffene Komponenten

Zukünftiger minimaler Windows-Anwendungsbereich, `Cargo.toml`,
`toolchain.json`, `.nvmrc`, `.node-version`, R1-Plan und Windows-CI.

### Auswirkung

Ohne dieses R1-Arbeitspaket gibt es keinen sauberen Host für später freigegebene
Module; vorgezogene Produktfunktionen würden jedoch R0- und Security-Grenzen
verletzen.

### Lösungsschritte

1. Minimale Architektur- und Buildentscheidung nach der R0-Phasenentscheidung
   treffen.
2. Anwendungsskelett ohne Tresor, Sync, Plugins oder Authentifizierung anlegen.
3. Frischen Windows-Build und Start reproduzierbar prüfen.
4. Unterstützte Windows-Version und bekannte Grenzen dokumentieren.

### Verantwortung

Copilot implementiert nach Maintainer-Entscheidung. Daniel akzeptiert Ziel,
Windows-Testbasis und R1-Ergebnis.

### Akzeptanzkriterien

- [ ] R0 ist vor Implementierung freigegeben.
- [ ] Keine nicht freigegebene Legacy- oder Produktfunktion ist eingebunden.
- [ ] Frischer Windows-Build und Start sind automatisiert nachgewiesen.
- [ ] Toolchain-Pins und Versionsgrenzen sind dokumentiert.
- [ ] Scope, Nicht-Ziele und Restrisiken stehen in PR und CI.

### Referenzen

R1-Plan, ROADMAP, G0-08, PR #16 und Abschluss-PR #18.

---

## `R1-04` — [R1][P0] Unabhängigen Security-Review für Migrationskandidaten definieren

**Status:** [#30](https://github.com/northpower25/SecureLifeLedger/issues/30), `OPEN`
**Klassifikation:** `R1_PREREQUISITE`

### Problem und tatsächlicher Befund

Kryptografie, Authentifizierung, Nostr/Marmot, Storage, IPC, SQLCipher/OpenSSL
und Recovery sind in G0-05 technisch inventarisiert, aber für alle
priorisierten Kandidaten `PENDING INDEPENDENT REVIEW`. Mehrere Copilot-Läufe
ersetzen diese Prüfung nicht.

### Betroffene Komponenten

Alle tatsächlich ausgewählten Legacy-Kandidaten, relevante ADRs, Threat Model,
Trust Boundaries, Migrationsmatrix und R1-Testplan.

### Auswirkung

Ohne unabhängigen Review bleibt der jeweilige sichere Migrationsumfang
blockiert. Eine R1-Isolations- oder Test-PR ist davon noch nicht automatisch
die produktive Übernahme.

### Lösungsschritte

1. Kandidatenscope, Bedrohungsmodell, Prüftiefe und Eingangsevidenz festlegen.
2. Unabhängigen Prüfer und Konflikt-/Unabhängigkeitsgrenzen benennen.
3. Befunde, Schweregrad, Reaktion und Retest verknüpfen.
4. Kritische oder nicht geprüfte Bereiche vor Integration fail-closed halten.

### Verantwortung

Copilot bereitet Scope und technische Evidenz vor. Ein unabhängiger Mensch oder
eine unabhängige Stelle führt den Review; Daniel entscheidet über Risiko und
Migrationsumfang.

### Akzeptanzkriterien

- [ ] Prüfer, Unabhängigkeit, Version und Scope sind dokumentiert.
- [ ] Bedrohungsmodell und Testnachweise wurden bereitgestellt.
- [ ] Kritische Befunde sind behoben oder die Übernahme bleibt gestoppt.
- [ ] Retest und Restrisiken besitzen dauerhafte Referenzen.
- [ ] Kein Copilot-/CI-Ergebnis wird als unabhängige Prüfung ausgegeben.

### Referenzen

`GOVERNANCE.md`, G0-05, Migrationsmatrix, Threat Model und Abschluss-PR #18.
