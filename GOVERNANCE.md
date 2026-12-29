# Governance

## Projektstand und Zuständigkeiten

SecureLifeLedger ist ein leeres R0-Fundament. Es gibt derzeit keine
beschlossenen Produktfunktionen, formelle Organisation oder festgelegten
Wahl- und Abstimmungsverfahren. Maintainer, die Repository-Schreibrechte
besitzen, betreuen Beiträge und treffen vorläufige Projektentscheidungen.
Die jeweils aktuellen Zuständigkeiten ergeben sich aus den im Repository
sichtbaren GitHub-Berechtigungen und Maintainerprofilen; diese Datei benennt
keine einzelnen Personen.

## Entscheidungen

Änderungen sollen in Issues und Pull Requests mit Ziel, Alternativen,
Abhängigkeiten und Risiken diskutiert werden. Maintainer dokumentieren
wesentliche Entscheidungen und deren Begründung im einschlägigen Issue,
Pull Request oder einer passenden Architekturdatei. Bei ungelösten
Meinungsverschiedenheiten entscheiden die Maintainer nach Abwägung der
nachvollziehbaren Argumente; dies ist kein formelles Abstimmungsrecht.

Neue Produktanforderungen, Architekturgrundsätze und Lizenzentscheidungen
benötigen eine explizite Maintainer-Entscheidung. Für die offene
Lizenzentscheidung gilt zusätzlich
[`docs/architecture/licensing.md`](docs/architecture/licensing.md).

## Review- und Branch-Schutzempfehlungen

Diese Empfehlungen beschreiben eine gewünschte GitHub-Konfiguration. Sie
ändern keine Einstellungen. **Ein Repository-Administrator mit ausreichenden
GitHub-Rechten muss sie in den Repository-Regeln bzw. Branch-Protection-
Einstellungen einrichten und regelmäßig prüfen.** Contributors können diese
Einstellungen nicht durch Dokumentation oder Pull-Request-Zusagen ersetzen.

Für den Standardbranch wird empfohlen:

- Änderungen ausschließlich über Pull Requests einfließen zu lassen.
- Mindestens ein zustimmendes Review einer anderen Person zu verlangen und
  nach neuen Commits veraltete Freigaben zu verwerfen. Wo verfügbar, sollten
  Autorinnen und Autoren eigene Änderungen nicht selbst freigeben.
- Erforderliche Statusprüfungen nur dann einzutragen, wenn die zugehörigen
  CI-Prüfungen tatsächlich eingerichtet sind. Die Namen der Checks müssen
  exakt den von GitHub gemeldeten Statusnamen entsprechen. In R0 gibt es noch
  keine festgelegten Pflichtprüfungen; keine Statusnamen erfinden oder als
  vorhanden voraussetzen.
- Den Merge bei fehlgeschlagenen oder ausstehenden Pflichtprüfungen sowie bei
  ungelösten Review-Unterhaltungen zu verhindern, sofern diese GitHub-Optionen
  verfügbar sind.
- Force-Pushes und das Löschen des geschützten Standardbranchs zu verbieten.
- Ausnahmen auf ausdrücklich berechtigte Administratoren zu begrenzen und
  diese nicht als normalen Beitragsweg zu verwenden.

Vor einer Verschärfung müssen Maintainer sicherstellen, dass notwendige Checks
verlässlich laufen und kein Check ohne Prüfungsergebnis als bestanden gilt.
Unabhängig von der Konfiguration sollen Contributors keine Schutzregeln
umgehen.

## Umgang mit Projektressourcen

Repository-Zugriffe und GitHub-Einstellungen verwalten die berechtigten
Repository-Administratoren. Änderungen an Berechtigungen, Branch-Regeln oder
GitHub-Sicherheitsfunktionen müssen nachvollziehbar und auf das erforderliche
Maß beschränkt sein. Sicherheitsmeldungen werden gemäß [SECURITY.md](SECURITY.md)
privat behandelt.

## Vorläufiges Versions- und Releasekonzept

