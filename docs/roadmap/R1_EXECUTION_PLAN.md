# R1-Ausführungsplan

## Ziel und Abnahme

R1 erzeugt keine Produktfreigabe. Ziel ist eine isolierte, reproduzierbare
Charakterisierung des priorisierten Legacy-Verhaltens und ein startbares
Windows-Skeleton. Der Plan beginnt erst nach ausdrücklichem R0-Sign-off.

### Diagramm: R1-Arbeitspakete und Nachweise

Das Diagramm ist **geplant**. Durchgezogene Kanten sind Abhängigkeiten;
gestrichelte Kanten kennzeichnen parallel mögliche Nachweise. Kein Knoten
stellt eine bereits implementierte R1-Komponente dar.

```mermaid
flowchart LR
  Env["1. Legacy-Testumgebung<br/>isolieren"]
  Sync["2. Nostr/Marmot-Baseline"]
  Life["3. Geräte-Lifecycle-Matrix"]
  Auth["4. Authentifizierungs-Baseline"]
  Win["5. Windows-Skeleton<br/>und Toolchain"]
  CI["6. CI-Integration"]
  Accept["7. R1-Abnahmebericht"]
  Env --> Sync --> Life
  Env --> Auth
  Env --> Win
  Life --> CI
  Auth --> CI
  Win --> CI
  CI --> Accept
  Sync -. "Fixtures und Konfliktmodelle" .-> Auth
  Auth -. "Shared Session/Identity boundaries" .-> Life
```

## 1. Legacy-Testumgebung und Isolation

### Voraussetzungen

- R0-Lizenz-, Governance- und Bootstrap-Blocker sind geschlossen.
- Legacy-Commit `5b703d54cab68a9f6ce818089e83441fe1c48a2e` sowie Hashes,
  Provenienz und zugelassene Dateien sind dokumentiert.
- Nur synthetische Daten und Schlüssel aus Fixtures werden verwendet.

### Schritte und Schnittstellen

1. Den zugelassenen Legacy-Bestand in einem vom Ziel-Build getrennten,
   schreibgeschützten Testbereich bereitstellen.
2. Python-, Rust-/MDK-, SQLCipher-, OpenSSL- und Windows-Werkzeuge pinnen.
3. Build-Skripte in einer aktivierten virtuellen Umgebung ausführen; die
   PEP-668-bedingte systemweite `pip`-Installation vermeiden.
4. Testartefakte und Umgebungsinventar maschinenlesbar ausgeben.
5. Prüfen, dass Produktionsmodule des Ziel-Repositorys keine unerlaubte
   Import- oder Abhängigkeitskante in Legacy-Code besitzen.

### Positive und negative Tests

- Positiv: saubere Installation, deterministische Versionen, erwartete Hashes,
  alle freigegebenen Baselines gestartet.
- Negativ: fehlendes `sqlcipher3`, abweichender Hash, unbekannte Version,
  nicht isolierte Build-Umgebung und Versuch, ungeprüften Legacy-Code in den
  Ziel-Build zu importieren.

### Reproduzierbare Kommandos

Die endgültigen Kommandos werden im R1-Bootstrap ergänzt. Bekannte
Legacy-Bausteine sind:

```text
python backend/scripts/build_sqlcipher_linux.py --output "$PWD/.sqlcipher"
export LIFELEDGER_SQLCIPHER_CLI="$PWD/.sqlcipher/sqlite3"
export LIFELEDGER_SQLCIPHER_BUILD_INVENTORY="$PWD/.sqlcipher/build-inventory.json"
python backend/scripts/sqlcipher_preflight.py
python -m pytest backend/tests -q
```

Bis zur Korrektur müssen Build- und Python-Umgebung explizit übereinstimmen;
der dokumentierte Legacy-Skriptpfad darf keine unbeabsichtigte Systeminstallation
auslösen.

### Artefakte und Exit-Kriterien

- Versions- und Hashmanifest, Installationslog, Isolationsprüfbericht.
- Test-Extra und Build-Skripte funktionieren in einem dokumentierten
  frischen Container oder Runner.
- Kein reales Geheimnis, kein echter Identitäts- oder Gesundheitsdatensatz.

## 2. Nostr/Marmot-Baseline

### Voraussetzungen

- Lizenzierte/isolisierte Legacy-Quellen und reproduzierbare SQLCipher-Umgebung.
- Festgelegte lokale Relay- und Fake-Host-Fixtures.
- Bekannte Paket- und Protokollversionen aus `sync_protocol.py`.

### Schritte und Schnittstellen

