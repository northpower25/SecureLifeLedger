---
applyTo: "**/*.{rs,py,ts,tsx,js,jsx,dart,go,json,yml,yaml,toml}"
---
# Security und Privacy
Default Deny, Least Privilege, sichere Defaults, Defense in Depth und Datenminimierung. Keine eigene Kryptografie; etablierte Bibliotheken und angenommene Spezifikationen verwenden. Schlüsselbesitz, Recovery, Backups, Metadaten und temporäre Klartextkopien berücksichtigen.

Authentifizierung, Autorisierung, Consent und Capabilities sind getrennte Prüfungen. Rechte am tatsächlichen Zugriffspunkt erzwingen. Negativtests für Verweigerung, Widerruf, Ausfälle, Race Conditions, unzulässige Exporte und Plugin-Isolation ergänzen.

Plugins erhalten keinen direkten unkontrollierten Zugriff auf Dateien, Netzwerk, Secrets oder andere Modul-Daten. Signaturen und Marketplace-Kennzeichnungen sind keine Sicherheitsgarantie. Fehlende Sandbox-Isolation niemals durch unisolierte Ausführung kompensieren.

Für Tor, VPN und Messaging eigene Bedrohungsmodelle inklusive Metadaten, DNS-Leaks, Korrelationsrisiken und Verbindungsabbrüchen verwenden. Keine pauschalen Anonymitäts- oder Zero-Knowledge-Versprechen. Logs und Telemetrie datensparsam; keine Secrets oder sensiblen Inhalte protokollieren.

Security- und Rechts-Gates gemäß GOVERNANCE.md respektieren; CI und Copilot-Self-Review sind keine unabhängigen Freigaben.
