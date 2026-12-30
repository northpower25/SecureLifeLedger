# Sicherheitsrichtlinie

## Sicherheitslücke melden

Bitte melde vermutete Sicherheitslücken **nicht** in einem öffentlichen Issue,
Pull Request oder einer Diskussion und veröffentliche dort keine
Angriffsschritte, betroffenen Daten oder Exploit-Details.

1. Öffne auf der GitHub-Seite dieses Repositorys **Security** und dann
   **Report a vulnerability**, um ein privates GitHub Security Advisory zu
   erstellen. Falls die Funktion nicht verfügbar ist, verwende die im
   GitHub-Maintainerprofil angegebene Kontaktmöglichkeit. Sende auch über
   diesen Fallback keine Details über einen öffentlichen Kanal.
2. Gib im privaten Bericht eine kurze Beschreibung, betroffene Versionen
   oder Revisionen (soweit bekannt), Auswirkungen und nachvollziehbare
   Reproduktionsschritte an. Teile nur die für die Untersuchung nötigen
   Informationen.
3. Warte auf eine private Rückmeldung, bevor du die Informationen weitergibst
   oder öffentlich machst. Bitte verwende den privaten Kanal auch für
   ergänzende Details.

Es werden keine Reaktions- oder Behebungsfristen zugesagt. Eine Meldung ist
keine Bestätigung, dass die Schwachstelle besteht oder behoben wurde.

## Umfang und unterstützte Versionen

Das Projekt befindet sich im R0-Fundament und hat derzeit keine veröffentlichten
Produktversionen oder produktiven Funktionen als unterstützte Angriffsfläche
festgelegt. Wenn sich dieser Stand ändert, werden Umfang und unterstützte
Versionen hier konkretisiert.

## Umgang mit Berichten

Maintainer sollen Zugriff und Weitergabe auf diejenigen beschränken, die den
Bericht zur Prüfung benötigen, den Eingang möglichst über denselben privaten
Kanal bestätigen und eine koordinierte Veröffentlichung abstimmen. Keine
vertraulichen Meldedetails in öffentliche Issues, Commits oder
Pull-Request-Beschreibungen kopieren.

## Sperrung, Neubewertung und Freigabe

Ein plausibler kritischer Befund oder ein Sicherheitsvorfall stoppt die
betroffene Implementierung, Freigabe oder Verteilung. Der Maintainer führt die
Triage und dokumentiert vertraulich betroffenen Stand, Auswirkung, dringend
nötige Sperrmaßnahmen und Verantwortliche. Öffentliche Nachweise werden erst
nach einer koordinierten Entscheidung veröffentlicht.

Die Wiederaufnahme erfordert eine dokumentierte Neubewertung, die Behebung oder
ausdrückliche Risikoentscheidung sowie die dafür vorgesehene menschliche
Entscheidung nach [`GOVERNANCE.md`](GOVERNANCE.md). Copilot kann Analyse, Tests und Empfehlungen
liefern, ist aber kein unabhängiger Reviewer und darf weder Risiken akzeptieren
noch ein Security-Gate freigeben. Ist für eine Produktiv- oder
Sicherheitsfreigabe ein unabhängiger Review vorgeschrieben und fehlt er, bleibt
der Status `BLOCKED` oder `PENDING INDEPENDENT REVIEW`, nicht `PASS`.
