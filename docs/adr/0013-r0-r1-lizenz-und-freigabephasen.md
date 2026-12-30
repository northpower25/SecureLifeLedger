# ADR 0013: R0-/R1-Scope und phasenbezogene Lizenzfreigaben

- Status: Accepted
- Datum: 2026-12-30
- Entscheider: Daniel Buhl, Produktmanager und menschlicher Maintainer
- Umfang: R0, R1, Legacy-Quarantäne und spätere Distribution

## Kontext

`G0-04-LIC-001-v1` legt `AGPL-3.0-only` als Produktstrategie für den
eigenentwickelten Core und `Apache-2.0` als spätere Strategie für ein
unabhängig entwickeltes SDK fest. Die technische R0-Inventur ist vorhanden,
aber eine vollständige Rechtekette und qualifizierte Rechtsprüfung für
LifeLedger-Legacybestand, Drittkomponenten und konkrete Auslieferungsartefakte
liegen nicht vor.

Die bisherige Dokumentation hat daraus teilweise einen pauschalen Startblocker
für jede R0- oder R1-Arbeit abgeleitet. Das ist für eine ausschließlich
isolierte Entwicklungs- und Testphase nicht erforderlich und widerspricht der
in G0-04 formulierten zeitlichen Grenze „vor relevanter Legacy-Übernahme oder
öffentlicher Verteilung“. Eine Verschiebung der Prüfung darf jedoch nicht als
Erfüllung, Freigabe oder Verzicht dargestellt werden.

## Entscheidung

Vier Freigaben werden getrennt bewertet:

1. **R0-Entwicklungsfreigabe:** Dokumentation, Governance, Toolchain und
   reproduzierbare CI mit eigenentwickelten R0-Artefakten.
2. **R1-Testfreigabe:** Isolierte Regressionstests mit synthetischen Daten und
   ein minimales Windows-Skeleton ohne produktive Legacy- oder Datenmigration.
3. **Legacy-Migrationsfreigabe:** Je konkretem Kandidaten nach Rechte-,
   Lizenz-/Notice-, SBOM- und unabhängigem Security-Nachweis.
4. **Produktiv-/Distributionsfreigabe:** Separater Maintainer-Beschluss mit
   Artefakt-, Security-, Datenschutz-, Lizenz- und Release-Nachweisen.

Die R1-Testfreigabe ist keine dieser späteren Freigaben. Die relevante
qualifizierte Rechtsprüfung bleibt `REQUIRED` und vor einer produktiven
Legacy-Übernahme oder öffentlichen Distribution verpflichtend. Ungeklärte
Legacy-Komponenten bleiben aus produktiven Build- und Laufzeitpfaden
ausgeschlossen.

## R1-Grenzen

Zulässig sind:

- der bestehende, isolierte Legacy-Regressionstest unter `.bootstrap/`;
- synthetische Daten und kontrollierte Testumgebungen;
- ein Windows-Skeleton ohne Tresor-, Sync-, Authentifizierungs- oder
  Plugin-Produktfunktionen;
- Dokumentation, Testbaselines und Quarantänegrenzen.

Nicht zulässig sind:

- produktive Übernahme oder Umlizenzierung von Legacy-Code;
- Verarbeitung echter Gesundheits- oder anderer schützenswerter Daten;
- öffentliche Distribution, Release oder produktiver Relay-Betrieb;
- Produktionskryptografie, Authentifizierungs- oder Migrationsfreigabe;
- Ableitung einer Rechts- oder Securityfreigabe aus CI oder dieser ADR.

## Lizenz

Der eigenentwickelte Software-, Konfigurations- und Automationsinhalt wird für
die R0-Entwicklungsphase unter `AGPL-3.0-only` geführt. Die Dokumentationslizenz
wird durch diese ADR nicht entschieden. `Apache-2.0` bleibt die bevorzugte,
nicht freigegebene Lizenz für ein künftig unabhängig entwickeltes SDK.
Community-Plugins benötigen eigene, je nach Kopplung geprüfte kompatible
Lizenzen. Legacy- und Drittanbieterrechte bleiben vollständig unberührt.

## Konsequenzen

Gate-Berichte dürfen die nach dieser ADR abgegrenzten R0-/R1-Teilnachweise
separat bewerten. Das Aggregat eines ursprünglichen Gates und die später
offenen Rechte-, Security- oder Verteilungsnachweise bleiben sichtbar.
Diese ADR setzt selbst keinen G0-04-, G0-05- oder G0-08-Status.

## Folgen bei Regression oder neuer Erkenntnis

Jede unklare Rechtekette, ungeplante Distribution oder Kopplung in produktive
Pfade setzt den betroffenen Teilstatus sofort auf `BLOCKED`. Tests und CI
werden gegen den konkreten Stand wiederholt; die phasenbezogene ADR wird nicht
als pauschale Risikoakzeptanz verwendet.

## Dauerhafter Entscheidungsnachweis

Maintainer-Entscheidung von Daniel Buhl am 2026-12-30. Die Annahme dieser ADR
durch den menschlichen PR-Merge ist der dauerhafte versionierte Nachweis. Eine
separate R0- oder R1-Phasenfreigabe ist damit ausdrücklich noch nicht erteilt.
