# G0-04: Lizenz- und Verteilungsentscheidung

## Metadaten

- **Decision ID:** `G0-04-LIC-001-v1`
- **Status:** `PROPOSED`
- **Freigabe- und Umsetzungsstatus:** `BLOCKED`
- **Entscheidungsinhaber:** Daniel, Produktmanager und menschlicher Maintainer
- **Vorschlagende Rolle:** GitHub Copilot Coding Agent
- **Zugehöriges Issue:** [SecureLifeLedger #9](https://github.com/northpower25/SecureLifeLedger/issues/9)
- **Abhängige Nachweise:**
  [SecureLifeLedger #7](https://github.com/northpower25/SecureLifeLedger/issues/7),
  [SecureLifeLedger #8](https://github.com/northpower25/SecureLifeLedger/issues/8)
- **Zugehöriger PR:** <!-- PR-Nummer und dauerhafter Link -->
- **Zugehöriger Commit:** <!-- Commit-SHA nach Merge oder Sign-off -->
- **Geprüfter Stand:** <!-- Commit-SHA / PR-Stand -->
- **Versionierung:** Sachliche Änderungen nach Beginn der Maintainer-Prüfung
  erhalten eine neue `v`-Version; die alte Fassung bleibt historisch verlinkt.

Diese Vorlage ist ein vollständig prüfbarer Vorschlag, aber weder Rechtsrat noch
eine verbindliche Lizenzentscheidung. Der Status `PROPOSED` kann ausschließlich
durch den dokumentierten menschlichen Sign-off in `Accepted`, `Rejected` oder
eine spätere, historisch nachvollziehbare Fassung überführt werden. Bis dahin
werden weder eine Root-`LICENSE`, projektweite SPDX-Kennzeichnungen noch eine
Relizenzierung von Fremd- oder Legacy-Code umgesetzt.

## Executive Summary

Als bevorzugtes Zielmodell wird `AGPL-3.0-only` für den eigens entwickelten
SecureLifeLedger-Kern und `Apache-2.0` für ein unabhängig entwickeltes,
rechtlich abgrenzbares Plugin-SDK vorgeschlagen. Community-Plugins dürfen
eigene mit ihrer konkreten Kopplung vereinbare Lizenzen tragen. Dies ist die
vorläufige Produktmanager-Präferenz aus Issue #9 und keine vorweggenommene
Rechts- oder Freigabeentscheidung.

Die Empfehlung ist technisch begründet, aber durch wesentliche offene
Voraussetzungen eingeschränkt:

1. Die Rechtekette für den Legacy-Code und seine Contributions ist nicht
   abschließend nachgewiesen.
2. Artifacts, direkte und transitive Lizenz-/Notice-Bestände, Advisory-Abgleich
   und konkrete native Binäranteile sind nicht vollständig belegt.
3. Die rechtliche Abgrenzung des Apache-2.0-SDKs von einem
   AGPL-3.0-only-lizenzierten Core muss für die tatsächliche Schnittstelle,
   Kopplung und Verteilung geprüft werden.
4. Prozess-, Sandbox-, API- oder Paketgrenzen allein beweisen keine
   lizenzrechtliche Unabhängigkeit eines Plugins.
5. Ob und in welchem Umfang eine qualifizierte externe Rechtsprüfung
   erforderlich ist, ist ein eigener offener Maintainer-Entscheidungspunkt.

G0-04 bleibt deshalb `BLOCKED`. Eine spätere Annahme dieser Vorlage löst noch
keine Übernahme von Legacy-Code und keine R0-/R1- oder Releasefreigabe aus.

## Evidenzklassen

| Klasse | Bedeutung in dieser Vorlage |
| --- | --- |
| Nachgewiesener Fakt | Direkt am genannten Commit, in einem offiziellen Lizenztext oder im repositoryweit versionierten Nachweis belegt. |
| Technische Bewertung | Hergeleitete Empfehlung zur Architektur, Kopplung oder Verteilung; keine Rechtsauslegung und keine Freigabe. |
| Rechtliche Unsicherheit | Eine konkrete Rechtsfrage ist offen oder kann aus der technischen Evidenz nicht belastbar beantwortet werden. |
| Maintainer-Entscheidung | Muss Daniel ausdrücklich, datiert und auf einen konkreten Stand bezogen treffen. |

## Vorläufige Produktmanager-Präferenz

| Entscheidungsfeld | Präferenz |
| --- | --- |
| Lizenzmodell | AGPL-3.0-only für Core, Apache-2.0 für unabhängiges SDK |
| Community-Plugins mit eigenen kompatiblen Lizenzen | Ja |
| Qualifizierte Rechtsprüfung vor Übernahme/Verteilung | Noch zu entscheiden |
| Entscheidungsstatus | PROPOSED – Produktpräferenz, kein rechtlicher Freigabebeschluss |
| G0-04 | BLOCKED |

Die Präferenz bedeutet:

1. Der SecureLifeLedger-Plattformkern soll vorzugsweise unter `AGPL-3.0-only`
   stehen.
2. Ein unabhängig entwickeltes und rechtlich abgrenzbares Plugin-SDK soll
   vorzugsweise unter `Apache-2.0` stehen.
3. Community-Plugins sollen eigene kompatible Lizenzen verwenden dürfen,
   soweit die konkrete Kopplung und Lizenzlage dies erlauben.
4. Bestehende Legacy-Lizenzen, Copyright-Hinweise und Drittanbieterpflichten
   bleiben unangetastet.
5. Die Notwendigkeit und der Umfang einer qualifizierten externen Rechtsprüfung
   sind noch nicht beschlossen.

## Offizielle Texte und Vergleichsgrundlage

Maßgeblich sind die vollständigen, offiziell veröffentlichten Lizenztexte:

- GNU AGPL Version 3:
  [offizieller GNU-Text](https://www.gnu.org/licenses/agpl-3.0.en.html)
- Apache License Version 2.0:
  [offizieller Apache-Text](https://www.apache.org/licenses/LICENSE-2.0)
- Mozilla Public License Version 2.0:
  [offizieller Mozilla-Text](https://www.mozilla.org/en-US/MPL/2.0/)

Die nachstehenden Kurzdarstellungen sind keine abschließende Auslegung. Bei
Abweichungen gelten die vollständigen Texte und die konkrete Rechtslage.
`AGPL-3.0-only` bezeichnet ausdrücklich nur Version 3 und nicht
`AGPL-3.0-or-later`.

| Modell | Stärken und Pflichten | Legacy- und Integrationsbewertung | Wesentliche Restrisiken |
| --- | --- | --- | --- |
| `AGPL-3.0-only` für den gesamten eigenen Softwarecode | Einheitlicher starker Copyleft-Ansatz; vollständiger Lizenztext, Source- und Hinweise müssen im jeweiligen Verteilungs- bzw. Netzwerkkontext behandelt werden. | Passt zum als `AGPL-3.0-only` beanspruchten Legacy-Root, ersetzt aber weder Rechte-, Notice- noch Kompatibilitätsprüfung. | Fremdlizenzen, Patentfragen, Contributor-Rechte sowie Netzwerk- und Kombinationsfolgen bleiben für das konkrete Werk und die Architektur offen. |
| `AGPL-3.0-only` für Core und `Apache-2.0` für unabhängiges SDK | Kern bleibt im Netzwerk- und Source-Copyleft-Modell; Apache-2.0 bietet eine ausdrückliche Patentlizenz und Bedingungen zu Copyright, Lizenztext, Änderungen und `NOTICE`. | Bevorzugtes Zielmodell. Nur möglich, wenn SDK-Code eigenständig, ohne AGPL-Übernahme entwickelt und die tatsächliche Kopplung rechtlich abgrenzbar ist. Fremdcode behält seine Lizenz. | API-/ABI-, Code-, Typ- oder Distributionseinbindung kann die Abgrenzung beeinflussen. Eine technische Schnittstelle ist kein Rechtsnachweis. |
| `MPL-2.0` für neu entwickelte, rechtlich abgrenzbare Komponenten | Dateibezogenes Copyleft mit Pflichten für Änderungen an MPL-lizenzierten Dateien; sonstige Teile eines größeren Werks müssen anhand des tatsächlichen Aufbaus geprüft werden. | Denkbar für neue, klar abgrenzbare Komponenten, aber nicht als pauschale Umlizenzierung für AGPL-Legacy-Code. | Dateigrenzen, Inkompatibilitätsbestimmungen, Kombination, Distribution und Patentbedingungen müssen komponentenbezogen geprüft werden. |
| `Apache-2.0` für neu entwickelte Komponenten ohne AGPL-Legacy | Permissiv mit Hinweisen, Change-Markierungen und ausdrücklicher Patentregelung; erleichtert Einbindung durch Community und Drittanbieter. | Nur für nachweislich unabhängig entwickelten neuen Code ohne AGPL-Übernahme. Kompatibilität einer Verteilung mit dem Gesamtprodukt ist nicht pauschal zugesichert. | Copyright-/`NOTICE`-Bestand, Patentkündigung, Contributor-Rechte und Wechselwirkungen bei Binärkopplung bleiben konkret zu prüfen. |

### Vorläufige Bewertung

Das Core-/SDK-Splittingmodell ist die begründete Empfehlung, weil es die
erklärte Produktpräferenz für einen copyleft-lizenzierten Kern mit einem
breiter nutzbaren Erweiterungs-SDK abbildet. Es darf nicht als einfachere
Rechtstrennung oder als Zulassung proprietärer Plugins verstanden werden.
Insbesondere muss vor Annahme feststehen:

- welche Dateien und Pakete Teil des SDKs und des Core sind;
- ob SDK-Inhalte von Grund auf unabhängig entwickelt werden;
- welche Header, Typdefinitionen, Implementierungen und generierten Artefakte
  in den jeweils anderen Umfang kopiert oder statisch verlinkt werden;
- ob Plugins nur kompatible APIs nutzen oder funktional integrierte Teile des
  Core darstellen;
- wie Quell-, Notice- und Patentpflichten für jedes ausgelieferte Artefakt
  erfüllt werden.

## Vorgesehener Geltungsbereich

| Bereich | Vorgesehene Behandlung | Keine automatische Folge |
| --- | --- | --- |
| Core, neue Nostr/Marmot-, Geräte-, Storage- und Authentifizierungsimplementierungen | Für das bevorzugte Modell: `AGPL-3.0-only`, sofern vollständig im Eigentums-/Beitragsumfang und Rechteaudit belegt. | Erlaubt keine Übernahme oder Umlizenzierung ungeprüften Legacy-Codes. |
| Eigenständiges Plugin-SDK | Neu und nachweislich unabhängig zu entwickeln; bevorzugt `Apache-2.0`. Umfang, Paketgrenze, Build und Abhängigkeiten müssen im Beschluss explizit benannt werden. | SDK-Lizenz kann nicht rückwirkend fremde oder AGPL-lizenzierte Implementierungen erfassen. |
| Community-Plugins | Eigene kompatible Lizenz nach Prüfung der Kopplung, des Vertriebs und der verwendeten Teile. Marketplace-Anforderungen liegen separat fest. | Eine andere Plugin-Lizenz oder Sandbox verspricht keine Abgrenzung vom AGPL-Core. |
| Dokumentation | Eigenständige Lizenzauswahl im finalen Beschluss; vorhandene fremde Texte und Zitate behalten ihre jeweiligen Rechte und Hinweise. | Keine pauschale Behauptung, dass Code- und Dokumentlizenz identisch sein müssen. |
| Drittanbieter- und Legacy-Bestandteile | Jeweilige Originalrechte, Lizenzen, Copyright- und Notice-Pflichten bleiben erhalten. | Projektentscheidung ändert weder fremde Rechte noch die G0-05-Blocker. |

## Zielnutzungs- und Verteilungsmodell

Das Zielmodell bleibt architektonischer Prüfbedarf, nicht eine bereits
umgesetzte Produktzusage.

### Diagramm: Lizenz- und Verteilungsprüfung

Der Ablauf zeigt den vorgeschlagenen, noch nicht freigegebenen Prozess. Im
aktuellen Stand führen offene Fragen wegen des fehlenden Sign-offs und der
fehlenden Nachweise zu `BLOCKED` oder Quarantäne.

```mermaid
flowchart LR
  E["Eigener neuer Code"] --> S["Scope: Core, SDK oder Dokumentation"]
  L["Legacy-/Fremdcode"] --> P["Provenienz, Rechte, Lizenz und Notices"]
  S --> R["Lizenz- und Kopplungsprüfung"]
  P --> R
  R -->|offene Frage| B["BLOCKED / Quarantäne"]
  R -->|Evidenz vollständig| D["Menschlicher Maintainer-Sign-off"]
  D -->|angenommen| I["Separater Umsetzungs-PR<br/>LICENSE, SPDX, NOTICE, CI"]
  D -->|abgelehnt oder widerrufen| B
  I --> V["Artefakt- und Verteilungsprüfung"]
  V --> G{"Alle erforderlichen Nachweise?"}
  G -->|nein| B
  G -->|ja| F["G0-04 kann getrennt bewertet werden"]
```

### Desktop-Installer und Mobile-Apps

Für Windows als erstes Ziel und spätere macOS-, Linux-, iOS- und
Android-Clients sind pro konkretem Artefakt zu erfassen:

- Source-, Lockfile- und exakte Commit-Versionen;
- statisch oder dynamisch gebündelte Python-, Rust-, SQLCipher-, OpenSSL-,
  UI-, WebView- und Plattformanteile;
- Lizenztexte, Copyright- und Third-Party-Notices im Installer, App-Paket oder
  an einem eindeutig zugänglichen Softwarestandort;
- Source-Angebot und Netzwerknutzung im AGPL-Kontext;
- Plattform- und Store-Bedingungen, Signierung sowie Aktualisierungsmodelle.

Ein Manifest oder eine Registry-Lizenzangabe allein ist kein Nachweis über das
ausgelieferte Binary. Für jedes Distribution-Artifact ist eine eigene SBOM und
Notice-Prüfung erforderlich.

### NAS/Docker und lokale Dienste

Container und selbstgehostete Dienste benötigen mindestens:

- einen Abhängigkeits- und Layer-Inventar von Basisimage und Nutzinhalt;
- eine Prüfung eingebetteter SQLCipher-/OpenSSL-/Nostr-/Marmot-Anteile;
- eine eindeutige Bereitstellung des anwendbaren Quelltexts und der Notices;
- eine Zuordnung, welche Prozesse dem AGPL-Core oder optionalen Komponenten
  angehören;
- eine Prüfung der tatsächlichen Netzwerkinteraktion mit modifizierten
  Versionen.

NAS- oder Docker-Selbsthosting ist nicht automatisch von Copyleft-,
Source- oder Notice-Verpflichtungen ausgenommen.

### Optionale Relay- und Cloud-Komponenten

Relays oder Cloud-Anbindungen können Bestandteil der Softwareverteilung oder
Netzwerkbereitstellung sein. Vor Betrieb sind Service-Implementierung,
Modifikationen, Betreibergrenzen, Deployment-Artefakte und empfangsseitige
Quelloffenlegung konkret zu prüfen. Die Datenverschlüsselung beantwortet keine
Lizenzfrage; lokale Klartextverarbeitung und externe verschlüsselte Speicherung
sind getrennte technische und rechtliche Prüfgegenstände.

### Plugin-SDK, Community-Plugins und Marketplace

- Das SDK wird nur als unabhängig betrachtet, wenn Herkunft, Source,
  Abhängigkeiten und Entwicklungsnachweis diese Trennung belegen.
- Plugins erhalten ein eigenes Lizenzfeld sowie Copyright-, Source- und
  Notice-Nachweise.
- Eine Marketplace-Aufnahme verlangt Herkunft, Lizenzkompatibilitätsprüfung,
  Berechtigungen, Signatur-/Versionsstatus und eine reproduzierbare
  Quarantäneentscheidung.
- WIT, WebAssembly, Wasmtime, Prozessgrenzen, dynamisches Laden oder eine
  separate Binärdatei sind technische Isolationsmerkmale. Sie entscheiden
  allein nicht, ob ein kombiniertes Werk oder derivative Bestandteile vorliegen.
- Besondere Prüfung ist erforderlich, wenn Plugin und Core Implementierungen,
  interne Strukturen, generierte Schnittstellen, Header, statische Bibliotheken
  oder gemeinsam ausgelieferten Code teilen.

## Nachgewiesener Legacy-Bestand und offene Blocker

Die G0-05-Nachweise belegen unter anderem:

- Der Legacy-Root `northpower25/LifeLedger@5b703d54...` beansprucht
  `AGPL-3.0-only`.
- Contributor- und Urheberrechtskette, DCO-/CLA-/Assignment-Verträge und
  Patentberechtigungen sind nicht vollständig belegt.
- Direkte und transitive Python-, Cargo-, MDK-, Nostr- und Marmot-Abhängigkeiten
  sind nur teilweise Lizenz-, Advisory- und Notice-seitig aufgelöst.
- SQLCipher, OpenSSL, `sqlcipher3`, MDK-`sqlcipher-src` und native Buildanteile
  benötigen konkrete Artifact-, Linkage- und Lizenzprüfungen.
- Vendorte, generierte oder binär eingebettete Bestandteile und deren
  Modifikationshistorie sind nicht abschließend inventarisiert.
- Vollständige Source- und Artifact-SBOM, Advisory-Abgleich und Third-Party
  Notices fehlen.

Primärnachweise:

- [Legacy-Migrationsmatrix](../migration/LEGACY_MIGRATION_MATRIX.md)
- [Herkunfts- und Rechteinventar](../migration/legacy-inventory.md)
- [Abhängigkeits- und SBOM-Bericht](../migration/legacy-dependency-sbom-report.md)
- [G0-05-Maintainer-Entscheidungsbogen](../migration/g0-05-maintainer-decision.md)

Diese Befunde bleiben nach der Projektlizenzwahl `BLOCKED` oder `UNKNOWN`.
Technische Eignung, Rechtefreigabe, Security-Review und Maintainer-Freigabe
sind getrennte Entscheidungen.

## Rechtliche Risiken und notwendige Klärungen

| Risiko / Frage | Für eine Entscheidung benötigter Nachweis |
| --- | --- |
| Umlizenzierung von Legacy- und Contributor-Code | Vollständige Rechtekette, anwendbare Lizenzversionen und gegebenenfalls Zustimmung aller relevanten Rechteinhaber. |
| Core-/SDK-Abgrenzung | Konkrete Paket-, API-, ABI-, Source-, Typ-, Kopplungs- und Distributionsanalyse. |
| Plugin-Kompatibilität | Konkrete Pluginbeispiele, verwendete SDK-Inhalte, Verteilungsweg und Kombination mit AGPL-Core. |
| Drittkomponenten und Notices | Exakte Versionen, Herkunft, vollständige Lizenztexte, Copyright, Notice, Modifikations- und Artifact-Zuordnung. |
| Native Windows-/Mobile-Binaries | Linkage-, Symbol-/Datei-, SBOM- und Notice-Inventar je auszulieferndem Build. |
| Netzwerk-/Cloud-/Relay-Betrieb | Festlegung tatsächlicher modifizierter Komponenten, Betreiber, Zugriffspfade und Quellbereitstellung. |
| Patent- und Kompatibilitätsbedingungen | Komponentenbezogene Bewertung der vollständigen Lizenztexte und der eingebrachten Rechte. |
| Contributor-Eingang | Dokumentierte Rechte- und Beitragspflichten vor künftigen Beiträgen; keine retroaktive Annahme oder Umlizenzierung. |

Bei wesentlichen offenen Rechtsfragen ist eine fachlich qualifizierte Klärung
zu empfehlen und die betroffene Übernahme oder Verteilung blockiert zu lassen.
Copilot nimmt diese Fachentscheidung nicht vor.

## Gesonderter Entscheidungspunkt: qualifizierte Rechtsprüfung

Daniel entscheidet ausdrücklich:

- **Rechtsprüfung erforderlich:** <!-- JA / NEIN -->
- **Begründung und Umfang:**
- **Betroffene Komponenten und Verteilungen:**
- **Benannte qualifizierte Person oder Stelle:**
- **Unabhängigkeit und mögliche Interessenkonflikte:**
- **Prüfgegenstand und Fragenkatalog:**
- **Nachweis, Datum und Gültigkeitsgrenzen:**
- **Ergebnisstatus:** <!-- BLOCKED oder abgeschlossen mit Nachweis -->

Entfällt eine externe Prüfung, müssen Grund und Grenzen der internen
Entscheidung dokumentiert sein. Bestandene Scanner, automatische Linter oder
Copilot-Analysen ersetzen keine dafür benötigte qualifizierte Prüfung.

## Entscheidend umzusetzende Fragen an Daniel

1. Wird `AGPL-3.0-only` für den beschriebenen, neu und rechtlich sauber
   abgrenzbaren Core gewählt?
2. Wird ein vollständig unabhängig entwickeltes Plugin-SDK mit `Apache-2.0`
   vorgesehen; welche Dateien, Pakete und APIs gehören dazu?
3. Welche Lizenzen sind für Community-Plugins zulässig und welcher
   Kompatibilitäts-/Notice-Nachweis ist vor Marketplace-Aufnahme erforderlich?
4. Unter welcher Dokumentlizenz sollen künftig eigene Dokumente stehen, und
   welche Ausnahmen gelten für fremde, zitierte und offizielle Lizenztexte?
5. Welche Zielverteilungen gehören in den ersten Beschluss: Windows, Mobile,
   NAS/Docker, lokale Dienste, Relay/Cloud und Marketplace?
6. Ist für den beschlossenen Umfang vor Übernahme oder Verteilung eine
   qualifizierte Rechtsprüfung erforderlich? Wenn ja, mit welchem Scope?
7. Welche offenen G0-05-Nachweise müssen vor der Lizenz- und einer späteren
   Legacy-Übernahmeentscheidung erfüllt sein?
8. Werden Scope, Ausnahmen, zulässige Contributor-Bedingungen und
   Rückfall-/Quarantäneverfahren auf diesen Commit standbezogen beschlossen?

## Vorbereiteter Umsetzungsplan nach Entscheidung

Die folgende Arbeit ist **nicht Bestandteil dieser PR**. Nach einem
standbezogenen menschlichen Sign-off und den erforderlichen Nachweisen folgt
eine separate kleine Implementierungs-PR:

1. Vollständigen, korrekt bezogenen Lizenztext als Root-`LICENSE` aufnehmen.
2. Scope-spezifische Lizenzhinweise und SPDX-Kennzeichnungen konsistent in
   Dateien oder Paketmetadaten setzen; keine rückwirkende Fremdcode-Änderung.
3. Projekt-`NOTICE` sowie `THIRD-PARTY-LICENSES` beziehungsweise ein
   artefaktbezogenes Register aus tatsächlichen Builds erstellen.
4. Contributor-Regeln, README-Lizenzabschnitt und Ausnahmeregeln aktualisieren.
5. Geeignete, reproduzierbare Lizenz-/SPDX-/Notice-Prüfungen in CI einrichten.
6. Source- und Artifact-SBOM sowie Verteilungsmaterial mit konkreten Builds
   prüfen.
7. Ungeklärte Legacy-Komponenten ausgeschlossen oder quarantänisiert lassen.

Ein grüner Scan, ein gemergter PR oder diese Vorlage allein erfüllt das Gate
nicht.

## Entscheidung des menschlichen Maintainers

- **Ergebnis:** <!-- Accepted oder Rejected; nicht durch Copilot ausfüllen -->
- **Entscheidungsdatum und Zeitzone:**
- **Gültiger Repositorystand / Commit:**
- **Beschlossener Core-Scope:**
- **Beschlossener SDK-Scope:**
- **Beschlossener Plugin-/Marketplace-Scope:**
- **Beschlossener Dokumentations-Scope:**
- **Beschlossene Verteilungen:**
- **Ausnahmen und Ausschlüsse:**
- **Beschlossene Contributor-/Patent-/Notice-Regeln:**
- **Entscheidung zur qualifizierten Rechtsprüfung und Nachweis:**
- **Erforderliche Bedingungen vor G0-04-Umsetzung oder Freigabe:**
- **Akzeptierte Restrisiken im Entwicklungsumfang:**
- **Nicht akzeptierte oder blockierende Risiken:**
- **Ausstehende G0-05- und Sicherheitsnachweise:**
- **Referenzierte Issues / PRs / Commits:**

## Menschlicher Sign-off

- **Name / GitHub-Kennung:**
- **Datum (UTC oder Datum mit Zeitzone):**
- **Bestätigung:** Ich habe den oben benannten Stand, die offiziellen
  Lizenztexte, die G0-05-Evidenz, den Umfang, die Risiken und den
  erforderlichen Rechts- und Reviewumfang geprüft. Die Entscheidung wird wie
  oben angegeben verbindlich.
- **Signaturform:** <!-- dokumentierter Review-Kommentar, Commit oder Freigabebeschluss -->
- **Dauerhafter Nachweis:**

Copilot darf diesen Abschnitt nicht für Daniel ausfüllen oder unterzeichnen.

## Gate-Bewertung

- **G0-04 aktuell:** `BLOCKED`
- **Grund:** Die Lizenz ist noch nicht durch Daniel verbindlich entschieden;
  Rechte-, Kompatibilitäts-, Artifact-, Advisory- und Notice-Nachweise sowie
  die Entscheidung über die qualifizierte Rechtsprüfung sind für den
  beschlossenen Umfang noch offen.
- **Bedingung für spätere Neubewertung:** Ein dauerhafter menschlicher Sign-off,
  vollständig dokumentierter Scope und alle für diesen Scope erforderlichen
  technischen und fachlichen Nachweise.
- **R0-/R1-Auswirkung:** Keine automatische R0-Freigabe und kein R1-Start.

## Prüf- und Einschränkungsvermerk

Diese PR ist ausschließlich Dokumentationsarbeit. Vorgesehen sind die
repositoryweit vorhandenen Markdown-/Struktur-, Link- und Mermaid-Prüfungen
sowie `git diff --check`. Es werden keine vollständigen Anwendungs- oder
Windows-Builds ausschließlich für diese Entscheidungsvorlage ausgeführt.
Die offiziellen Lizenztexte sind externe Referenzen; der im Internet
verfügbare Volltext ist bei einer späteren Implementierung erneut gegen die
genannten offiziellen Quellen zu prüfen.

