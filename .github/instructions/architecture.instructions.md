---
applyTo: "**/*.{rs,py,ts,tsx,js,jsx,dart,go,json,yml,yaml,toml,md}"
---
# Architektur und Migration
Prüfe docs/architecture/system-overview.md, docs/adr/, docs/threat-model/initial-threat-model.md und tatsächliche Implementierungen. Der leere Rust-Workspace ist keine fertige Architektur. Windows Desktop ist erstes Ziel, weitere Plattformen sind nicht automatisch verfügbar.

Trenne Geräte- und Benutzeridentität, Authentifizierung, Autorisierung, Consent, Capabilities, Audit und Schlüsselbesitz. Trenne lokalen Eventbus von externem Nostr/Marmot-Transport, Klartextverarbeitung von verschlüsselter Speicherung und lokales System von Relays/Cloud. Community-Plugins sind nicht vertrauenswürdig und dürfen Host-Enforcement nicht umgehen.

VitaFabric bleibt für gesundheitsbezogene FHIR-/Provenienz-Verträge zuständig, soweit durch angenommene Entscheidungen bestätigt; allgemeine Dateien, Messaging und Passwörter benötigen eigene geeignete Verträge. LifeWeaver/AI ist optional. Nicht alle Module benötigen dieselbe Schlüssel-, Speicher- oder Sync-Architektur.

Vor Legacy-Übernahme docs/migration/legacy-inventory.md und reuse-matrix.md prüfen; Lizenz, Sicherheit und Kompatibilität separat bewerten. Protokoll- und Speicheränderungen versionieren und Migration dokumentieren. Nur dauerhafte wesentliche Architekturabweichungen zur menschlichen ADR-Entscheidung eskalieren.
