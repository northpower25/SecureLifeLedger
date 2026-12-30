# Wiederverwendungs- und Freigabematrix

Die technische Empfehlung ist von Recht, Security und Maintainer-Freigabe
getrennt. Alle Details und Quellen stehen im
[Legacy-Inventar](legacy-inventory.md) und der
[konsolidierten Migrationsmatrix](LEGACY_MIGRATION_MATRIX.md).
Die vollständige Rechtekette, die Verteilungsfragen und die zusätzliche
Rechtsprüfungs-/Migrationsfreigabespalte stehen im
[Rechtsprüfungsdossier](legal-review-dossier.md).

## Bedeutung

- `REUSE_AS_IS`: technisch unverändert denkbar, **keine** Rechtefreigabe.
- `REFACTOR`: Funktion erhalten, Zuständigkeiten/Grenzen oder Build-Kontext
  wesentlich anpassen.
- `ADAPT`: Fachlogik erhalten, Plattform-/Zielintegration ändern.
- `REIMPLEMENT_ONLY_IF_JUSTIFIED`: nur bei dokumentierter, konkreter
  Ungeeignetheit nachweisen und Legacy-Funktion vergleichbar absichern.
- `BLOCKED` / `UNKNOWN`: Migration derzeit ausgeschlossen bzw. Evidenz fehlt.

| Kandidat | Technische Empfehlung | Rechte-/Lizenzstatus | Security-Status | Maintainer | Begründung und Nachweis |
| --- | --- | --- | --- | --- | --- |
| Eventbus / Nostr / Marmot | REFACTOR | BLOCKED | PENDING INDEPENDENT REVIEW | PENDING | Transport, IPC, externes MDK und native Libraries isolieren; echte Relays und Interoperabilität prüfen. |
| Kopplung / Entkopplung / Widerruf | REFACTOR | BLOCKED | PENDING INDEPENDENT REVIEW | PENDING | Zustände, Autorisierung, Offline-Geräte und Fehlerreihenfolge mit echtem Zwei-Geräte-Host charakterisieren. |
| Wiederkopplung / Epochen | REFACTOR | BLOCKED | PENDING INDEPENDENT REVIEW | PENDING | Reapproval vorhanden; gleichzeitige Änderungen, Neustarts und alte Events prüfen. |
| Outbox / Replay / Konflikte | REFACTOR | BLOCKED | PENDING INDEPENDENT REVIEW | PENDING | Fake-Host-Evidenz vorhanden; persistente Zustellung und echte Relays fehlen. |
| Datenlöschung | REFACTOR | BLOCKED | PENDING INDEPENDENT REVIEW | PENDING | Lokaler Reset vor/nach Widerruf regressionsprüfen; keine Löschgarantie für Relays oder externe Backups. |
| Geräteschlüssel / Lifecycle | REFACTOR | BLOCKED | PENDING INDEPENDENT REVIEW | PENDING | Geräteidentität bleibt vom Benutzerkonto getrennt; DPAPI, Verlust, Rotation und Recovery unabhängig prüfen. |
| Passkeys | ADAPT | BLOCKED | PENDING INDEPENDENT REVIEW | PENDING | Primitive und Windows-Binding erhalten; Browser-, Mobile- und Authenticator-Vertrag separat prüfen. |
| Windows Hello | ADAPT | BLOCKED | PENDING INDEPENDENT REVIEW | PENDING | Native Pfade erhalten; echte Hardware, TPM-/DPAPI-Grenzen und Fehlerfälle prüfen. |
| TOTP | ADAPT | BLOCKED | PENDING INDEPENDENT REVIEW | PENDING | Implementierung erhalten; Replay-/Recovery-Schutz und Faktorwechsel prüfen. |
| Identity Storage / Recovery | REFACTOR | BLOCKED | PENDING INDEPENDENT REVIEW | PENDING | Formate, Backup-/Restore-Verhalten, Lockout und Gerätebindung vollständig abgrenzen. |
| Benutzername / bisherige Anmeldung | UNKNOWN | BLOCKED | UNKNOWN | PENDING | Vollständiger End-to-End-Pfad nicht belegt; nicht neu erfinden oder Funktion ungeprüft entfernen. |

## Nichtfreigabe und Quarantäne

Aktuell hat kein Kandidat `REUSE_AS_IS` und keinen positiven Freigabestatus. Ein
`REFACTOR`- oder `ADAPT`-Vorschlag bedeutet nur, dass vorhandener Code technisch
bevorzugt geprüft wird. Ohne einzeln dokumentierte Rechte-, Security- und
Maintainer-Entscheidung bleiben alle Kandidaten aus produktiven Build- und
Releasepfaden ausgeschlossen.

Issue #8 nennt 90 bestandene und einen übersprungenen Legacy-Test; der
versionierte Legacy-Ausführungsbericht am Referenzcommit meldet dagegen
`323 passed, 5 skipped, 0 failed`. Diese Diskrepanz ist vor der
R0-Phasenentscheidung zu klären.
Beide Angaben dürfen zur Auswahl von Regressionen beitragen, beweisen aber weder
Sicherheit noch native Plattformfunktion; insbesondere Windows-DPAPI bleibt
offen.
