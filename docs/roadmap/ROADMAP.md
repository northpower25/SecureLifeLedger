# Roadmap

## Status und Lesart

Diese Roadmap legt die vorgesehenen Phasenziele fest, aber keine Liefertermine
oder automatische Umsetzungszusagen. Das Repository ist derzeit ein R0-
Fundament; die späteren Systeme und Module sind noch nicht als vorhandene
Produktfunktionen zu verstehen. Jede Phase beginnt erst nach dokumentierter
Maintainer-Entscheidung und endet nur, wenn ihr Exit-Gate erfüllt ist. Die
Backlog-Einträge sind Vorschläge für Issues, nicht bereits angelegte Issues.

Der Abschlussaudit bewertet den gemergten `main`-Stand als technisch
vorbereitet. Das aktive Ruleset `30867350` belegt PR-, Check-, Force-Push- und
Delete-Schutz; die Empfehlung wechselt nach erfolgreicher post-Ruleset-PR-CI
auf `R0_READY_FOR_APPROVAL`. R0 bleibt bis zur ausdrücklichen
Maintainer-Entscheidung nicht abgeschlossen. Verbindliche
Gate-Evidenz und offene Nachweise stehen im
[R0-Exit-Gate-Bericht](R0_EXIT_GATE_REPORT.md), die priorisierte Abarbeitung im
[R0-Blocker-Backlog](R0_BLOCKER_BACKLOG.md) und die real zugeordneten sowie
weiterhin nicht angelegten vollständigen GitHub-Issue-Entwürfe in
[`R0_ISSUE_DRAFTS.md`](R0_ISSUE_DRAFTS.md). R1 ist bis zur ausdrücklichen
R0-Phasenentscheidung nicht gestartet;
Details stehen im
[R1-Ausführungsplan](R1_EXECUTION_PLAN.md).

### Diagramm: Phasen und Freigabe-Gates

Die Roadmap ist **geplant**; durchgezogene Pfeile bezeichnen verpflichtende
Abhängigkeiten. Gestrichelte Pfeile kennzeichnen parallel vorbereitbare Arbeit,
nicht die Freigabe der Zielphase.

```mermaid
flowchart LR
  R0["R0<br/>Audit, Rechte, Governance"]
  G0{"G0: alle Pflichtgates +<br/>Maintainer-Freigabe"}
  R1["R1<br/>Legacy-Regression + Windows-Skeleton"]
  G1{"G1: reproduzierbare Baselines"}
  R2["R2<br/>Migration + Sicherheitsverträge"]
  G2{"G2: Verträge geprüft"}
  R3["R3<br/>Windows-Offline-Tresor"]
  G3{"G3: Offline- und Migrationstests"}
  R4["R4<br/>Nostr/Marmot + Geräte-Lifecycle"]
  G4{"G4: Lifecycle- und Sync-Nachweise"}
  Prep["parallel vorbereitbar<br/>Plugin-SDK-Design"]
  R5["R5<br/>isoliertes Plugin-SDK"]
  G5{"G5: Isolation nachgewiesen"}
  R6["R6<br/>Module mit eigenen Gates"]
  G6{"G6: Scope je Modul"}
  R7["R7<br/>begrenzter Community-Release"]

  R0 --> G0 --> R1 --> G1 --> R2 --> G2
  G2 --> R3 --> G3 --> R4 --> G4 --> R5 --> G5 --> R6 --> G6 --> R7
  R1 -. "Design allein, keine Ausführung" .-> Prep
  R2 -. "Schnittstellenvertrag vorbereiten" .-> Prep
  Prep -. "ohne Nostr-Abhängigkeit" .-> R5
```

Ein nicht erfülltes Pflicht-Gate blockiert die nächste Implementierungsphase.
Das Phasendiagramm ist keine Aussage, dass R0 freigegeben wurde. R6 ist keine
pauschale Freigabe aller dort genannten Module; jedes Modul benötigt eigene
Prüfung. R3 bleibt ohne funktionierenden externen Relay-Sync ausführbar.

## R0 – Legacy-Audit, Governance, Architektur und Bootstrap

- **Ziel:** Legacy-Bestand und Rechte nachvollziehbar erfassen, das
  Entscheidungs- und Sicherheitsfundament schaffen, Zielarchitektur und
  Abgrenzungen dokumentieren sowie Repository und Entwicklungsablauf
  bootstrap-fähig machen.
- **Abhängigkeit:** Bestehendes Repository; Zugriff auf verfügbare
  Legacy-Quellen und Maintainer zur Klärung von Herkunft und offenen Fragen.
