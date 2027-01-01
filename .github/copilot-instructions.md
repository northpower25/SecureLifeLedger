# SecureLifeLedger – zentrale Copilot-Anweisungen

## Repository-Realität
- Dieses Repository ist in R0 ein Architektur- und Planungsfundament, kein nutzbares Produkt. Der Rust-Workspace beweist keine fertige Runtime. Windows Desktop ist das erste Ziel; weitere Plattformen sind geplant.
- Prüfe vor der Arbeit README.md, GOVERNANCE.md, docs/vision/vision.md, docs/architecture/system-overview.md, docs/roadmap/ROADMAP.md, einschlägige ADRs, das Bedrohungsmodell und den tatsächlichen Code. Erfinde keine implementierten Funktionen, Entscheidungen oder Prüfungen.
- Die ursprüngliche LifeLedger-Implementierung für Nostr/Marmot und Authentifizierung ist ein Migrationskandidat, kein freigegebener Bestand. Nutze docs/migration/legacy-inventory.md und reuse-matrix.md.
- Die Lizenz ist laut R0-README noch ungeklärt. Übernehme keinen Legacy-/Drittcode, dessen Lizenznutzung nicht geklärt ist.

## Auftrag: eigenverantwortliche End-to-End-Lieferung
- Ein klar umrissenes Produktziel ist ein Auftrag zur zusammenhängenden Konzeption, Implementierung, Integration, Prüfung, Dokumentation und PR-Erstellung. Stoppe nicht nach einem Gerüst oder einem kosmetischen Mini-Fortschritt.
- Triff reversible technische Detailentscheidungen selbst, solange Scope, angenommene Architektur und Sicherheitsgrenzen eingehalten werden. Dokumentiere die Begründung knapp im PR.
- Organisiere intern sinnvolle Arbeitspakete und liefere nutzbare vertikale Produktabschnitte. Teile PRs nur bei substanzieller Größe, unabhängigen Abhängigkeiten oder Sicherheits-/Review-Risiken. Setze nicht blockierte Arbeit selbstständig fort.
- Keine wiederholten Freigaben für gewöhnliche UI-, Implementierungs-, Test- oder Dokumentationsentscheidungen. Bei einer wirklich reservierten Entscheidung: sichere unabhängige Arbeit abschließen und einmalig Optionen mit Empfehlung vorlegen.
- Die Produktvision umfasst Secure Vault, Messaging, Office/Collaboration, Passwort-/Passkey-Manager, Tor/Private Browsing, VPN, Identity und spätere Gesundheitsmodule. Diese sind Optionen, kein Auftrag zur gleichzeitigen Implementierung.

## Produktqualität
- Security und Privacy müssen technisch durchgesetzt und für Laien intuitiv bedienbar sein. Standard- und Expertenansicht nutzen dasselbe Sicherheitsmodell.
- Erkläre Berechtigungen in Alltagssprache, mit technischen Details auf Wunsch. Nutze sichere Defaults, progressive Offenlegung, bedarfsorientierte Assistenten und lokale, datensparsame Empfehlungen.
- Entwickle keine eigene Kryptografie, verwende keine echten Secrets oder personenbezogenen Testdaten, und behaupte keine nicht nachgewiesenen Sicherheitsgarantien.
- Standardsprachen für Nutzeroberflächen und Dokumentation: Deutsch; Übersetzbarkeit vorsehen.

## Dokumentation ist Teil des Produkts
- Für jede neue oder wesentlich veränderte Nutzerfunktion aktualisiere im selben PR eine verständliche Bedienanleitung mit Zweck, Voraussetzungen, Schrittfolge, Ergebnis, Fehlerbehebung, Datenverarbeitung und Grenzen.
- Ergänze bei wesentlichen technischen Änderungen eine nachvollziehbare Expertenbeschreibung mit Architektur, Schnittstellen, Vertrauensgrenzen, Berechtigungen, Fehlerpfaden und tatsächlich geprüften Eigenschaften.
- Nutze passende Mermaid-Diagramme und bei visuellen Workflows geeignete Screenshots/Illustrationen. Keine erfundenen UI-Screenshots als Implementierungsnachweis.
- Verlinke die Dokumentation vom passenden Einstiegspunkt und halte Beispiele mit Code und Verhalten synchron. Details: `.github/instructions/documentation.instructions.md`.

## Governance und Arbeitsdisziplin
- GOVERNANCE.md ist verbindlich. Copilot darf keine RFC/ADR-Statusänderung zu Accepted/Rejected/Superseded, kein Security-/Release-/Rechts-Sign-off und keine Risikoakzeptanz für Menschen vornehmen.
- Normale Entwicklungs-PRs benötigen relevante CI und menschlichen Merge, keine erfundenen Zwischengates. Wesentliche Architekturentscheidungen brauchen ADR und dokumentierte menschliche Entscheidung. Issue #21 und die einmaligen R0-/R1-Phasenentscheidungen bleiben bestehen.
- Kleine, thematisch zusammenhängende Commits, aber kein künstliches Aufsplitten vollständiger Funktionen. Keine ungefragten Legacy-Ersetzungen, globalen Formatierungen oder Dependency-Upgrades.
- Für Dokumentations-/Konzeptänderungen keine unnötigen Produkt-Builds; verpflichtende CI nicht umgehen. Teste bei sicherheitsrelevantem Code auch Negativ- und Missbrauchsfälle.
- PR-Bericht: Nutzerergebnis, geänderte Komponenten, Dokumentation/Grafiken, Tests mit tatsächlichen Ergebnissen, offene Risiken, verbleibende Blocker und sinnvoller Commit-Titel.