1. API- und Host-Grenzen `install_nostr()`, `MarmotBridge`, Outbox, Inbox,
   Management Events, lokale Relays und externe Relay-Schnittstellen erfassen.
2. Lokale Eventbus-Nachrichten von Nostr/Marmot-Transportpaketen trennen.
3. Baselines für Enable, Send, Poll, Import, Export, Retry, Quarantäne,
   Kompatibilitätswarnung und Fehlerstatus aufnehmen.
4. Paketgrößen, Sequenzen, Event-IDs, Wiederholungen und Versionen als
   versionierte golden fixtures speichern.

### Positive und negative Tests

- Positiv: Send/Receive, Neustart, idempotente Wiederholung, Outbox-Retry,
  stabile Kompatibilität, lokaler Offline-Abschluss.
- Negativ: ungültige Eventtypen, manipulierte Signatur, zu große Pakete,
  unbekannte Version, abweichender Peer, Relay-Ausfall, Outbox-Fehler,
  doppelte Event-ID, Verlust/Verzögerung und nicht autorisierte Herkunft.

### Kommandos und Artefakte

```text
python -m pytest backend/tests/test_nostr_sync.py -q
cargo test --manifest-path backend/marmot-host/Cargo.toml
```

Das Rust-Kommando ist nur nach reproduzierbarem gepinntem MDK-Workspace
zulässig. Artefakte: Baseline-Matrix, Event-Fixtures, Relay-/Host-Protokoll und
bekannte Inkompatibilitäten.

### Exit-Kriterien

- Alle freigegebenen Legacy-Szenarien sind reproduzierbar und mit Erwartung
  dokumentiert.
- Unbekannte oder nicht übertragbare Protokolldetails werden nicht als
  kompatibel bewertet.

## 3. Geräte-Lifecycle-Testmatrix

### Voraussetzungen

- Nostr/Marmot-Baseline, zwei oder mehr kontrollierbare Geräteinstanzen und
  deterministische Pairing-/Management-Fixtures.

### Pflichtfälle

| Zustand/Übergang | Positiv | Negativ/Missbrauch |
| --- | --- | --- |
| Kopplung | Einladung, Vergleichscode, Bestätigung, erste Autorisierung | abgelaufene/manipulierte Einladung, falscher Code, Replay |
| Entkopplung | bestätigte Entfernung, lokaler Zustand konsistent | fehlende Bestätigung, Hostfehler, teilweise entfernte Zustände |
| Wiederkopplung | neue Epoche/Reapproval und kontrollierter Replay | alte Epoche akzeptiert, parallele Epochennutzung, falsche Autorität |
| Widerruf | sichtbarer Status und kein weiterer Outbox-Versand | offline vergessenes Gerät, verlorenes/dupliziertes Widerrufs-Event |
| Offline-Gerät | Daten bleiben lokal, Outbox wartet | stiller Datenverlust, ungeprüfte Aktualisierung nach langer Pause |
| Wiederverbindung | Catch-up in definierter Reihenfolge | veraltete Version, unterbrochene Zustellung, abgelaufene Berechtigung |
| Replay | Duplikat idempotent, Counter/Reihenfolge geschützt | alte oder abgezweigte Event-ID wird erneut angewendet |
| Konflikte | Quarantäne/sichtbare Entscheidung statt Überschreiben | divergente gleiche Revision, fehlender Vorfahr, stilles Last-Write-Wins |
| Löschereignis | Widerruf vor lokalem Wipe; Fehler erhält Daten | erfolgreich gemeldeter Wipe ohne Widerruf, externe Kopie als gelöscht behauptet |

### Schnittstellen, Artefakte und Exit

API-Device-Endpunkte, Local Device Identity, Management Events, Outbox, Host und
lokaler Persistenzzustand werden gemeinsam protokolliert. Exit ist ein
maschinenlesbarer Lifecycle-Bericht mit jedem positiven und negativen Fall,
Testergebnis, belegtem Zustandsübergang und offenen Sicherheitslücke.

## 4. Authentifizierungs-Baseline

### Voraussetzungen

- Identity-Store-/Session-Grenzen dokumentiert.
- Synthetische Credentials und separate Benutzer-/Geräteidentitäten.
- Windows-Hardwarepfad für Hello nur mit kontrollierter Testmaschine.

### Schritte und Schnittstellen

1. Bestehende Pfade für Benutzername/Passwort, Passkey, Windows Hello, TOTP,
   Sessions, Logout, Sperre, Recovery und Credentialwechsel erfassen.
2. Authentifizierung von Autorisierung, Consent und Nostr-Transport trennen.
3. Credential-Status, Replay-Counter, Sessionablauf und Recovery-Grenzen
   versionieren.
