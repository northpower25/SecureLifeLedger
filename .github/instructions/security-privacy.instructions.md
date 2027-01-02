---
applyTo: "**/*.{rs,py,ts,tsx,js,jsx,dart,go,json,yml,yaml,toml}"
---
# Security und Privacy
- Default Deny, Least Privilege, sichere Defaults, Defense in Depth und
  Datenminimierung. Keine eigene Kryptografie; etablierte Bibliotheken und
  belegte Verträge verwenden.
- Authentifizierung, Geräteidentität, Autorisierung, Consent, Capabilities,
  Schlüsselbesitz, Recovery und Audit getrennt modellieren und am tatsächlichen
  Zugriffspunkt erzwingen. Schlüssel, temporäre Klartexte, Metadaten, Backups
  und Widerruf berücksichtigen.
- Negativtests für Verweigerung, Widerruf, Ausfälle, Race Conditions,
  unzulässige Exporte und Plugin-Isolation ergänzen. Nichts Unzuverlässiges
  durch eine Erfolgs- oder Fallbackantwort verdecken.
- Tor, VPN und Messaging benötigen eigene Bedrohungsmodelle für Metadaten,
  DNS-Leaks, Korrelation und Verbindungsabbrüche. Keine pauschalen Anonymitäts-
  oder Zero-Knowledge-Versprechen.
- Plugins erhalten keinen direkten unkontrollierten Zugriff auf Dateien,
  Netzwerk, Secrets oder andere Modul-Daten. Logs und Telemetrie enthalten
  keine Secrets oder sensiblen Inhalte.
- Governance-Gates respektieren; CI und Copilot-Self-Review sind keine
  unabhängige Security-, Rechts-, Release- oder Risikofreigabe.
