# Repository- und Copilot-Setup-Audit

Stand der API- und Dateiprüfung: 2027-01-02. Statusbegriffe unterscheiden
nachweisbar aktiv, deaktiviert, nicht konfiguriert, nicht verfügbar und mangels
Berechtigung nicht prüfbar. Dieses Dokument ist ein technischer Setup-Bericht,
keine Phasen-, Security- oder Releasefreigabe.

## Ist-Soll-Matrix

| Bereich | Nachweisbarer Ist-Stand | Soll | Maßnahme in diesem PR |
| --- | --- | --- | --- |
| Repository | öffentlich, Default Branch `main`, Admin-Sicht möglich | klarer Default Branch mit PR-Workflow | Dokumentiert; kein ungeprüfter Administrationsschritt |
| Branchschutz | aktives Ruleset `30867350`: PR-Pflicht, strikte Aktualität, Threadauflösung, Delete-/Force-Push-Schutz, Checks `validate`, `gitleaks`, `dependency-review`, keine Bypässe | Schutz des Maintainer-Branchs ohne pauschale Agenten-Ausnahme | Erhalten; keine Schutzregel verändert |
| Reviews | 0 erforderliche menschliche Approvals im Solo-Maintainer-Modell; CODEOWNERS `@northpower25` | Solo-Entwicklung möglich, menschlicher Merge verbindlich | Governance und PR-Vorlage konsistent präzisiert |
| Actions | Foundation-, Secret-, Legacy- und Windows-Workflows aktiv; Workflow-Token in Dateien auf `contents: read` begrenzt | Least Privilege und risikobasierte Ausführung | Agent-Setup und CodeQL ergänzt; bestehende Gates erhalten |
| Actions-Administration | Administration-/Workflow-Berechtigungs-API mit Integration 403 | tatsächliche Token- und Fork-/PR-Freigaben prüfen | `NICHT PRÜFBAR`; konkrete Admin-Aktion unten |
| Copilot-Laufzeit | Erfolgreicher `Copilot cloud agent`-Run belegt Actions-basierte Laufzeit; Environment `copilot` vorhanden | gepinnte Agentenumgebung aus Default Branch | Setup-Datei erstellt; Aktivierung nach Merge ausstehend |
| Copilot-Anweisungen | Architekturdatei ohne `.instructions.md`; Zentraltext bezeichnete Stand ungenau als leer | sechs anwendbare thematische Dateien und kompakte Zentrale | konsolidiert und Dateiname korrigiert |
| Dokumentation | Mermaid-Prüfung vorhanden, interne Linkprüfung fehlte | Dateien, Links und Diagramme automatisiert prüfen | Linkvalidator mit Positiv-/Negativtests und reparierten Altlinks |
| Dependencies | Dependabot-Workflow aktiv; 0 offene Alerts; die Konfiguration deckte bisher nur GitHub Actions ab | relevante Ökosysteme überwachen | npm, Cargo und Python ergänzt |
| Secret Scanning | API meldet: `Secret scanning is disabled` | Secret- und Push Protection für öffentliche Entwicklung | Admin-Aktion erforderlich; Gitleaks-Workflow bleibt aktiv |
| Code Scanning | API meldet `no analysis found` | CodeQL für Python und JavaScript/TypeScript ohne spekulativen Build | CodeQL-Workflow ergänzt; Pflichtstatus erst nach nachweisbarer Stabilität erwägen |
| SBOM | GitHub-Dependency-Graph-SBOM abrufbar: 921 Pakete | Release-SBOM mit Herkunft und Artefaktenachweisen vorbereiten | als spätere Releaseanforderung dokumentiert, keine Releasebehauptung |
| Agenten-Netzwerk | Firewall, erlaubte Ziele und Validierungstools nicht per API prüfbar | restriktive Standardwerte; keine Abschwächung zur Installationshilfe | `NICHT PRÜFBAR`; keine Änderung |

## Optimierte Prüfarchitektur

- **Pflichtkern:** `validate`, `gitleaks`, `dependency-review`.
- **Repository-Prüfung:** Toolchain, Struktur, Markdown-Links, Mermaid,
  Validator-Negativtests, Action-Pins, Cargo-Metadaten.
- **Windows-Gate:** nur bei Windows-Testhost- oder Manifeständerungen; Tauri,
  SQLCipher, Backend, Installer und synthetische Tests.
- **Legacy-Gate:** nur bei den tatsächlich betroffenen Legacy-Werkzeugen und
  Testmanifesten.
- **CodeQL:** pfadbezogen und wöchentlich; Rust wird nicht als von CodeQL
  unterstützt dargestellt.
- **Copilot-Setup:** verändert sich nur über seinen expliziten Toolchain- und
  Validatorpfad; derselbe Bootstrap wie die Foundation-CI.

## Repräsentativer End-to-End-Agententest

Der Setup-PR selbst ist der begrenzte Testauftrag:

1. Kleine funktionale Änderung: interne Markdown-Links und Anker werden
   automatisch geprüft.
2. Automatisierte Negativfälle: fehlende Datei, fehlender Anker und Repository-
   Ausbruch werden zurückgewiesen.
