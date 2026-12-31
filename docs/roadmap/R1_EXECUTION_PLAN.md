# R1-Ausführungsplan

## Status und Grenze

**R1 ist nicht gestartet.** ADR 0013 trennt R0-Entwicklungsfreigabe,
R1-Testfreigabe, Legacy-Migrationsfreigabe und Produktiv-/Distributionsfreigabe.
Die technische R0-Basis ist vorbereitet, aber Daniel muss R0 und anschließend
R1 jeweils ausdrücklich für einen konkreten Stand entscheiden.

Die interne technische Charakterisierung zu Issue #30 ist im
[Internal Security Assessment](../security/INTERNAL_SECURITY_ASSESSMENT.md)
konsolidiert. Sie ist `INTERNAL_ASSESSMENT_COMPLETE` für den isolierten
Prüfumfang, ersetzt aber weder die R1-Phasenentscheidung noch den
unabhängigen Security-Review.

## Zulässiger R1-Scope nach separater Freigabe

- isolierte Legacy-Regressionstests mit synthetischen Daten;
- Nostr/Marmot-, Sync-, Geräte-Lifecycle- und Identity-Charakterisierung;
- Identitäts-, Passkey-, TOTP-, Windows-Hello- und DPAPI-Testmatrix;
- minimales baubares Windows-Skeleton;
- kontrollierte Test-Relays und lokale, reproduzierbare CI-Artefakte.

Ausgeschlossen bleiben produktive Legacy-Übernahme, Migrations-, Crypto- oder
Authentifizierungsfreigabe, echte Gesundheitsdaten, öffentlicher Relay-Betrieb,
Distribution und Release.

## Readiness-Matrix

| Voraussetzung | Status | Nachweis und Folgeaktion |
| --- | --- | --- |
| Fixierter Legacy-Commit | `R1_READY` | `LifeLedger@5b703d54...` vollständig gepinnt |
| Isolierte Legacy-Testumgebung | `R1_READY` | Linux-/Windows-Lauf #52675543171 erfolgreich |
| Reproduzierbarer R0-Bootstrap | `R1_READY` | Foundation #52680058539 auf `39a03f2` erfolgreich |
| R1-Nostr/Marmot-/Lifecycle-Baseline | `R1_PLANNED` | Issue #32; synthetische Daten, kontrollierte Relays |
| Identity-/Hardware-Testmatrix | `R1_PLANNED` | Issue #29; Hosttests und reale Hardware getrennt |
| Windows-Skeleton | `R1_PLANNED` | Issue #31; kein Legacy-/Produktcode |
| Kandidatenrechte/Notices | `LATER GATE` | Issue #21; vor relevanter Übernahme oder Distribution |
| Unabhängiger Security-Review | `LATER GATE` | Issue #30; vor kritischer produktiver Integration |
| R0-Phasenentscheidung | `R1_BLOCKED` | Daniels separater Sign-off nach finaler CI |
| R1-Phasenentscheidung | `R1_BLOCKED` | Daniels separate R1-Entscheidung |

## Ausführungsschritte

1. PR-CI und menschlichen Merge für ADR 0013/Gate-Report abschließen.
2. R0 anhand des gemergten Commits separat entscheiden.
3. R1-Scope und zulässige Testdaten separat entscheiden.
4. #32 Regressionstest-Harness und #29 Plattformmatrix umsetzen.
5. #31 Windows-Skeleton getrennt ohne Produktfunktionen bauen.
6. Quarantäne, Dependency Direction und fehlende Fallbacks per CI prüfen.
7. R1-Abschluss nur mit reproduzierbaren Baselines; #21/#30 bleiben vor
   produktiver Integration und Distribution offen.

## Daten- und Sicherheitsgrenze

`.bootstrap/` ist weder Migrationsziel noch Quellmodul. Die spätere Übernahme
eines Kandidaten benötigt einen eigenen PR mit Herkunft, Hash, Lizenz, Notices,
SBOM, Modulgrenze, Threat Model, independentem Review, Kompatibilitäts- und
Abbruchregeln. Bestande Tests belegen keine stillschweigende Formatkompatibilität
oder Produktionssicherheit.

## R1-Issues

- #29: Identity-, Passkey-, TOTP-, Windows-Hello- und DPAPI-Testmatrix
- #30: unabhängiger Security-Review für gewählte Migrationskandidaten
- #31: minimales Windows-Skeleton und Toolchain
- #32: isolierte Nostr/Marmot- und Geräte-Lifecycle-Regression

Diese Issues sind Arbeitspakete beziehungsweise spätere Gates. Ihre Existenz
ist weder R0- noch R1-Freigabe.