- **Liefergegenstände:** Legacy-Inventar mit Herkunft, Lizenzhinweisen,
  Zustand und offenen Punkten; Governance- und Beitragsregeln;
  Architekturübersicht und dokumentierte Grundentscheidungen; reproduzierbare
  Repository-/Toolchain-Einrichtung; dokumentierte Basisprüfungen; der
  evidenzbasierte `R0_EXIT_GATE_REPORT`; GitHub-Issues für bestätigte offene
  Pflichtblocker; und eine priorisierte Abarbeitungsfolge.
- **Risiken:** Unbekannte Herkunft oder Rechte am Legacy-Code, Verlust
  relevanter Altinformationen, unbelegte Annahmen in Architektur oder
  Toolchain, Checks ohne belastbare Ergebnisse.
- **Akzeptanz:** Der bekannte Legacy-Bestand ist erfasst oder als ungeklärt
  markiert; Quellen und Lizenzangaben werden nicht geraten. Architektur,
  Governance und Bootstrap-Anweisungen sind nachvollziehbar und auf einem
  frischen Checkout prüfbar. Dokumentationsreife wird ausdrücklich von
  Implementierungs-, Sicherheits- und Release-Reife getrennt.
- **Exit-Gates:** Der `R0_EXIT_GATE_REPORT` enthält für jedes G0-Gate
  überprüfbare Evidenz; jeder offene Pflichtblocker verweist auf ein
  GitHub-Issue; ein sauberer Checkout folgt dem dokumentierten Bootstrap-
  Ablauf; die Maintainer dokumentieren die Freigabe ausdrücklich. Ungeklärte
  Rechte blockieren die Nutzung der betreffenden Legacy-Bestandteile. Die
  Erstellung oder Dokumentation von Issues ist noch keine Freigabe, und
  PARTIAL oder BLOCKED zählt nicht als bestanden.

## R1 – Legacy-Isolation, Regressionstest-Harness und Windows-Skeleton

- **Ziel:** Legacy-Code kontrolliert isolieren, ein reproduzierbares
  Regressionstest-Harness für relevante Altverhalten schaffen und ein
  minimales, baubares Windows-Anwendungsskeleton bereitstellen.
- **Abhängigkeit:** R0-Exit-Gates und Daniels R1-Startentscheidung.
  Isolierte Charakterisierung erfordert keine Legacy-Migrationsfreigabe;
  produktive Übernahme bleibt durch Rechts-, Notice- und Security-Gates
  blockiert.
- **Liefergegenstände:** Abgegrenzter Legacy-Bereich ohne unbeabsichtigte
  Kopplung an die neue Anwendung; reproduzierbare Regressionstest-Harness und
  Baselines für (1) Nostr/Marmot-Synchronisation einschließlich
  Geräte-Lifecycle sowie (2) Identity & Authentication; startbares
  Windows-Skeleton ohne vorgetäuschte Tresor-, Sync- oder Authentifizierungs-
  Produktfunktionen.
- **Risiken:** Verdeckte Abhängigkeiten vom Legacy-Code, unzuverlässige oder
  lückenhafte Baselines, Plattform- und Toolchain-Probleme, Vermischung des
  Skeletons mit nicht freigegebenen Funktionen.
- **Akzeptanz:** Die Isolationsgrenzen sind sichtbar und überprüfbar; die
  vollständigen Positiv-, Negativ- und Missbrauchsbaselines für die beiden
  priorisierten Bereiche laufen reproduzierbar und melden Abweichungen; das
  Windows-Skeleton lässt sich gemäß dokumentiertem Ablauf bauen und starten.
- **Exit-Gates:** Maintainer akzeptieren Isolationsgrenzen und Baseline-
  Abdeckung; automatisierte Regressionstests sind im vorgesehenen Ablauf
  ausführbar; ein sauberer Build und Start des Windows-Skeletons ist
  nachgewiesen.

## R2 – Migrationsentscheidungen, Sicherheitsverträge und Kompatibilitätsnachweise

- **Ziel:** Für übernommene Daten und Schnittstellen explizite
  Migrationsentscheidungen treffen, überprüfbare Sicherheitsverträge
  definieren und Kompatibilitätsansprüche mit Nachweisen belegen.
- **Abhängigkeit:** R1-Exit-Gates und bekannte Legacy-Baselines; offene
  Rechte-, Architektur- oder Sicherheitsfragen müssen entweder entschieden
  oder ausdrücklich als Blocker geführt sein.
- **Liefergegenstände:** Begründete Migrationsentscheidungen und
  Rückfall-/Abbruchgrenzen; versionierte Sicherheitsverträge und
  Vertrauensgrenzen; Kompatibilitätsmatrix mit reproduzierbaren Nachweisen
  und ausgewiesenen Lücken. Vor R3 müssen die Verträge mindestens abdecken:
  Root-, Device-, Vault- und Recovery-Key-Hierarchie; Nostr-Transport versus
  LifeLedger-Identitätsautorität; Gerätevertrauen und Autorisierung; lokale
  Verschlüsselung und Backup/Restore; Session-, Capability- und Consent-Prüfung;
  Widerruf und Löschung; sowie Migration, Versionierung und Kompatibilität.
  Konkrete kryptografische Primitive bleiben Gegenstand separater, geprüfter
  RFC-/ADR-Entscheidungen; diese Roadmap entwirft keine eigene Kryptografie.
