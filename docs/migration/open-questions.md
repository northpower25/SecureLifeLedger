# Offene G0-05-Fragen und Blocker

Alle offenen Punkte bleiben bis zu dokumentierter Evidenz oder einer
Maintainer-Entscheidung im Status `OPEN`. Eine Frage wird nicht allein durch
Tests oder diese Audit-PR geschlossen. Die konsolidierten Prüfungsfragen,
Artefakte, Ausschlüsse und Sign-off-Felder sind im
[Rechtsprüfungsdossier](legal-review-dossier.md) zusammengeführt.

## Rechts- und Herkunftsfragen

1. **`LEGAL_REVIEW_REQUIRED`:** Wer hält welche Rechte an LifeLedger-Code,
   Copilot-beteiligten Änderungen und den externen Komponenten? Repository-
   Eigentum und Commit-Autorenschaft sind dafür kein vollständiger Beweis.
2. **`LEGAL_REVIEW_REQUIRED`:** Gibt es DCO-, CLA-, Assignment- oder sonstige
   Rechtevereinbarungen außerhalb des öffentlichen Repositorys?
3. **`LEGAL_REVIEW_REQUIRED`:** Welche Folgen hat `AGPL-3.0-only` für die
   konkrete Windows-, NAS-/Docker-, Relay-/Cloud- und Plugin-Architektur?
4. **`BLOCKED`:** Welche vollständigen Lizenz-, Copyright- und Notice-Daten
   gelten für MDK, Nostr, OpenMLS, Cargo-Git/Patch-Abhängigkeiten, SQLCipher,
   OpenSSL, Python-Wheels und tatsächlich ausgelieferte native Binäranteile?
5. **`BLOCKED`:** Sind alle vendorten, generierten, statisch eingebetteten und
   binären Drittkomponenten identifiziert? Welche Source-/Notice-Beilagen
   müssen dem konkreten Artifact beigefügt werden?

## Technische und Security-Fragen

6. Wie lautet der vollständige Benutzername-/Authentifizierungspfad? Was ist
   tatsächlich API-, Client- und Speichervertrag, und was existiert nur als
   Beispiel?
7. Welche echten Windows-Hardware-, TPM-, DPAPI-, Windows-Hello- und
   Authenticator-Tests wurden unter welcher Windows-Version ausgeführt? Der
   übersprungene DPAPI-Test bleibt gesondert offen.
8. Welche Recovery-Codes, Schlüssel, Backups, Identitätsformate, Sperrzustände
   und Migrationspfade müssen erhalten bleiben? Wie wird Lockout nach Geräten-,
   Schlüssel- oder Faktorverlust vermieden?
9. Welche konkreten Event-, Geräte-, Schlüssel-, Outbox-, Replay- und
   Speicherversionen sind kompatibel; wie erfolgt Rückfall bei unbekannter
   Version?
10. Wie verhalten sich echte Relays und unabhängige Clients bei Offline-Phasen,
    Konflikten, Widerruf, Wiederkopplung, Neustart und fehlgeschlagenem Wipe?
11. Welche Daten bleiben in Relays, Logs, Backups oder Artefakten nach lokalem
    Reset bestehen, und wie wird darüber kommuniziert?
12. Welche Security-Befunde ergeben sich aus einer unabhängigen Prüfung der
    Kryptografie, Authentifizierung, Nostr/Marmot-Kommunikation, IPC,
    SQLCipher-/OpenSSL-Bündelung und Recovery?

## Reproduzierbarkeit und Entscheidung

13. Kann der MDK-Commit `64d29df`, der Host-Einbau und die vollständige Cargo-
    Auflösung reproduzierbar als Source-/Artifact-SBOM erzeugt werden?
14. Können Python-Locks, SQLCipher/OpenSSL und Windows-/NAS-/Container-Builds
    plattformweise reproduziert und auf identische Hashes/Binärinhalte geprüft
    werden?
15. Welche qualifizierte Person oder Stelle führt den benötigten rechtlichen
    und unabhängigen Security-Review durch? Mehrere Copilot-Läufe ersetzen ihn
    nicht.
16. Welche Kandidaten und Verteilungsmodelle wird Daniel für weitere Migration
    oder Quarantäne auswählen?
17. Welche Aussagen muss Issue #9 als Eingabe für die spätere Projektlizenz
    erhalten, ohne die Rechte dieses Audits als Freigabe misszuverstehen?
18. Welche Legacy-Testausführung ist maßgeblich: Issue #8 nennt 90 bestandene
    und einen übersprungenen Test, der am Referenzcommit versionierte Bericht
    dagegen 323 bestandene und fünf übersprungene Tests? Welche Plattform- und
    DPAPI-Evidenz gehört zu den jeweiligen Zahlen?

Die Antworten werden im
[Maintainer-Entscheidungsbogen](g0-05-maintainer-decision.md) festgehalten.
Das G0-05-Isolationsassessment ist durch ADR 0013 und die vorhandene Inventur
erfüllt. Das aggregierte G0-05 bleibt `PARTIAL`; die Migrationstabelle und alle
produktiven Kandidaten bleiben bis zu den erforderlichen
Rechts-/Security-Nachweisen `BLOCKED`.
