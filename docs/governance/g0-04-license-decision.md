# G0-04: Lizenz- und Verteilungsentscheidung

## Metadaten

- **Decision ID:** `G0-04-LIC-001-v1`
- **Status:** `CONDITIONAL`
- **Rechtsprüfungsstatus:** `REQUIRED – PENDING`
- **Freigabe- und Umsetzungsstatus:** `BLOCKED`
- **Freigabeumfang:** `CORE`
- **Entscheidungsinhaber:** Daniel Buhl, Produktmanager und menschlicher
  Maintainer
- **Beschlussdatum:** 29.12.2026
- **Zugehöriges Issue:** [SecureLifeLedger #9](https://github.com/northpower25/SecureLifeLedger/issues/9)
- **Abhängige Nachweise:**
  [SecureLifeLedger #7](https://github.com/northpower25/SecureLifeLedger/issues/7),
  [SecureLifeLedger #8](https://github.com/northpower25/SecureLifeLedger/issues/8)
- **Zugehöriger Entscheidungsnachweis:**
  `SecureLifeLedger #14`
- **Zugehöriger PR und Commit:** Beim Merge dieses Dokuments standbezogen
  nachzuführen.
- **Versionierung:** Sachliche Änderungen nach Beginn der Maintainer-Prüfung
  erhalten eine neue `v`-Version; die alte Fassung bleibt historisch verlinkt.

Dieser dokumentierte Beschluss legt die Lizenzstrategie auf Produktebene
bedingt fest. Er ist weder Rechtsrat noch eine abschließende rechtliche
Lizenzierungs-, Migrations- oder Distributionsfreigabe. Der Status
`CONDITIONAL` umfasst ausschließlich eigene, nachweislich entsprechend
lizenzierbare Core-Komponenten. Bis zur Erfüllung aller Bedingungen werden
keine Root-`LICENSE`, projektweiten SPDX-Kennzeichnungen, Fremd- oder
Legacy-Umlizenzierungen oder öffentlichen Distributionen umgesetzt.

## Executive Summary

Als verbindliche Produktstrategie wird `AGPL-3.0-only` für den eigens
entwickelten SecureLifeLedger-Kern beschlossen. Ein unabhängig entwickeltes
Plugin-SDK soll perspektivisch unter `Apache-2.0` stehen; diese SDK-Lizenz
liegt außerhalb des aktuellen Freigabeumfangs. Community-Plugins dürfen
grundsätzlich eigene kompatible Lizenzen tragen. Bestehende Rechte und
Lizenzpflichten an Legacy- und Drittanbieter-Komponenten bleiben unberührt,
die Dokumentationslizenz ist nicht entschieden.

Die Entscheidung ist technisch begründet, aber durch wesentliche offene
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
5. Eine qualifizierte Rechtsprüfung ist vor relevanter Legacy-Übernahme oder
   öffentlicher Verteilung erforderlich.

G0-04 bleibt deshalb `BLOCKED`. Die bedingte Entscheidung löst weder die
Übernahme von Legacy-Code noch eine R0-/R1- oder Releasefreigabe aus.

## Evidenzklassen

| Klasse | Bedeutung in dieser Vorlage |
| --- | --- |
| Nachgewiesener Fakt | Direkt am genannten Commit, in einem offiziellen Lizenztext oder im repositoryweit versionierten Nachweis belegt. |
| Technische Bewertung | Hergeleitete Empfehlung zur Architektur, Kopplung oder Verteilung; keine Rechtsauslegung und keine Freigabe. |
| Rechtliche Unsicherheit | Eine konkrete Rechtsfrage ist offen oder kann aus der technischen Evidenz nicht belastbar beantwortet werden. |
| Maintainer-Entscheidung | Muss Daniel ausdrücklich, datiert und auf einen konkreten Stand bezogen treffen. |

## Bedingte Maintainer-Entscheidung

| Entscheidungsfeld | Präferenz |
| --- | --- |
| Lizenzmodell | AGPL-3.0-only für den eigenen Core; Apache-2.0 für ein unabhängig entwickeltes SDK als bevorzugte, noch nicht freigegebene Strategie |
| Community-Plugins mit eigenen kompatiblen Lizenzen | Grundsatzbeschluss; konkrete Kompatibilität bleibt offen |
| Qualifizierte Rechtsprüfung vor Übernahme/Verteilung | Erforderlich; Ergebnis ausstehend |
| Entscheidungsstatus | CONDITIONAL – Produktstrategie, keine rechtliche Freigabe |
| Status der endgültigen Lizenzfreigabe | NOT APPROVED |
| G0-04 | BLOCKED |

Die Entscheidung bedeutet:

1. Der SecureLifeLedger-Plattformkern soll vorzugsweise unter `AGPL-3.0-only`
   stehen.
2. Ein unabhängig entwickeltes und rechtlich abgrenzbares Plugin-SDK soll
   vorzugsweise unter `Apache-2.0` stehen.
3. Community-Plugins sollen eigene kompatible Lizenzen verwenden dürfen,
   soweit die konkrete Kopplung und Lizenzlage dies erlauben.
4. Bestehende Legacy-Lizenzen, Copyright-Hinweise und Drittanbieterpflichten
   bleiben unangetastet.
5. Eine qualifizierte menschliche Rechtsprüfung ist vor relevanter
   Legacy-Übernahme oder öffentlicher Verteilung erforderlich.

Nicht freigegeben sind die produktive Legacy-Übernahme, die Umlizenzierung
fremder Beiträge, die öffentliche Produkt- oder Binärdistribution, die
endgültige SDK-Lizenzierung, eine pauschale Plugin-Freigabe sowie eine
automatische R0- oder R1-Phasenfreigabe.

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
aktuellen Stand führen offene Fragen wegen der ausstehenden Rechtsprüfung und
fehlenden Nachweise zu `BLOCKED` oder Quarantäne.

```mermaid
flowchart LR
  E["Eigener neuer Code"] --> S["Scope: Core, SDK oder Dokumentation"]
  L["Legacy-/Fremdcode"] --> P["Provenienz, Rechte, Lizenz und Notices"]
  S --> R["Lizenz- und Kopplungsprüfung"]
  P --> R
  R -->|offene Frage| B["BLOCKED / Quarantäne"]
  R -->|Evidenz vollständig| D["Menschliche Maintainer-Entscheidung"]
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

Bei wesentlichen offenen Rechtsfragen ist die fachlich qualifizierte Klärung aus
[Issue #21](https://github.com/northpower25/SecureLifeLedger/issues/21)
verpflichtend und die betroffene Übernahme oder Verteilung blockiert zu lassen.
Copilot nimmt diese Fachentscheidung nicht vor.

## Qualifizierte Rechtsprüfung

- **Rechtsprüfung erforderlich:** `REQUIRED`
- **Ergebnisstatus:** `PENDING`
- **Betroffener Zeitpunkt:** Vor einer relevanten Legacy-Codeübernahme oder
  öffentlichen Verteilung.
- **Qualifizierung:** Die Prüfung muss durch eine hierfür qualifizierte
  menschliche Fachperson erfolgen.
- **Mindestens zu prüfen:**
  1. Urheber- und Contributor-Rechte einschließlich möglicher Drittbeiträge;
  2. `AGPL-3.0-only` und die tatsächlichen Lizenzberechtigungen;
  3. direkte und transitive Abhängigkeiten, insbesondere Python, Rust, MDK,
     Nostr/Marmot, SQLCipher und OpenSSL;
  4. Copyright-, Notice-, Patent- und Quellcodebereitstellungspflichten;
  5. technische Trennung zwischen Core und unabhängigem SDK;
  6. Lizenzfolgen für Windows-Desktop, Mobile, NAS/Docker und gehostete
     Dienste im konkreten Verteilungsumfang;
  7. Konflikte und erforderliche Ausnahmen.
- **Auswirkung eines offenen oder negativen Befunds:** Sperrung der
  betroffenen Komponente oder des betreffenden Distributionsumfangs.

Scanner, automatische Prüfungen oder Copilot-Analysen ersetzen diese
qualifizierte Prüfung nicht.

## Bedingungen der endgültigen Lizenzfreigabe

- [ ] Der Core-Lizenzumfang ist datei- und komponentenbezogen dokumentiert.
- [ ] Rechte an den betroffenen eigenen Komponenten sind nachgewiesen.
- [ ] Relevante Fremd- und Legacy-Komponenten sind gesondert inventarisiert.
- [ ] Die qualifizierte Rechtsprüfung für Übernahme oder Verteilung liegt vor.
- [ ] Lizenzkonflikte sind behoben oder betroffene Komponenten ausgeschlossen.
- [ ] Lizenztexte, SPDX-Metadaten und Notices sind geprüft.
- [ ] Die endgültige Lizenzimplementierung wurde in einer separaten PR geprüft.
- [ ] Das Ergebnis wurde in der einmaligen R0-Phasenentscheidung berücksichtigt.

## Arbeitsfreigabe für GitHub Copilot

Copilot darf die bedingte Entscheidung durch Analysen, Dokumentation, Lizenz-
und Scope-Matrizen, Entwürfe von Lizenztexten und Metadaten sowie
automatisierte Konsistenz-, SPDX-, Lizenz- und Dokumentationsprüfungen
vorbereiten. Offene Rechtsfragen und nachvollziehbare Blocker-Issues dürfen
dokumentiert werden.

Nicht freigegeben sind automatische Rechtsfreigaben, eine Änderung auf
`APPROVED`, ungeprüfte Codeübernahmen, Releases oder die Schließung des
R0-Gates. Entwürfe von Lizenztexten und Metadaten sind ausdrücklich als
ungeprüft zu kennzeichnen.

## Vorbereiteter Umsetzungsplan nach Entscheidung

Die folgende Arbeit ist **nicht Bestandteil dieser PR**. Nach der
qualifizierten Rechtsprüfung und der standbezogenen menschlichen Entscheidung
folgt eine separate kleine Implementierungs-PR:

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

- **Ergebnis:** `CONDITIONAL`; endgültige Freigabe `NOT APPROVED`
- **Entscheidungsdatum:** 29.12.2026
- **Beschlossener Core-Scope:** Eigene, nachweislich lizenzierbare
  Core-Komponenten unter `AGPL-3.0-only`; Fremd- und Legacy-Code ausgeschlossen.
- **Beschlossener SDK-Scope:** `Apache-2.0` nur als bevorzugte spätere
  Strategie für ein unabhängig entwickeltes Plugin-SDK; derzeit nicht
  freigegeben.
- **Plugin-Scope:** Eigene kompatible Lizenzen sind grundsätzlich zulässig;
  technische und rechtliche Kompatibilität bleibt je Plugin zu prüfen.
- **Dokumentations-Scope:** Separate Lizenzierung nicht entschieden.
- **Beschlossene Verteilungen:** Keine öffentliche Distribution freigegeben.
- **Ausnahmen und Ausschlüsse:** Keine Umlizenzierung fremder Beiträge oder
  pauschale Übernahme von Legacy-Code, keine automatische R0-/R1-Freigabe.
- **Qualifizierte Rechtsprüfung:** `REQUIRED – PENDING`.
- **Bedingungen:** Sämtliche im vorigen Abschnitt aufgeführten Punkte.
- **Akzeptierte Restrisiken im Entwicklungsumfang:** Analyse, Dokumentation,
  Entwurf von Registern und Metadaten sowie automatisierte Prüfungen.
- **Nicht akzeptierte oder blockierende Risiken:** Offene Rechteketten,
  ungeprüfte Fremd- oder Legacy-Komponenten, offene Lizenzkonflikte und
  fehlender unabhängiger Rechtsnachweis.

## Menschlicher Sign-off

- **Name:** Daniel Buhl, Produktmanager und Maintainer
- **Datum:** 29.12.2026
- **Bestätigung:** Die beschriebene bedingte Lizenzstrategie wird bestätigt.
  Die endgültige rechtliche Freigabe, ungeprüfte Legacy-Übernahmen und
  öffentliche Distribution bleiben ausgeschlossen.
- **Signaturform:** Dokumentierter GitHub-Entscheidungsbeschluss.
- **Dauerhafter Nachweis:** `northpower25/SecureLifeLedger#14`;
  `G0-04-LIC-001-v1`.

Der vorstehende Abschnitt gibt den vom menschlichen Maintainer in seinem
Entscheidungsbeschluss formulierten Sign-off wieder. Copilot gibt keinen
eigenständigen menschlichen Sign-off ab.

## Gate-Bewertung

- **G0-04 aktuell:** `BLOCKED`
- **Grund:** Die Produktstrategie ist bedingt entschieden; die qualifizierte
  Rechtsprüfung, Rechte-, Kompatibilitäts-, Artifact-, Advisory- und
  Notice-Nachweise sowie die endgültige Lizenzimplementierung sind noch offen.
- **Bedingung für spätere Neubewertung:** Alle aufgeführten Bedingungen,
  insbesondere die qualifizierte Rechtsprüfung aus Issue #21, und eine
  separate geprüfte Implementierungs-PR.
- **R0-/R1-Auswirkung:** Keine automatische R0-Freigabe und kein R1-Start.

## Prüf- und Einschränkungsvermerk

Diese PR ist ausschließlich Dokumentationsarbeit. Vorgesehen sind die
repositoryweit vorhandenen Markdown-/Struktur-, Link- und Mermaid-Prüfungen
sowie `git diff --check`. Es werden keine vollständigen Anwendungs- oder
Windows-Builds ausschließlich für diese Entscheidungsvorlage ausgeführt.
Die offiziellen Lizenztexte sind externe Referenzen; der im Internet
verfügbare Volltext ist bei einer späteren Implementierung erneut gegen die
genannten offiziellen Quellen zu prüfen.