- **Risiken:** Implizite Datenkonvertierung, unvollständige Sicherheitsverträge,
  Kompatibilitätsversprechen ohne Abdeckung oder Verlust von Legacy-
  Informationen.
- **Akzeptanz:** Jede Migrationsentscheidung benennt Quell- und Zielformat,
  Grenzen und Validierung. Sicherheitsverträge sind prüfbar formuliert;
  Kompatibilitätsaussagen verweisen auf konkrete Tests und benennen nicht
  unterstützte Fälle.
- **Exit-Gates:** Maintainer genehmigen Migrationsregeln und jeden der oben
  genannten Sicherheitsverträge; relevante Nachweise laufen reproduzierbar
  und verbleibende Lücken sind mit Entscheidung und Zuständigkeit dokumentiert.

## R3 – Integrierter Windows-Offline-Dokumententresor

- **Ziel:** Einen integrierten Windows-Dokumententresor bereitstellen, dessen
  definierter Arbeitsablauf ohne Netzwerkverbindung nutzbar ist.
- **Abhängigkeit:** R2-Exit-Gates; freigegebene Migrationsregeln,
  Sicherheitsverträge, Kompatibilitätsnachweise und R1-Windows-Skeleton.
  Externer Relay-Sync ist keine Voraussetzung für lokale Tresorfunktionen.
- **Liefergegenstände:** Integrierter Tresor für den dokumentierten
  Dokumentumfang; Offline-Arbeitsablauf; Migration gemäß freigegebenen Regeln;
  Tests und Nutzungs-/Wiederherstellungsdokumentation im vereinbarten Umfang.
- **Risiken:** Datenverlust oder Beschädigung, unzureichende Schutzmaßnahmen,
  unklare Offline-Grenzen, schwer erkennbare Teilmigrationen.
- **Akzeptanz:** Die vereinbarten Tresor-Arbeitsabläufe funktionieren offline;
  Migration und Fehlerfälle sind mit Tests abgedeckt; Sicherheits- und
  Wiederherstellungsgrenzen sind dokumentiert, ohne Schutz zu behaupten, der
  nicht nachgewiesen wurde.
- **Exit-Gates:** Kritische Offline-, Akzeptanz- und Regressionstests bestehen
  auf der unterstützten Windows-Basis; Migrations- und Fehlerfallnachweise sind
  überprüft; bekannte Restrisiken sind von Maintainerseite bewertet. Ein
  funktionierender externer Relay-Sync darf nicht für den R3-Abschluss
  vorausgesetzt werden.

## R4 – Nostr/Marmot-Migration und Geräte-Lifecycle-Validierung

- **Ziel:** Die vorgesehene Nostr/Marmot-Migration und den Lebenszyklus von
  Geräten gegen definierte Verträge und Sicherheitsannahmen validieren.
- **Abhängigkeit:** R3-Exit-Gates sowie freigegebene Protokoll-, Migrations-
  und Geräte-Lifecycle-Verträge. Erforderliche externe Protokoll- und
  Lizenzprüfungen müssen vor Integration abgeschlossen sein.
- **Liefergegenstände:** Dokumentierte Nostr/Marmot-Migrationspfade und
  Grenzen; vollständige Integration des in R1 begonnenen Regressionstestumfangs;
  Geräte-Lifecycle-Zustandsmodell; Offline-, Wiederverbindungs-, Gerätewechsel-
  und Fehlerfalltests im genehmigten Umfang. R4 integriert den vollständigen
  Transport; Charakterisierungstests beginnen bereits in R1.
- **Risiken:** Protokoll- oder Implementierungsänderungen, unerwartete
  Synchronisationskonflikte, Geräteverlust oder unklare Schlüssel-/Vertrauens-
  Übergänge.
- **Akzeptanz:** Migrations- und Lifecycle-Übergänge haben prüfbare
  Invarianten; unterstützte und nicht unterstützte Fälle sind kenntlich;
  Tests decken die genehmigten Fehler- und Wiederanlaufszenarien ab.
- **Exit-Gates:** Maintainer prüfen Nachweise gegen die Sicherheitsverträge;
  offene Protokoll-, Schlüssel- und Konfliktrisiken sind dokumentiert und
  entschieden, bevor darauf aufbauende Module freigegeben werden.

## R5 – Plugin-SDK, Sandbox und Beispielmodul

- **Ziel:** Eine kontrollierte Erweiterungsarchitektur mit Plugin-SDK,
  Sandbox-Grenzen und einem repräsentativen Beispielmodul bereitstellen.