Dieses Konzept ist vorläufig; es begründet keine Zusage, dass oder wann ein
Release erscheint. Solange das Projekt vor Version 1.0 ist, ist das
vorgesehene Schema `0.MINOR.PATCH` (zum Beispiel `0.1.0`). Änderungen an
öffentlichen Schnittstellen oder Datenformaten können innerhalb der
0.x-Reihe inkompatibel sein und müssen in den Release-Notizen ausdrücklich
benannt werden. Patch-Releases (`0.MINOR.PATCH+1`) sind für
Fehlerkorrekturen ohne beabsichtigte inkompatible Änderung vorgesehen; auch
dort sind tatsächlich festgestellte Abweichungen zu dokumentieren. Vor einer
stabilen Version 1.0 sind Kompatibilitätszusagen immer auf die für die
betroffene Version ausdrücklich dokumentierten Schnittstellen und Formate
beschränkt. Version 1.0 erfordert einen gesonderten Maintainer-Beschluss mit
definierten Stabilitätszusagen.

Für jeden Release müssen Release-Notizen mindestens enthalten:

- unterstützte Windows-Versionen und die verwendete Testbasis;
- unterstützte Datenformate, Migrations- und Upgradepfade sowie bekannte
  Einschränkungen;
- den Kompatibilitätsstatus öffentlicher Schnittstellen und – sobald
  vorhanden – des Plugin-SDK;
- enthaltene Änderungen, bekannte Probleme und relevante Sicherheits- sowie
  Lizenzhinweise.

Ein Release-Tag verwendet das Präfix `v` und die Versionsnummer, etwa
`v0.1.0`. Tags werden nur nach Freigabe als unveränderliche,
annotierte Git-Tags auf den geprüften Commit gesetzt; veröffentlichte Tags
werden weder verschoben noch wiederverwendet. Vorabversionen können als
`v0.MINOR.PATCH-rc.N` markiert werden und sind ausdrücklich keine stabilen
Releases.

Vor einer öffentlichen Freigabe müssen alle folgenden Gates erfüllt sein:

1. **Freigabe:** Maintainer prüfen Umfang und Release-Notizen und dokumentieren
   die ausdrückliche Freigabe des konkreten Kandidaten.
2. **Tests und Build:** Die für den Umfang festgelegten automatisierten
   Prüfungen bestehen; ein sauberer Checkout und der unterstützte
   Windows-Build sind geprüft. Regressions- und Migrationstests müssen
   relevante Daten- und Upgradepfade abdecken. Fehlende oder nicht
   eingerichtete Checks dürfen nicht als bestanden dargestellt werden.
3. **Sicherheit:** Ein Release-bezogenes Sicherheitsreview ist dokumentiert;
   Befunde sind bewertet. Blockierende Befunde müssen vor Freigabe behoben
   sein. Nicht blockierende Restrisiken müssen ausdrücklich dokumentiert und
   durch Maintainer akzeptiert sein. Dies legt keine Reaktionsfrist für
   eingehende Meldungen fest.
4. **Lizenzierung:** Die Projektlizenz ist ausdrücklich beschlossen; Rechte
   und Lizenzhinweise für enthaltenen Legacy-Code und Drittkomponenten sind
   geprüft, und erforderliche Lizenztexte sowie Hinweise liegen bei. Bei
   ungeklärten Rechten wird der betroffene Inhalt ausgeschlossen oder die
   Freigabe gestoppt.

Das Setzen eines Tags oder das Erstellen eines Releases löst nach diesem
Konzept **kein automatisches Deployment** aus. Eine Veröffentlichung oder
Verteilung erfordert einen separaten, ausdrücklichen Maintainer-Schritt und
eine dokumentierte Prüfung des tatsächlich bereitzustellenden Artefakts.
Dieses Konzept richtet keine GitHub-Actions- oder Deployment-Einstellungen
ein.

## Überarbeitung

Mit wachsender Mitwirkung sollen Maintainer prüfen, ob ein transparenteres
Entscheidungsmodell, dokumentierte Rollen, Vertretung und ein Verfahren für
Interessenkonflikte erforderlich sind. Eine solche Änderung wird öffentlich
diskutiert und mit ihrer Begründung dokumentiert.
