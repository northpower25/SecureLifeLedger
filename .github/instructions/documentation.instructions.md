---
applyTo: "**/*.md"
---
# Dokumentation für Einsteiger und Experten
Dokumentation ist Bestandteil jeder relevanten Lieferung und wird im selben PR
mit Code und Verhalten synchronisiert. Standardsprache ist Deutsch; Fachbegriffe
bei erster Verwendung erklären.

## Zwei Ebenen
- **Einsteiger:** Zweck, Voraussetzungen, Schritte, Datenverarbeitung, Erfolg,
  Fehlerbehebung, Grenzen und sichere Rückgängigmachung.
- **Experten:** Komponenten, APIs/Verträge, Datenflüsse, Trust Boundaries,
  Authentifizierung, Autorisierung, Consent, Schlüssel, Offline-/Fehlermodi,
  Backup/Restore, Tests und Restrisiken.

## Nachweise und Grafiken
- Status klar trennen: implementiert und geprüft, implementiert aber ungeprüft,
  Entwurf, geplant oder offen. Keine unbewiesenen Zertifizierungs- oder
  Sicherheitsversprechen.
- Mermaid nur wenn es Verständnis verbessert; jeder Grafik Titel, Zweck,
  verständliche Labels und relevante Fehler-/Offlinepfade geben. Quelltext mit
  Sprachkennung `mermaid`.
- Sichtbare UI nur mit echten, synthetischen Screenshots belegen; Mockups als
  Konzept kennzeichnen. Alternativtexte und Bildunterschriften ergänzen.
- Aus passenden README-/docs-Einstiegen verlinken und interne Links sowie
  Mermaid mit den Repository-Prüfungen validieren. Für triviale Änderungen
  keine dekorative Dokumentationszeremonie.
