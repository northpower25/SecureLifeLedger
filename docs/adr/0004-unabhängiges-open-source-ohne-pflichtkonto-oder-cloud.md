# ADR 0004: Unabhängiges Open Source ohne Pflichtkonto oder Cloud

- Status: Accepted
- Datum: 2026-12-29
- Umfang: Produkt- und Governanceentscheidung

## Entscheidung

SecureLifeLedger wird als unabhängig nutzbares Open-Source-Projekt entwickelt. Kein Pflichtkonto, kein Anbieter-Backend und kein Cloud-Abonnement dürfen für Installation, Kernbetrieb, Datenexport oder lokale Nutzung erforderlich sein.

## Kontext

Nutzerkontrollierte Daten dürfen nicht von proprietären Diensten, zentraler Anbieteridentität oder der Existenz eines kommerziellen Dienstes abhängen.

## Gründe

- Transparenz und unabhängige Prüfung.
- Kein Anbieter ist Voraussetzung für lokale Verfügbarkeit.
- Export und Migration müssen möglich sein, unabhängig von einem Unternehmen.

## Konsequenzen

- Optionaler Hosting- oder Anbieterstatus wird klar getrennt.
- Repository und Build müssen ohne Betreibergeheimnis auskommen.
- Alle Kernfeatures werden in einer lokalen, unabhängigen Variante definiert.
- Lizenz- und Lieferkettenprüfung wird Teil der Release-Vorbereitung.

## Nicht beschlossen

Nicht festgelegt sind Lizenztext, Organisationsform, Finanzierung, Hostingangebot oder exakte Release-Governance.

## Offene Fragen

- Welche Open-Source-Lizenz wird gewählt?
- Wie werden Governance, Vulnerability-Disclosure und Maintainer-Rechte geregelt?
- Welche optionalen Dienste dürfen angeboten werden, ohne Kernabhängigkeiten zu erzeugen?
