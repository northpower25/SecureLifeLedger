# Nostr/Marmot- und Geräte-Lifecycle-Regression

## Zweck und Grenze

Diese Matrix charakterisiert ausschließlich den gepinnten Legacy-Stand
`LifeLedger@5b703d54cab68a9f6ce818089e83441fe1c48a2e`. Sie implementiert keinen
neuen Sync, übernimmt keinen Legacy-Code in einen produktiven Buildpfad und
betreibt kein Relay. Die verbindlichen Fälle stehen in
[`nostr-lifecycle-regression-manifest.json`](nostr-lifecycle-regression-manifest.json).

Die Tests verwenden zwei synthetische Geräteidentitäten und den vorhandenen
Legacy-Fake-Host. Relay-Zustellung, Duplikate, Verzögerung, Outbox und
Wiederaufnahme werden nur insoweit bewertet, wie sie der Referenztest
tatsächlich ausführt. `identity-regression.json` und
`nostr-lifecycle-regression.json` werden aus dem aktuellen JUnit-Lauf erzeugt;
fehlende Zuordnung ist `NOT_RUN`, niemals `PASS`.

## Ausführung

```text
python scripts/legacy_bootstrap.py
```

Linux und Windows führen denselben Legacy-Test `backend/tests/test_nostr_sync.py`
in getrennten, isolierten Umgebungen aus. Die CI-Artefakte enthalten zusätzlich
`nostr-lifecycle-regression.json`, `legacy-tests.xml` und den Commit-Nachweis.

## Sicherheitsbefunde

- Manipulierte, nicht autorisierte, doppelte und widerrufene Zustände werden
  durch die zugeordneten Negativtests geprüft.
- Der Referenzstand **ignoriert** unbekannte Transporttypen statt sie sicher
  abzulehnen (`SYNC-008`). Das ist ein offener Befund, kein PASS.
- Ein Offline-Gerät oder bereits exportierter Klartext kann nicht rückwirkend
  gelöscht werden; diese Grenze ist kein Testfehler.
- Keine Testausgabe begründet Rechte-, Security-, Produktions- oder
  Distributionsfreigabe. Diese Gates bleiben `BLOCKED` bzw. `PENDING INDEPENDENT
  REVIEW`.

## Abgrenzung der Testdouble-Evidenz

Der Fake-Host steuert Zustellung und Fehler für reproduzierbare Regressionen.
Er ersetzt nicht die Integritäts-, Authentizitäts-, Geräte- oder
Widerrufsprüfungen des Legacy-Codes. Echte Relay-Interoperabilität,
Hardwareverlust und rückwirkende Löschung bleiben offen und werden nicht
simuliert als bestanden ausgegeben.
