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
