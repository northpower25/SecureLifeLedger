# Offene Migrationsfragen

1. Welche Lizenz wählen die Maintainer, und sind Legacy-Code, MDK und
   transitive Abhängigkeiten damit vereinbar?
2. Welcher vollständige Benutzername-/Authentifizierungspfad und welche
   gespeicherten Formate existieren tatsächlich? Welche Recovery-Wege?
3. Welche Tests laufen auf echtem Windows mit Hello, Passkeys und sicherem
   Schlüsselspeicher statt Mocks? Welche Hardware wird benötigt?
4. Welche konkreten Event-, Geräte-, Schlüssel- und Datenspeicherversionen
   müssen über Migration und Rückfall hinweg lesbar bleiben?
5. Wie verhalten sich echte Relays und unabhängige Clients bei Offline-Phasen,
   Konflikten, Widerruf, Wiederkopplung und fehlgeschlagenem lokalem Wipe?
6. Wie werden Testdaten, Laufzeitumgebung und gepinnter MDK-Workspace
   reproduzierbar bereitgestellt, ohne personenbezogene Daten zu verwenden?
7. Wer führt Sicherheits- und Lizenzprüfung durch und erteilt die
   dokumentierte Freigabe vor jeder Übernahme?

Siehe [Inventar](legacy-inventory.md), [Matrix](reuse-matrix.md) und
[Verträge](compatibility-contracts.md). Bis zur Beantwortung bleiben die
entsprechenden Nachweise und Übernahmen offen.
