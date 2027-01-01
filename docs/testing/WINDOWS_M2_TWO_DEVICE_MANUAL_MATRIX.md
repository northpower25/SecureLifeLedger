# Windows-M2-Zwei-PC-Abnahmematrix

## Zweck und Grenze

Diese Matrix dient ausschließlich der manuellen Abnahme des Entwicklungsclients
der Phase R1 auf zwei realen Windows-x64-PCs. Sie ist keine Produkt-, Security-
oder Freigabeentscheidung. Der zu prüfende Stand wird durch den finalen PR-Commit
und den SHA-256-Wert des zugehörigen NSIS-Testinstallers identifiziert.

Die hier dokumentierten Hardware- und Relayprüfungen sind vor der tatsächlichen
Ausführung als `NOT_RUN` zu führen. Fehlende Evidenz darf nicht als `PASS`
interpretiert werden.

## Vorbereitung

| Prüfung | Erwartung | Status/Evidenz |
| --- | --- | --- |
| Beide PCs verwenden denselben finalen Installer und denselben Commit-SHA. | SHA-256 und Commit-SHA stimmen mit dem CI-Artefakt überein. | `NOT_RUN` |
| Ausschließlich synthetische Daten und keine produktiven Gesundheitsdaten verwenden. | Keine realen personenbezogenen Daten auf beiden PCs. | `NOT_RUN` |
| Windows Hello, Passkey-Anbieter, Internet und zwei unabhängige Windows-Konten verfügbar. | Hardwarepfade können tatsächlich ausgeführt werden. | `NOT_RUN` |
| PC1 und PC2 protokollieren beide Relaiseiten und Zeitpunkte. | Fehler sind zeitlich und gerätebezogen nachvollziehbar. | `NOT_RUN` |

## Passkeys

| Prüfung | Durchführung | Erwartung | Status |
| --- | --- | --- | --- |
| Einrichtung zehnmal | Neuen synthetischen Nutzer zehnmal mit Passkey bestätigen oder den Bestätigungsdialog zehnmal wiederholen. | Jede Bestätigung ist eindeutig erfolgreich oder verständlich fehlgeschlagen; kein falscher Erfolg. | `NOT_RUN` |
| Anmeldung zehnmal | Client sperren und mit Passkey zehnmal entsperren. | Jede Antwort wird höchstens einmal als Sitzung anerkannt. | `NOT_RUN` |
| Wiederherstellung zehnmal | Passkey-Wiederherstellungsschlüssel je Versuch ausführen. | Wiederholung nach einem Fehler startet mit frischem Zustand. | `NOT_RUN` |
| Abbruch und Wiederholung | Windows-Dialog abbrechen, erneut starten und bestätigen. | Kein dauerhaft ungültiger Session-Zustand. | `NOT_RUN` |
| Doppelte/verzögerte Antwort | Bestätigten Ablauf nicht doppelt abschicken; Dialog/Ablauf bei Verzögerung beobachten. | Keine Mehrfachbestätigung, Challenge wird nur einmal verbraucht. | `NOT_RUN` |

## Pairing und Initialabgleich

| Prüfung | Durchführung | Erwartung | Status |
| --- | --- | --- | --- |
| Neuer Client ohne lokalen Schlüssel | Pairing-Dialog öffnen. | Alle drei Rollen sind sichtbar; unzulässige Einladung ist deaktiviert und begründet. | `NOT_RUN` |
| Lokaler Schlüssel ohne Sync | Nur lokale Identität erzeugen, danach Dialog öffnen. | Alle drei Rollen bleiben sichtbar; bestehender Schlüssel wird nicht überschrieben. | `NOT_RUN` |
| Bestehender Sync | Auf dem autorisierten PC Dialog öffnen. | „Weiteres Gerät hinzufügen“ ist nutzbar; Neuanlage ist begründet deaktiviert. | `NOT_RUN` |
| Vertauschte Rollen | Erstabgleich einmal mit PC1 als Quelle, einmal nach Neuaufbau mit PC2 als Quelle ausführen. | Beide autorisierten Geräte können Bestand anfordern oder dessen Übertragung freigeben. | `NOT_RUN` |
| Wiederholung | Bereits bestätigten Erstabgleich erneut auslösen. | Keine doppelten Ressourcen und keine Überschreibung bestehender Zustände. | `NOT_RUN` |
| Widerruf und Re-Pairing | PC2 widerrufen, deaktivierten Workflow prüfen, erneut koppeln. | Widerruf bleibt wirksam; Re-Pairing funktioniert ohne Schlüsselersetzung. | `NOT_RUN` |

## FHIR- und Offline-Synchronisation