4. Policy-Kombinationen als Matrix ausführen.

### Positive und negative Tests

- Positiv: gültige Faktoren, korrekte Policy, feste Sessionablaufzeit,
  erneute Anmeldung nach Ablauf, sichere Credential- und Recovery-Verwaltung.
- Negativ: falsches Passwort/TOTP, falscher/abgelaufener/wiederholter Challenge,
  falscher Origin/RP, manipulierte Session, gesperrte Credential, zu viele
  Fehlversuche, abgelaufene Session, falscher Recovery-Key, Wiederverwendung
  einer Passkey-/Recovery-Assertion, downgrade der Policy und unvollständiger
  Multi-Faktor-Nachweis.

### Kommandos, Artefakte und Exit

```text
python -m pytest backend/tests/test_identity_store.py -q
python -m pytest backend/tests/test_passkey_verification.py -q
python -m pytest backend/tests/test_windows_login.py -q
python -m pytest backend/tests/test_api.py -q
```

Artefakte sind Auth-Matrix, Session-/Error-Vertrag, Windows-Hardwareprotokoll
und Recovery-Abgrenzung. Exit erfordert grüne, reproduzierbare ausgewählte
Baselines und dokumentierte Grenzen; simulierte Hello-Tests ersetzen keine
Windows-Hardwareprüfung.

## 5. Windows-Skeleton und Toolchain

### Voraussetzungen

- Tauri-/Framework-Richtung vor Beginn als Proposed oder Accepted klar
  dokumentiert; keine unfreigegebene Produktfunktion im Skeleton.
- Unterstützte Windows-Version, Runner-Image, Rust- und Node-Toolchain und
  Paketierungsgrenzen festgelegt.

### Schritte

1. Leeren, startbaren Desktop-Host mit lokaler Statusanzeige erstellen.
2. Build, Start, Beenden, Aktualisierungs-/Loggrenze und minimale Crashdiagnose
   testen; keine leeren Auth-, Tresor- oder Sync-Buttons vortäuschen.
3. Windows-CI in isoliertem Runner ausführen und Artefakte hashen.
4. Manuellen Start auf benannter Windows-Testbasis dokumentieren.

### Positiv/Negativ und Exit

Positiv sind sauberer Build, Start und kontrolliertes Beenden. Negativ sind
fehlende Laufzeit, unerwartete Netzwerkverbindung, Crash beim Start und
ungewünschter Zugriff auf Nutzerdateien. Exit: reproduzierbarer, gehashter
Build, Startnachweis, dokumentierte Windows-Version und keine vorgetäuschte
Produktfunktion.

## 6. CI-Integration

### Voraussetzungen

- Alle zuvor genannten Befehle sind lokal reproduzierbar.
- Testmengen und Zeitbudgets sind so getrennt, dass Fehler diagnostizierbar sind.

### Schritte

1. Separate Jobs für Isolation/Provenienz, Python-Baseline, Marmot/Rust-Baseline,
   Windows-Build und Startnachweis.
2. Ergebnisse als Dateien und GitHub-Joblogs sichern; nur synthetische Fixtures.
3. Flaky-/Skipped-Status sichtbar machen; übersprungene Hardwaretests nicht als
   bestanden werten.
4. Branch-Schutzpflicht erst nach stabilen Läufen und Maintainer-Entscheidung.

### Positiv/Negativ

Eine absichtliche Legacy- oder Isolationsabweichung muss den passenden Job
fehlschlagen. Fehlende Abhängigkeiten dürfen nicht als Skip erscheinen, wenn
der Test für die R1-Abnahme verpflichtend ist.

### Exit

Die vollständige R1-Auswahl läuft auf einem definierten Commit grün oder gibt
mit Status, Logs und Abweichung nachvollziehbare Blocker aus.

## 7. R1-Abnahmebericht

Der Bericht enthält Commit, Environment, Befehle, Results, übersprungene
Hardwaretests, geänderte Altverhalten, offene Security-/Lizenzfragen, bekannte
Inkompatibilitäten und Windows-Artefakt. Er unterscheidet:

- belegt und durch Test nachgewiesen,
- implementiert, aber nicht ausreichend geprüft,
- Architekturentwurf,
- geplant,
- noch offen.

R1 ist nur abnahmefähig, wenn beide priorisierten Baselines, Lifecycle-Matrix,
Windows-Skeleton und CI-Nachweise bestanden sind und Maintainer die
verbleibenden Gaps ausdrücklich bewerten. R1-Abnahme ist noch keine R2- oder
Produktfreigabe.
