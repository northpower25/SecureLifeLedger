# Produktumfang

## In Scope

### Kern

- Lokale Verwaltung von Kontakten, Dokumenten, Notizen, Terminen und Beziehungen.
- Verschlüsselte lokale Ablage als Zielarchitektur, einschließlich Metadaten und Anhängen.
- Export, Import und dokumentierte Migration.
- Lokale Suche und Filterung.
- Offline-fähige Bedienung und Synchronisation mit ausdrücklicher Konfiguration.
- Nostr als verpflichtende Integrations- und Identitätstransportebene, sobald reale Synchronisation oder Austausch implementiert wird.
- Migration zu Marmot als offenem Teil des vorgeschlagenen Nostr-Entwurfs; Marmot ist kein bereits beschlossener Standard.
- Rollen-, Zugriffs- und Teilenachweise auf Geräte- und Nutzerebene.
- Einschränkungs-, Widerrufs- und Archivierungsunterstützung für freigegebene Daten.
- Wiederherstellung aus Benutzer-Backups.
- Plattformbegrenzte Plugin-Schnittstellen mit klaren Berechtigungen.

### Windows-Erstveröffentlichung

- Native Desktop-Integration und Windows-Paketierung.
- Lokale Datenablage ohne Internetzugang.
- Sicherer Umgang mit Systemzuständen, Sperrbildschirm und Update-Kanälen.
- Import/Export mit Sichtbarkeit über enthaltene Daten.

## Zwölf ausdrücklich geplante Funktionsbereiche

Die folgenden Bereiche gehören zur langfristigen Produktvision. Sie sind ausdrücklich keine R0-Implementierung und werden erst nach Entwurf, Bedrohungsmodell, Tests und freigegebenen Entscheidungen umgesetzt.

1. **Identity:** Lokale, unabhängige Identitätsführung mit optionaler Geräte- und Schlüsselbindung.
2. **Verschlüsselter Speicher:** Verschlüsselte lokale Ablage für strukturierte Daten, Metadaten und Anhänge; das technische Verfahren bleibt Proposed.
3. **Nostr/Marmot:** Nostr als verbindliche Integrationsrichtung und Marmot als vorgeschlagene Migrationsoption für Geräte- und Datenaustausch.
4. **Passwörter/Passkeys:** Geplante Verwaltung oder sichere Anbindung von Passwort-, Passkey- und Mehrfaktor-Funktionen mit Benutzerkontrolle.
5. **Dokumente/PDF/OCR:** Lokale Verwaltung, Metadaten, Import, Dokumentvorschau und optionales OCR mit erklärbarer Datenverwendung.
6. **Health:** Lokale Ablage und Darstellung von Gesundheitsinformationen mit besonderen Datensparsamkeits- und Freigaberegeln.
7. **Kalender/Kontakte/Aufgaben/Kollaboration:** Organisationsfunktionen für Termine, Kontakte und Aufgaben sowie kontrollierte gemeinsame Nutzung.
8. **Tor/VPN:** Optional unterstützte Netzwerk-Privatsphäre für konfigurierte Synchronisations- und Relay-Verbindungen; kein garantierter Anonymitätsnachweis.
9. **Sicherer Browser:** Ein später zu entwerfender, begrenzter Browser- oder Zugangskanal für ausgewählte Inhalte mit isolierten Datenrechten.
10. **Community-Module:** Von der Community geprüfte Erweiterungen mit klaren Lizenzen, Revisionszuständen, Capabilities und Isolation.
11. **Backups/Nachlass:** Verschlüsselte Benutzer-Backups, Wiederherstellung, Notfallzugriff und kontrollierte Nachlassübergabe nach ausdrücklicher Prüfung.
12. **Lokale KI:** Optional lokale Analysen, Suche oder Klassifikation ohne notwendige Cloudübertragung und mit sichtbaren Daten- und Modellgrenzen.

## Explizit außerhalb des ersten Umfangs

- Mobilfunk- oder Mobil-App-Betreibermodelle.
- Serverseitige Geschäftslogik oder Hosting als Pflichtkomponente.
- Zentrales Nutzer-, Identitäts- oder Abrechnungskonto.
- Automatische Backups in fremden Diensten.
- Verteilte Löschung auf fremden Infrastrukturkomponenten.
- Vollständige Browser-, Cloud-, Freigabe- oder Plugin-Sicherheit, bevor der jeweilige Bedrohungsentwurf freigegeben ist.
- Garantierte Volltextsuche über verschlüsselte Daten ohne entschlüsselte lokale Indexdaten.
- Nicht dokumentierte Telemetrie.

## Produktgrenzen

Das lokale Datenformat ist ein Vertriebs-, Export- und Migrationsvertrag, aber kein Beweis für Integrität oder Vertraulichkeit. Ein Plugin erhält nur die ausdrücklich beschlossenen Fähigkeiten. Ein Relay kann Daten nur nach seinen eigenen Regeln löschen oder zurückhalten; das Produkt kann keine Löschgarantie dafür geben.

## Release-Ablehnungskriterien

Eine Version darf keine Kernfunktion als „fertig“ kennzeichnen, wenn:

- der Datenfluss nicht dokumentiert ist,
- Geheimnisse oder Nutzdaten unbeabsichtigt protokolliert werden,
- ein Benutzer keine lokale Einrichtung, Export oder Löschung findet,
- die Offline-Funktion eine verborgene Netzwerkabhängigkeit hat,
- Freigaben ohne sichtbaren Empfänger-, Zweck- oder Widerrufsstatus existieren,
- Plugin-Rechte nicht nachvollziehbar begrenzt werden,
- die Backup- oder Wiederherstellungs-Grenze nicht getestet ist,
- eine nicht implementierte Sicherheitsfunktion als vorhanden dargestellt wird.

## Transparenz über Nichtimplementierung

Bis zur verbindlichen Entscheidung und Implementierung gelten folgende Funktionen als nicht umgesetzt:

- Kein konkreter kryptografischer Algorithmus,
- keine kryptografische Schlüsselhierarchie,
- keine quantenresistente Kryptografie,
- kein produktiv nutzbarer Marmot-Stack,
- keine finale Backup/Recovery-Spezifikation,
- kein finaler Geräte- oder Identitätstrust,
- keine Plugin-Produktfreigabe,
- keine garantierte Relay-Löschung,
- keine garantierte Datenlöschung auf SSD, Verschlüsselungsmodulen oder Betriebssystemproxies.
