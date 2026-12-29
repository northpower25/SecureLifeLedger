# ADR 0011: Kryptografie und Post-Quanten-Schutz

- Status: Proposed
- Datum: 2026-12-29
- Umfang: Kryptografisches Architekturdesign

## Vorschlag

Für lokale Speicherung und Übertragung soll ein später zu beschließender kryptografischer Entwurf mit dokumentierter Schutzwirkung, Schlüsselverwaltung, Migration und Post-Quanten-Evaluation entwickelt werden. Diese ADR entscheidet keine kryptografischen Primitive.

## Kontext

Der Produktbedarf verlangt Vertraulichkeit und Integrität, aber eine voreilige Primitive-Auswahl kann zu Fehlannahmen, falscher Interoperabilität oder unveränderbaren Formaten führen. Der Entwurf muss unabhängig prüfbar und migrationsfähig sein.

## Bewerte Optionen

- Ein einheitliches, später festgelegtes Kryptografieformat.
- Separate Formate für lokal, Gerätefreigabe und Backup.
- Hybride, standardisierte Verfahren mit etablierter klassischer und
  evidenzbasiert bewerteter Post-Quanten-Komponente, jeweils unabhängig geprüft.
- Kein kryptografischer Schutz bis zu einer vollständigen Sicherheitsanalyse
  (nicht als produktionsfähige Option).

## Bedrohungen

- Falsch implementierte oder falsch angewendete Kryptografie.
- Schlüsselverlust oder Schlüsselkopie.
- Unverträgliche Datenmigration.
- Spätere Post-Quanten-Anforderungen.
- Falsche Behauptung von Schutz gegen begrenzte oder unbekannte Angreifer.

## Vorgeschlagene Mitigations

- Keine kryptanalytischen oder selbstentwickelten Verfahren.
- Nutze etablierte, reviewte Bibliotheken erst nach Sicherheitsprüfung.
- Bewerte etablierte Standards und implementierte Referenzen auf Basis von
  Sicherheitsmodell, Bedrohungsdauer, Interoperabilität, Komplexität, Migration
  und unabhängigen Auditnachweisen. Keine eigene Kryptografie entwickeln.
- Ein hybrides Verfahren wird nur erwogen, wenn die Kombination standardisiert,
  unabhängig implementierbar prüfbar, interoperabel und vorab mit der
  Schlüssel-/Recovery- und Versionsstrategie kompatibel ist.
- Versionsierte Formate und Algorithmusindizes.
- Trennung von Nutzer-, Geräte-, Freigabe- und Backup-Schlüsseln als späteres Entwurfsziel.
- Backup- und Export-Recovery-Test.
- Explizite Nennungen von Nichtangriffsziel und Modellgrenzen.

## Konsequenzen bei Annahme

- Ein separater, prüfbarer Sicherheitsentwurf wird erforderlich.
- Datenformate enthalten Versions- und Schutzkontext.
- Migration, Widerruf und Recovery werden kryptografisch geplant.

## Offen

- Welche konkreten etablierten Standards werden für klassische und
  Post-Quanten-Anteile evidenzbasiert bewertet?
- Welche Bedrohungszeit und Datenhaltungsdauer rechtfertigen welchen Schutz?
- Welche Bibliotheken und Plattformimplementierungen werden unterstützt?
- Wie werden Hybrid- oder Post-Quanten-Entwürfe interoperabel migriert?

## Keine Kryptoprimitiven

Diese ADR setzt keine kryptografischen Algorithmen, Schlüsselgrößen oder
Protokollschritte fest. Die Bewertung etablierter Standards und das
Anforderungsmodell sind ausdrücklich vorgesehene Vorarbeiten und stellen noch
keine technische Festlegung dar.
