# Architekturentscheidungen (ADR)

ADRs halten konkrete Architektur- und Produktentscheidungen nachvollziehbar
fest. RFCs untersuchen vor einer Entscheidung breitere Alternativen. Status,
Übergänge, Entscheidungsrollen und Widerruf sind zentral in
[`../../GOVERNANCE.md`](../../GOVERNANCE.md) geregelt. Für neue Einträge ist die
[`Entscheidungsvorlage`](../governance/decision-signoff-template.md)
zu verwenden.

## Bestand

| Nummer | Titel | Dokumentierter Status |
| --- | --- | --- |
| 0001 | Windows-first und mehrplattformig | `Accepted` |
| 0002 | Local-first und Offline-Betrieb | `Accepted` |
| 0003 | Nostr als verpflichtende Integrationsebene | `Accepted` |
| 0004 | Unabhängiges Open Source ohne Pflichtkonto oder Cloud | `Accepted` |
| 0005 | Plattform/Client mit Tauri 2 und Web UI | `Proposed` |
| 0006 | Rust Core | `Proposed` |
| 0007 | Verschlüsselte SQLite plus getrennte Blobs | `Proposed` |
| 0008 | Nostr und Marmot-Migration | `Proposed` |
| 0009 | Identität und Authentifizierung | `Proposed` |
| 0010 | Wasmtime und WIT-Plugin-Sandbox | `Proposed` |
| 0011 | Kryptografie und Post-Quanten-Schutz | `Proposed` |
| 0012 | Backup, Recovery und Widerruf | `Proposed` |
| 0013 | R0-/R1-Scope und phasenbezogene Lizenzfreigaben | `Accepted` |

Vor Einführung des aktuellen Entscheidungsprozesses vorhandene
`Accepted`-Einträge bleiben als dokumentierter Bestand erhalten. Eine
wesentliche neue Architekturentscheidung erhält eine versionierte ADR und
einen dauerhaften menschlichen Entscheidungsnachweis; normale Entwicklungs-PRs
benötigen kein zusätzliches Sign-off-Formular. Ein neuer oder geänderter ADR
erhält die nächste eindeutige Nummer.