3. Dokumentation: Einsteigerzweck, Expertenverfahren, Diagnose und Grenzen in
   diesem Bericht sowie in [`COPILOT_SETUP.md`](COPILOT_SETUP.md).
4. Diagramm: der Agenten- und Windows-Entscheidungspfad ist in der Setup-Doku
   als Mermaid dargestellt.
5. PR-CI: Foundation, Secret Scan, Dependency Review, Copilot-Setup und CodeQL
   liefern beim tatsächlichen PR-Lauf die abschließende Evidenz.
6. Grenzen: Ein vollständiger Agenten-Neustart nach Merge ist
   `PENDING POST-MERGE ACTIVATION TEST`.

Es wurden ausschließlich synthetische Unit-Test-Fixtures verwendet. Der
Test belegt kein produktives Security-, Privacy- oder Desktop-Gate.

## Verbleibende Administrationsaktionen

1. **Secret Scanning und Push Protection aktivieren.** Ist: API meldet
   deaktiviert. Soll: Secret Scanning plus Push Protection. Auswirkung:
   früherer Hinweis auf versehentlich eingecheckte Zugangsdaten; möglicher
   zusätzlicher Push-/PR-Review. Weg: Repository **Settings → Code security →
   Secret Protection**. Die Integration dieses Arbeitslaufs hat die benötigte
   Administrationsberechtigung nicht.
2. **Actions- und Workflow-Berechtigungen manuell gegenprüfen.** Ist: wegen
   403 nicht prüfbar. Soll: Standard-`GITHUB_TOKEN` schreibgeschützt, Schreib-
   freigaben und Workflow-Approval nur gezielt, Drittanbieter-Actions auf
   vertrauenswürdige und gepinnte Quellen. Weg: **Settings → Actions →
   General**. Keine Änderung an Firewall oder erlaubten Zielen zur Umgehung
   sicherer Defaults.
3. **Branchlöschung nach Merge entscheiden.** Ist: `delete_branch_on_merge=false`.
   Soll für den normalen PR-Flow: `true`, ohne den Branchschutz von `main` zu
   ändern. Auswirkung: weniger Merge-Nebenäste, jedoch Umgewöhnung bei
   langlebig gepflegten PR-Branches. Weg: **Settings → General → Pull
   Requests → Automatically delete head branches**.
4. **CodeQL erst nach stabilem PR-Lauf als Pflichtcheck erwägen.** Ist: keine
   Analyse vorhanden; neuer Workflow in diesem PR. Soll: erst nach erfolgreicher
   Evidenz und genauer Jobkontext-Namenswahl im Ruleset hinzufügen. Weg:
   **Settings → Rules → Rulesets** mit dem konkreten successful Check; keine
   vorhandene Pflichtprüfung ersetzen.
5. **Copilot-Firewall, Netzwerk und Agenten-Validierungstools prüfen.** Ist:
   API nicht exponiert oder nicht autorisiert. Soll: Standard-Firewall aktiv,
   keine pauschalen Netzwerkfreigaben, Setup-Workflow auf Default Branch.
   Weg: Repository-/Organisations-Copilot-Einstellungen und Umgebung
   `copilot`; Änderung nur durch Berechtigten nach dokumentierter Ursache.

## Bekannte Restrisiken

- CI und Copilot-Self-Review sind keine unabhängige menschliche Security-
  Prüfung. Issue #21 und spätere Rechts-/Migrationsgates bleiben verbindlich.
- Das Vorhandensein des Windows-Testhosts ändert keinen R0-/R1-, Security- oder
  Release-Status.
- Rust-Format/Lint ist eingerichtet, aber noch kein grüner Pflichtnachweis für
  den bestehenden Tauri-Code. Produktrelevante Formatänderungen werden in einem
  separaten, thematisch geeigneten PR behandelt.
- Reale Windows-Hello-, TPM/DPAPI- und Zweitnutzer-Fälle bleiben manuell zu
  prüfen.

## Empfehlung für den ersten größeren Meilenstein

Nach den separaten menschlichen R0- und R1-Phasenentscheidungen ist ein
zusammenhängender **Windows-M2-Local-First-Meilenstein** fachlich sinnvoll:
geführte Erstnutzung, lokale Konto-/Geräteidentität, Passkey/Windows Hello,
DPAPI-gebundene Schlüssel, verschlüsselte Dokumentenspeicherung,
Backup/Restore, Gerätepairing, Offline-Warteschlange, Nostr/Marmot-Sync und
Widerruf. Der Abschnitt soll als ein durchgängiger synthetischer Nutzerablauf
inklusive Fehler-, Accessibility-, Installations-, Dokumentations- und
Negativtests geliefert werden, nicht als isolierte CRUD-Klassen oder UI-Slices.

Dieser Meilenstein darf produktive Daten, echte Patienteninformationen,
ungeklärte Legacy-Rechte, öffentliche Distribution, Migrations- und
Sicherheitsfreigaben nicht vorwegnehmen. Manuelle Hardware-, Zweitnutzer- und
Relay-Nachweise sowie die einschlägigen unabhängigen Reviews bleiben als
explizite Gates sichtbar.
