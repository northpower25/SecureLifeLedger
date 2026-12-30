# Isolierte Legacy-Testumgebung

## Zweck und Freigabegrenze

Dieser Prüfpfad testet ausschließlich den Lesestand
`northpower25/LifeLedger` am Commit
`5b703d54cab68a9f6ce818089e83441fe1c48a2e`. Er kopiert keinen Legacy-Code in
produktive Manifeste oder Build-Pfade des Zielrepositories. Rechte-,
Lizenz- und unabhängige Security-Freigaben bleiben `BLOCKED` bzw.
`PENDING INDEPENDENT REVIEW`.

## Befehl

```text
python scripts/legacy_bootstrap.py
```

Zuvor müssen die Linux- bzw. Windows-Voraussetzungen aus
[TOOLCHAIN.md](../development/TOOLCHAIN.md) erfüllt sein. Der Aufruf:

1. prüft den vollständigen Preflight;
2. lädt genau das gepinnte Quellarchiv herunter;
3. verifiziert dessen SHA-256 und entpackt sicher in `.bootstrap/`;
4. erzeugt `.bootstrap/legacy/venv`;
5. installiert ausschließlich die Hash-Lockfiles in diese venv;
6. baut SQLCipher `4.17.0`, OpenSSL `3.0.13` und `sqlcipher3 0.6.3`;
7. importiert Standardsqlite und lädt das SQLCipher-Binding über den
   gepinnten Legacy-Loader;
8. prüft Binding, Version, Provider, Inventar und statische Linux-Bindung;
9. erstellt und verschlüsselt eine Datei und beweist, dass sie ohne oder mit
   falschem Schlüssel nicht gelesen werden kann;
10. führt die priorisierten Dateien aus.

Das wirksame Python wird nach der Installation nochmals mit `sys.prefix`
gegen die lokale venv geprüft. Ein globaler Import und ein bloßer
`import sqlcipher3` gelten nicht als Erfolg.

## Testumfang und Ergebniszustände

Der Linux- und Windows-Workflow führen genau diese Dateien aus:

```text
backend/tests/test_identity_store.py
backend/tests/test_passkey_verification.py
backend/tests/test_windows_login.py
backend/tests/test_nostr_sync.py
```

Für Issue #29 wird die Auswahl durch
[`identity-regression-manifest.json`](identity-regression-manifest.json)
getrieben. Sie erweitert die Baseline um die vorhandenen Passkey-/Hello-
Challenge-, Windows-DPAPI-, Backup-/Recovery- und ausgewählten API-Tests.
Damit bleiben Identity und Session-Negativfälle reproduzierbar, ohne neue
Legacy-Implementierung in SecureLifeLedger zu übernehmen. Die verbindliche
Bewertung und Zustandsdefinition steht in
[`IDENTITY_TEST_MATRIX.md`](IDENTITY_TEST_MATRIX.md).

JUnit-Nachweise liegen lokal unter
`.bootstrap/legacy/legacy-tests.xml`; der technische und plattformbezogene
Verlauf steht in `legacy-summary.json`, die je Test-ID bewertete Evidenz in
`identity-regression.json` und `nostr-lifecycle-regression.json`. Die
SYNC-/DEV-Zuordnung steht in
[`NOSTR_LIFECYCLE_TEST_MATRIX.md`](NOSTR_LIFECYCLE_TEST_MATRIX.md). Nur tatsächlich ausgeführte Tests sind
`PASS` oder `FAIL`. `SKIP` braucht den von pytest gemeldeten Plattformgrund.
Fehlende Pflichtabhängigkeiten oder fehlendes SQLCipher sind `BLOCKED`, niemals
`SKIP` und niemals ein Ersatz durch unverschlüsseltes SQLite.

Der lokale Linux-Nachweis vom 2026-12-29 für den Referenzcommit, Python
3.12.3, SQLCipher 4.17.0, `sqlcipher3 0.6.3` und OpenSSL 3.0.13 ergab
**90 PASS, 0 FAIL, 1 SKIP** in 177,893 Sekunden. Der Skip war
`test_identity_state_uses_windows_user_protection` mit dem Grund
`Requires Windows DPAPI`. Das entspricht dem 90/1-Baseline-Umfang; der frühere
323/5-Bericht im Legacy-Stand umfasst dagegen eine andere, größere Suite.

## Windows-Abdeckung

Der `windows-2022`-Job baut dieselbe SQLCipher-Kette mit Visual Studio 2022 und
führt die vier priorisierten Dateien aus. Windows-DPAPI- und
Identity-Storage-Pfade, die Python und das Betriebssystem tatsächlich
bereitstellen, werden damit getrennt sichtbar.

