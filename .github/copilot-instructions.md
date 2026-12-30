# Hinweise für Copilot

- R0 ist ein leeres Repository-Fundament, kein fertiges Produkt. Erfinde keine
  Implementierungen oder Architekturgrenzen, die nicht belegt sind.
- Dokumentiere Modulgrenzen und Verantwortlichkeiten, wenn sie eingeführt oder
  geändert werden.
- Halte Änderungen und Pull Requests klein und auf den angefragten Bereich
  begrenzt. Ersetze Legacy-Bestandteile nicht ungefragt.
- Ändere Protokoll- oder Speicherformate nie stillschweigend; beschreibe
  Kompatibilität, Migration und Auswirkungen ausdrücklich.
- Erkläre sicherheitskritische Entscheidungen direkt am relevanten Code.
  Verwende keine echten Geheimnisse oder personenbezogenen Daten und entwickle
  keine eigene Kryptografie.
- Ergänze bei Sicherheitsverhalten passende Negativ- und Missbrauchstests.
- Formatiere nur geänderte Bereiche; nimm keine stillen oder repositoryweiten
  Formatänderungen vor.
- Führe keine unnötigen Dependency-Upgrades oder Dokumentations-Builds aus.
  Commits sollen nachvollziehbar und thematisch zusammenhängend sein. PR-
  Beschreibungen sollen Ziel, Umfang, Risiken und tatsächlich ausgeführte
  Prüfungen aussagekräftig zusammenfassen.
- Schreibe Dokumentation und Benutzeroberflächen standardmäßig auf Deutsch.
  Denke bei sichtbaren Texten und Datenformaten an Internationalisierung.

## Freigabegrenzen für Copilot

- Governance-Rollen, RFC-/ADR-Status und die verbindlichen Übergänge sind in
  [`GOVERNANCE.md`](../GOVERNANCE.md) definiert.
- Für normale Dokumentations- und Entwicklungs-PRs genügen relevante
  erfolgreiche CI und der menschliche PR-Merge; kein zusätzliches formales
  Sign-off ausarbeiten.
- Wesentliche Architekturentscheidungen erhalten eine versionierte ADR und
  eine nachvollziehbare menschliche Maintainer-Entscheidung, beispielsweise
  als dauerhafter PR-Kommentar.
- Copilot erstellt Vorschläge, Evidenz, Tests, Dokumentation und Review-
  Zusammenfassungen. Er ist kein unabhängiger menschlicher Reviewer.
- Copilot setzt keine RFC oder ADR auf `Accepted`, `Rejected` oder
  `Superseded`, erteilt kein Gate-, Produktions- oder Security-Sign-off und
  akzeptiert keine Risiken für den menschlichen Maintainer.
- Unabhängige Prüfungen sind nur an tatsächlich einschlägigen Sicherheits-,
  Release- oder Rechts-Gates zu verlangen. Fehlen sie dort, sind sie als
  `BLOCKED` oder `PENDING INDEPENDENT REVIEW` auszuweisen; mehrere
  KI-Durchläufe sind kein Ersatz.
- Die qualifizierte Rechtsprüfung aus Issue #21 bleibt verpflichtend. R0 und R1
  benötigen jeweils genau eine ausdrückliche Maintainer-Phasenentscheidung;
  keine wiederholten Einzelunterschriften erzeugen.
- Bestandene CI oder ein eigener Copilot-PR-Self-Check begründen keine
  Architektur-, Release- oder Sicherheitsfreigabe.

## Architecture Diagrams and Mermaid Documentation Standard

- Prüfe bei neuen oder wesentlich geänderten technischen Dokumenten, ob eine
  grafische Darstellung das Verständnis verbessert. Architekturübersichten,
  Komponentenbeschreibungen, RFCs und ADRs, Security- und
  Threat-Model-Dokumente, API-, Datenfluss- und Eventbus-Spezifikationen,
  Nostr/Marmot-Synchronisation, Geräte-Lifecycle, Authentifizierung,
  Verschlüsselung und Key Management, Plugin-Isolation und Capabilities,
  Storage, Backup und Restore, Deployment und Netzwerkkommunikation sowie
  komplexe Workflows und technische Roadmaps erhalten grundsätzlich ein
  passendes Diagramm. Kurze ADRs oder reine Textentscheidungen bleiben ohne
  Diagramm, wenn es keinen zusätzlichen Informationswert liefert; diese
  Ausnahme darf nicht durch ein bedeutungsloses Diagramm umgangen werden.
