# Architekturentscheidungen (ADR)

ADRs halten konkrete Architektur- und Produktentscheidungen nachvollziehbar
fest. RFCs untersuchen vor einer Entscheidung breitere Alternativen. Status,
Übergänge, Freigaberollen und Widerruf sind zentral in
[`../../GOVERNANCE.md`](../../GOVERNANCE.md) geregelt. Für neue Einträge ist die
[`Entscheidungs- und Sign-off-Vorlage`](../governance/decision-signoff-template.md)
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

Vor Einführung des verbindlichen Sign-off-Prozesses vorhandene
`Accepted`-Einträge bleiben als dokumentierter Bestand erhalten. Ihr bisheriger
Status beweist nicht allein die für eine neue Umsetzung oder Freigabe
erforderliche Ratifizierung; diese wird nach der aktuellen Governance
nachvollziehbar ergänzt. Ein neuer oder geänderter ADR erhält die nächste
eindeutige Nummer.
