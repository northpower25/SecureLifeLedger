# Mitwirken

SecureLifeLedger ist derzeit ein R0-Fundament ohne implementierte
Produktfunktionen. Die verbindliche Produktrichtung ist jedoch bereits
festgelegt: unabhängig und Local-first, mit Windows Desktop als erstem Ziel,
Offlinefähigkeit und Nostr als vorgesehener Richtung für Kommunikation und
Synchronisation; eine verpflichtende Cloud oder ein zentrales Benutzerkonto
sind nicht vorgesehen. Diese Vision ist von noch nicht implementierten
Funktionen und offenen technischen Einzelentscheidungen zu unterscheiden.
Beiträge sollen die festgelegte Richtung nachvollziehbar umsetzen; Vorschläge
für zusätzliche Funktionen sind keine Zusagen für eine Umsetzung.

## Vor einem Beitrag

1. Suche in den offenen Issues nach einem passenden Eintrag. Für größere
   Änderungen erstelle zunächst einen Vorschlag und diskutiere Umfang,
   Abhängigkeiten und Risiken, bevor du mit der Implementierung beginnst.
2. Veröffentliche keine vertraulichen Daten und keine Details zu einer
   vermuteten Sicherheitslücke in einem öffentlichen Issue oder Pull Request.
   Nutze dafür das Verfahren in [SECURITY.md](SECURITY.md).
3. Lies vor Architektur-, Produkt-, Lizenz- oder Releaseentscheidungen die
   verbindlichen Rollen, Statusübergänge und Reviewgrenzen in
<<<<<<< HEAD
   [GOVERNANCE.md](GOVERNANCE.md). Wesentliche Architekturentscheidungen
   benötigen eine versionierte ADR und die dokumentierte menschliche
   Entscheidung; die
   [Entscheidungsvorlage](docs/governance/decision-signoff-template.md)
   unterstützt ADR-, Phasen- und Releaseentscheidungen.
=======
   [GOVERNANCE.md](GOVERNANCE.md). RFCs und ADRs folgen den dortigen
   Freigaberegeln und verwenden die
   [Entscheidungs- und Sign-off-Vorlage](docs/governance/decision-signoff-template.md).
   R0-Gates verwenden die
   [versionierte Maintainer-Sign-off-Vorlage](docs/governance/r0-maintainer-signoff-template.md);
   `CONDITIONAL` erfüllt kein verpflichtendes Gate automatisch.
>>>>>>> origin/main
4. Beachte den [Verhaltenskodex](CODE_OF_CONDUCT.md). Bei Fragen zu
   Lizenzierung und vorhandenen Altbeständen lies
   [die Lizenzierungsnotiz](docs/architecture/licensing.md).

## Änderungen einreichen

- Erstelle einen beschreibenden Branch und halte Änderungen klein und
  thematisch zusammenhängend.
- Schreibe Änderungen und Dokumentation auf Deutsch. Quellcode-Bezeichner,
  technische Fehlermeldungen und etablierte Fachbegriffe dürfen in ihrer
  üblichen Sprache bleiben.
- Vermeide nicht angeforderte Abhängigkeiten. Begründe notwendige neue
  Abhängigkeiten im Pull Request, einschließlich Zweck und Auswirkungen auf
  Wartung und Sicherheit.
- Verwende für geeignete Architektur- und Ablaufdarstellungen den dokumentierten
  [Mermaid-Standard](docs/contributing/mermaid-diagrams.md) und aktualisiere
  betroffene Diagramme bei Architekturänderungen im selben Pull Request.
- Ergänze passende Tests, wenn du später Verhalten einführst oder änderst.
  Behaupte keine Tests, Builds oder Prüfungen, die du nicht ausgeführt hast.
- Öffne einen Pull Request mit `.github/PULL_REQUEST_TEMPLATE.md` als
  Orientierung. Beschreibe Ziel, Umfang, Risiken und Prüfergebnisse. Verlinke
  das Issue, sofern eines besteht.
- Warte die für den PR relevanten Prüfungen ab. Für normale Dokumentations- und
  Entwicklungs-PRs genügt die erfolgreiche relevante CI zusammen mit dem
  menschlichen Merge durch den Maintainer; ein zusätzliches formales
  Sign-off-Dokument oder eine zweite Person ist nicht erforderlich.
- Ein normaler Merge ist keine Lizenzfreigabe und ersetzt keine qualifizierte
  Prüfung von Rechten an eingebrachtem Material.
- Trenne bei Governance-Nachweisen Dokumententwurf, PR-Merge,
  Maintainer-Beschluss und unabhängige Prüfung. Ein Merge oder bestandene CI
  ersetzt keinen menschlichen Sign-off.
- Markiere eine nicht verfügbare unabhängige Prüfung als `BLOCKED` oder
  `PENDING INDEPENDENT REVIEW`, wenn sie an dem tatsächlich einschlägigen
  Sicherheits-, Release- oder Rechts-Gate verlangt wird. Solche Status
  dürfen nicht pauschal für normale PRs erfunden werden. Copilot-Nachweise oder
  mehrere KI-Durchläufe ersetzen keinen erforderlichen menschlichen Reviewer.

## Entscheidungen und Umfang

Die Roadmap in `docs/roadmap/ROADMAP.md` beschreibt die vorläufigen Phasen. Der
priorisierte Backlog in `docs/roadmap/backlog.md` dient als Vorschlag für
Issues; Einträge dort sind nicht automatisch GitHub-Issues. Änderungen am
Produktumfang, an Architekturentscheidungen und an der Lizenzierung benötigen
eine nachvollziehbare Diskussion und eine dokumentierte Maintainer-Entscheidung.
Eine Änderung der verbindlichen Produktrichtung erfordert ebenfalls einen
ausdrücklichen, dokumentierten Beschluss und die Aktualisierung der betroffenen
Vision- und Planungsdokumente.

In der aktuellen R&D-Phase kann der einzelne menschliche Maintainer normale
Entwicklungsarbeiten über den PR-Merge freigeben. Das ist keine unabhängige
Sicherheits-, Lizenz- oder Produktivfreigabe. Wesentliche Architektur-, R0-/R1-
und Releaseentscheidungen benötigen die in `GOVERNANCE.md` beschriebenen,
jeweils standbezogenen menschlichen Entscheidungen. Die qualifizierte
Rechtsprüfung aus [Issue #21](https://github.com/northpower25/SecureLifeLedger/issues/21)
bleibt verpflichtend.

## GitHub-Schutzregeln

Die empfohlenen Schutzregeln und die für ihre Einrichtung zuständige Rolle
sind in [GOVERNANCE.md](GOVERNANCE.md) dokumentiert. Diese Datei ändert keine
Repository-Einstellungen. Fehlende Prüfungen dürfen nicht als bestanden
dargestellt werden.