- **Abhängigkeit:** R4-Exit-Gates für die vollständige Produktintegration.
  SDK-Schnittstellen, Capabilities, ABI-/WIT-Entwürfe und Lizenzanalysen dürfen
  ab R1 parallel vorbereitet werden, ohne Nostr-Transport vorauszusetzen.
  Die tatsächliche Plugin-Ausführung erfordert jedoch nachgewiesene Isolation.
- **Liefergegenstände:** Versioniertes SDK und Schnittstellenbeschreibung;
  dokumentierte und getestete Sandbox-Grenzen; Beispielmodul, das nur
  freigegebene Schnittstellen verwendet.
- **Risiken:** Überschätzte Isolation, privilegierte Erweiterungen,
  Schnittstellenbruch und inkompatible Plugin-Lizenzen.
- **Akzeptanz:** Fähigkeiten und Grenzen der Sandbox sind nachvollziehbar
  getestet; das Beispielmodul läuft über dokumentierte Schnittstellen; keine
  Sicherheitsgarantie wird über den belegten Umfang hinaus behauptet.
- **Exit-Gates:** Sicherheitsreview der Plugin-Grenzen und Lizenzprüfung sind
  abgeschlossen; SDK und Beispielmodul erfüllen versionierte
  Kompatibilitäts- und Regressionstests.

## R6 – Passwortmanager, Office, Health und weitere Module

- **Ziel:** Passwortmanager-, Office-, Health- und weitere Module auf Basis
  des freigegebenen Plugin- und Sicherheitsmodells schrittweise integrieren.
- **Abhängigkeit:** R5-Exit-Gates; pro Modul eine separate Anforderungs-,
  Datenschutz-, Sicherheits- und Lizenzfreigabe.
- **Liefergegenstände:** Nur einzeln genehmigte Module mit klarer
  Datenabgrenzung, Schnittstellen, Tests und Modul-spezifischer Dokumentation.
  Die Bezeichnung dieser Phase allein ist keine Funktionszusage oder
  medizinische/berufliche Eignungsaussage.
- **Risiken:** Besonders schützenswerte Daten, zu weitreichende Berechtigungen,
  Modul-übergreifende Kopplung, regulatorische oder Lizenzfragen.
- **Akzeptanz:** Jedes Modul erfüllt seine eigenen Akzeptanzkriterien,
  Berechtigungsgrenzen und Kompatibilitätsnachweise; Nicht-Ziele und
  Restrisiken sind offengelegt.
- **Exit-Gates:** Für jedes freizugebende Modul liegen Maintainer-Entscheidung,
  Security-/Privacy-Review und bestandene modulbezogene Prüfungen vor.
  Nicht freigegebene Module bleiben getrennt und deaktiviert. Die Gates gelten
  je Modul; ein benachbartes, nicht fertiggestelltes Modul blockiert den
  Abschluss eines geprüften Modulumfangs nicht.

## R7 – Community Release, Sicherheitsreview und öffentliche Freigabe

- **Ziel:** Einen nachvollziehbar geprüften Community-Release vorbereiten,
  einen unabhängigen Sicherheitsreview durchführen und erst danach eine
  öffentliche Freigabe treffen.
- **Abhängigkeit:** R6-Exit-Gates für den konkret vorgesehenen Release-Umfang;
  benannte Wartungsverantwortung, veröffentlichbare Lizenzentscheidung und
  vollständige Release-Kandidaten-Dokumentation.
- **Liefergegenstände:** Community-Release-Kandidat; dokumentierter
  Sicherheitsreview mit behobenen oder ausdrücklich akzeptierten Befunden;
  Release-Notizen, bekannte Einschränkungen und Wartungs-/Meldewege.
- **Risiken:** Übersehene Sicherheitsbefunde, unklare Verantwortung nach
  Veröffentlichung, nicht freigegebene Abhängigkeiten oder übertriebene
  Schutz- und Reifeversprechen.
- **Akzeptanz:** Der geprüfte Kandidat entspricht dem dokumentierten Umfang;
  Lizenz und Abhängigkeiten sind geklärt; Sicherheitsbefunde sind bewertet,
  und Installation, Prüfungen, bekannte Grenzen sowie Meldeweg sind
  nachvollziehbar dokumentiert.
- **Exit-Gates:** Sicherheitsreview und Release-Prüfungen sind für einen
  ausdrücklich abgegrenzten Release-Scope abgeschlossen; blockierende Befunde
  sind behoben oder die Freigabe ist gestoppt; Maintainer treffen eine
  explizite, dokumentierte öffentliche Freigabeentscheidung. Nicht enthaltene
  oder nicht fertiggestellte R6-Module blockieren den geprüften Kernumfang
  nicht, müssen aber in Release-Notizen und Begrenzungen sichtbar sein.