- Wähle den Mermaid-Typ nach dem fachlichen Zweck:

  | Anwendungsfall | Mermaid-Typ |
  | --- | --- |
  | Systemarchitektur | `flowchart` |
  | Komponenten und Abhängigkeiten | `flowchart` |
  | Kommunikation zwischen Diensten | `sequenceDiagram` |
  | Geräte- und Authentifizierungszustände | `stateDiagram-v2` |
  | Abläufe und Entscheidungswege | `flowchart` |
  | Datenmodelle | `erDiagram` |
  | Roadmaps und Meilensteine | `gantt`, wenn fachlich sinnvoll |
  | Bedrohungs- und Sicherheitsgrenzen | `flowchart` mit Subgraphs |
  | Modulabhängigkeiten | `flowchart` |

- Jedes Diagramm benötigt einen eindeutigen Titel, eine kurze Erklärung, einen
  klaren fachlichen Zweck und eine verständliche Leserichtung. Bezeichne
  Komponenten und Verbindungen aussagekräftig. Stelle relevante Vertrauens- und
  Sicherheitsgrenzen, Fehlerpfade, Widerrufe und Offline-Zustände dar, wenn sie
  zum Zweck gehören. Die Bedeutung muss auch ohne Farbe verständlich sein.
- Diagramme dürfen ausschließlich Aussagen wiedergeben, die zum Text und zum
  belegten Stand passen. Trenne ausdrücklich zwischen „implementiert und durch
  Code nachgewiesen“, „implementiert, aber noch nicht ausreichend getestet“,
  „Architekturentwurf“, „geplant“ und „noch offen“. Ein RFC-Draft wird durch ein
  Diagramm weder akzeptiert noch implementiert.
- Bilde bei SecureLifeLedger insbesondere diese Grenzen korrekt ab: lokaler
  Core Eventbus gegenüber externem Nostr/Marmot-Transport, Geräteidentität
  gegenüber Benutzeridentität, Authentifizierung gegenüber Autorisierung und
  Consent, lokale verschlüsselte Datenhaltung gegenüber Relay-/Cloud-Speicherung,
  Klartextverarbeitung gegenüber verschlüsselter Speicherung und Übertragung
  sowie Plattformhost gegenüber isolierten Community-Plugins. Behandle die
  Nostr/Marmot- und Authentifizierungsimplementierung des ursprünglichen
  LifeLedger-Repositorys als priorisierten Migrationskandidaten, nicht als
  vollständig migriert oder sicherheitsfreigegeben.
- Ändert Copilot eine technische Architektur, Schnittstelle, einen Datenfluss
  oder Zustandsübergang, aktualisiert es alle betroffenen Diagramme im selben
  Pull Request. Ein veraltetes Diagramm gilt als Dokumentationsfehler.
- Speichere Mermaid-Quelltext direkt in Markdown-Codeblöcken mit der
  Sprachkennung `mermaid`. Extern gehostete Bilder dürfen nicht die einzige
  Diagrammquelle sein; SVG/PNG sind nur ergänzende Exporte. Verwende keine
  manuell gezeichneten ASCII-Architekturbäume als Ersatz. Bestehende
  ASCII-Diagramme dürfen ohne Informationsverlust durch Mermaid ersetzt oder
  ergänzt werden.
- Teile komplexe Darstellungen in mehrere verständliche Diagramme. Vermeide
  echte Secrets, private Schlüssel, personenbezogene oder vertrauliche Daten
  und behaupte keine nicht nachgewiesenen Sicherheitsgarantien. Prüfe jedes
  Mermaid-Diagramm mit der repositoryweit eingerichteten Mermaid-Validierung.