| Prüfung | Durchführung | Erwartung | Status |
| --- | --- | --- | --- |
| FHIR-Import PC1 → PC2 | Nach Kopplung auf PC1 einen synthetischen FHIR-Datensatz importieren und nur auf beiden Geräten „Jetzt synchronisieren“ auslösen. | PC2 erhält den Datensatz, ohne selbst eine weitere Änderung zu erstellen. | `NOT_RUN` |
| FHIR-Import PC2 → PC1 | Richtung mit neuem synthetischen Datensatz vertauschen. | PC1 erhält den Datensatz. | `NOT_RUN` |
| Mehrfache Synchronisation | Beide Seiten dreimal synchronisieren. | Keine Duplikate; IDs und Datenherkunft bleiben erhalten. | `NOT_RUN` |
| Offline-Outbox | PC1 offline, FHIR-Daten importieren, Client neu starten und wieder verbinden. | Ausstehender Eintrag bleibt erhalten und wird anschließend übertragen. | `NOT_RUN` |
| Ungültiges Event | Manipulierten oder nicht autorisierten Event-Teststand verwenden. | Event wird abgelehnt und nicht gespeichert. | `NOT_RUN` |

## Dokumentgrößen

| Prüfung | Durchführung | Erwartung | Status |
| --- | --- | --- | --- |
| Unter Grenze | Dokument mit weniger als dem aktuellen Limit importieren. | Keine Warnung; reguläre Synchronisation. | `NOT_RUN` |
| Exakt am Limit | Dokument mit exakt dem eingestellten Rohdateilimit importieren. | Bestehende Grenzregel bleibt gültig; keine pauschale Überschreitung. | `NOT_RUN` |
| Über Grenze | Dokument oberhalb des Limits importieren. | Warnung nennt Dateigröße, Grenze, lokale Folge und Einstellungspfad; „Lokal importieren“, „Abbrechen“ und Einstellungen sind möglich. | `NOT_RUN` |
| Platzhalter auf Zielgerät | Dokument oberhalb des Quelllimits importieren und synchronisieren. | Zielgerät zeigt Dateiname, Größe, Warnsymbol und „Inhalt nicht synchronisiert“; Dateiinhalt und lokale Vorschau fehlen. | `NOT_RUN` |
| Status nach Neustart | Zu großes Dokument und Ziel-Platzhalter speichern, beide Clients neu starten. | Platzhalter und persistenter Backfill-Auftrag bleiben bestehen. | `NOT_RUN` |
| Ziel-Limit erhöhen | Nur auf dem Zielgerät erhöhen. | Anfrage bleibt für das niedrigere Quelllimit blockiert; kein Quellinhalt wird übertragen. | `NOT_RUN` |
| Beide Limits erhöhen | Danach auch das Quelllimit zulässig erhöhen und synchronisieren lassen. | Inhalt wird automatisch, verschlüsselt und integritätsgeprüft übertragen; Platzhalter verschwindet ohne Duplikat. | `NOT_RUN` |
| Offline-Wiederverbindung | Quellgerät offline nehmen, Ziel-Platzhalter erneut prüfen, dann wieder verbinden. | Ausstehender Auftrag bleibt erhalten und wird nach Wiederverbindung verarbeitet. | `NOT_RUN` |
| Widerruf während Backfill | Zielgerät widerrufen, solange Inhalt noch fehlt. | Keine spätere Inhaltsantwort wird veröffentlicht oder übernommen. | `NOT_RUN` |
| Replay und Doppelklick | Sync und identisches Event mehrfach ausführen. | Genau ein Dokument und kein doppelter Download; Status wird nicht erneut verschlechtert. | `NOT_RUN` |
| Fehlende oder manipulierte Quelle | Quelldatei entfernen beziehungsweise Testpayload manipulieren. | Sichtbarer Integritätsfehler; vorhandener Platzhalter und lokale Daten bleiben unbeschädigt. | `NOT_RUN` |
| Grenze senken | Limit für ein bereits übertragenes Dokument senken. | Künftige Einschränkung ist sichtbar; bereits vorhandene Kopien werden nicht zurückgerufen. | `NOT_RUN` |

Automatisierte Ausführung für diesen v2-Entwicklungsstand:

- Untergrenze, v2-Platzhalter, beide Neustarts, Limitserhöhung, idempotente
  Ersetzung, Gerätewiderruf und gelöschte Quelle sind im Backend-Test
  `test_nostr_sync.py` abgedeckt.
- Signatur-, Größen-, Hash-, Replay- und Browser-UI-Fälle sind als Unit- und
  Integrationstests abgedeckt.
- Installer, echte Relayzustellung und die oben stehenden Windows-Zwei-PC-Fälle
  bleiben bis zum finalen CI-Artefakt `NOT_VERIFIED`.

## Ergebnisdokumentation

Für jeden Fall sind einzutragen:

- Zeitstempel und betroffene PC-Rolle;
- Installer- und Commit-SHA;
- Windows-Version, Passkey-Anbieter und verwendeter synthetischer Datensatz;
- erwartetes und tatsächliches Ergebnis;
- `PASS`, `FAIL` oder `NOT_RUN`;
- bei `FAIL` Korrelations-ID, Dauer und Fehlerklasse, jedoch keine Challenges,
  Credentials, Token, privaten Schlüssel oder Gesundheitsdaten.

Ein erfolgreicher automatisierter Lauf ersetzt diese Hardwareabnahme nicht und
begründet keine Architektur-, Release- oder Sicherheitsfreigabe.
