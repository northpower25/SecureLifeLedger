# Platform Contract: DocumentReference

## Scope

Ziel-Contract für die vollständige VitaFabric-Dokumentverwaltung.

Aktuelle Quellen im Repository:

- der generierte
  [OpenAPI-Vertrag](../../../docs/implementation/openapi.yaml);
- die maschinenlesbare
  [funktionale Baseline](../../../backend/tests/fixtures/functional-baseline/v1/document-reference.json);
- der prüfbare
  [Konformitätsnachweis](../../../backend/tests/test_functional_baseline.py).

RFC-0013 und RFC-0015 sind historische Designreferenzen, aber in diesem
Repository nicht vorhanden. Sie werden daher nicht als aktuelle, verbindliche
Spezifikation behandelt.

## FHIR-Basis

- Resource: `DocumentReference`
- FHIR: R4
- Original: `Attachment.data` oder `Attachment.url`
- Dokumentstatus: R4-bindings
- Integritätsprüfung über VitaFabric und Storage

## Platform-Pflichtfelder

- `status`
- mindestens ein `content`-Eintrag
- Attachment mit `contentType`
- sichere Referenz auf Patient
- MIME und Dateigröße
- SHA-1 in `Attachment.hash`, sofern Datei-Hash als FHIR-Hash genutzt wird;
  Sprint 02 akzeptiert ausdrücklich SHA-256 als profilspezifische Abweichung
- interne SHA-256-Integritätsmetadaten für Backup/Restore
- Originaldateiname und dokumenttypisches Coding als profiliertes Zusatzfeld
- Provenienz: Quelle, Connector, Importzeitpunkt, Original-ID und Methode
- Import, Update, Soft Delete und Purge
- explizite OCR-/AI-Trennung

## Verschobene/noch offene Elemente

- Connector Import
- OCR-Textablage
- externe Objektablage
- Bild-/JPEG-Support
- 100-MB-Grenze
- externe Document Viewer Contracts

## Akzeptierte Unterschiede

Inline-Dateien gelten als Zielablage für den aktuellen Slice, nicht als
langfristige Speicherarchitektur. Keine Datei darf ohne Provenienz, synthetische
kennzeichnung im Slice oder Consent/Capability persistiert werden. Die
Sprint-02-Ausnahme wird durch den versionierten synthetischen Fixture- und
Konformitätsnachweis beschrieben; ein weitergehender Produktionsanspruch
besteht nicht.