Der Windows-Lauf
[#52641724995](https://github.com/northpower25/SecureLifeLedger/actions/runs/52641724995)
belegte Python 3.12.3/AMD64, das native
`_sqlite3.cp312-win_amd64.pyd`, OpenSSL 3.0.13 und die Hashübereinstimmung der
geladenen `libcrypto-3-x64.dll`. Der dortige `sqlcipher_preflight.py` war daher
erfolgreich. Nur der anschließende Smoke-Test scheiterte, weil er
`sqlcipher3.dbapi2` direkt importierte und damit den vorhandenen
`lifeledger.sqlcipher_driver` umging. Dieser Loader registriert die gepinnte,
unter `LIFELEDGER_SQLCIPHER_CRYPTO_DLL` konfigurierte DLL ausschließlich für
den Python-Prozess mit `os.add_dll_directory`. Der direkte Import konnte die
transitive OpenSSL-DLL deshalb unter CPython 3.12 nicht finden.

Der Smoke-Test verwendet nun denselben Loader wie die Legacy-Laufzeit und
testet zusätzlich den Standard-`sqlite3`-Import sowie die Ablehnung eines
fehlenden und eines falschen Schlüssels. Die Laufzeitkonfiguration fällt
weiterhin geschlossen aus, wenn die konfigurierte DLL fehlt, mehrere oder
andere DLLs geladen werden, der Inventar-Hash abweicht oder Version,
Provider, Plattform und Python-ABI nicht passen. Es wird weder eine DLL
ungeprüft kopiert noch auf Standardsqlite als verschlüsselte Speicherung
zurückgegriffen.

Der korrigierte Lauf
[#52675543171](https://github.com/northpower25/SecureLifeLedger/actions/runs/52675543171)
belegte beide Jobs auf demselben Commit `0c4346b` erfolgreich. Linux- und
Windows-Artefakte wurden erzeugt. Der relevante Skript-, Toolchain- und
Workflowstand wurde bis `main` `39a03f2` nicht verändert. Damit ist G0-08
technisch bestanden; reale Hello-/TPM-/DPAPI-Hardwarefälle bleiben getrennt
`NOT_RUN`.

Windows Hello und hardwaregebundene Passkeys sind nicht allein durch einen
gehosteten Runner nachgewiesen. Unter Daniel verbleiben diese manuellen Fälle:

1. Windows Hello auf einem unterstützten Gerät mit TPM und konfiguriertem
   Benutzer registrieren und eine Anmeldung positiv bestätigen.
2. Abgelehnte Biometrie, PIN-Abbruch und gesperrtes Gerät negativ testen.
3. Einen hardwaregebundenen Authenticator für Passkeys registrieren, verwenden,
   entfernen und erneut ablehnen lassen.
4. DPAPI-Daten nach Abmeldung, Neustart und unter einem anderen Windows-Konto
   auf denselben bzw. isolierten Zugriff prüfen.
5. Hardwarewechsel oder verlorenen Gerätedatenträger als Recovery-Grenze
   dokumentieren.

Die manuellen Fälle bleiben `NOT_RUN` bis Daniel sie mit Gerät, Windows-Version,
Datum und Prüfer anhand der
[`IDENTITY_MANUAL_EVIDENCE_TEMPLATE.md`](IDENTITY_MANUAL_EVIDENCE_TEMPLATE.md)
protokolliert. Der zusätzliche Test des authentifizierten Fallbacks bei
wiederholten Fehlversuchen ist am Referenzcommit nicht belegt und wird nicht
simuliert, sondern als `AUTH-004 = NOT_IMPLEMENTED` offen ausgewiesen.

## Fail-Closed-Negativfälle

Die Tests in `scripts/bootstrap.test.mjs` weisen Nicht-Null-Exits für falsche
Node- und Python-Versionen, fehlende Werkzeuge und Lockfiles, fehlende native
Abhängigkeiten, manipulierten Archiv-Hash, fehlendes `sqlcipher3` sowie
fehlgeschlagene npm-Installation nach. Das SQLCipher-Buildskript des
Legacy-Stands prüft zusätzlich die Hashes seiner drei nativen
Quellarchive.

`action_required` an einem GitHub-Workflow bedeutet ausstehende
Maintainer-Freigabe und ist weder `PASS` noch `FAIL`. Die oben genannte
abgeschlossene Regression ist davon unabhängig und enthält tatsächlich
ausgeführte Linux- und Windows-Jobs.
