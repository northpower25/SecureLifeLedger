---
applyTo: "**/*.md"
---
# Dokumentation für Einsteiger UND Experten
Dokumentation ist ein Liefergegenstand, keine optionale Nacharbeit. Sie muss mit Code, UI und Sicherheitsverhalten im selben PR aktualisiert werden. Schreibe grundsätzlich auf Deutsch, klar und ohne unnötigen Jargon; Fachbegriffe beim ersten Auftreten erklären. Verlinke neue Anleitungen aus passenden README-/docs-Einstiegen.

## Zwei Ebenen
**Für Einsteiger:** Wozu dient die Funktion? Wann brauche ich sie? Was muss ich vorbereiten? Wie richte ich sie Schritt für Schritt ein? Was geschieht mit meinen Daten? Wie erkenne ich Erfolg, behebe Fehler und mache eine Änderung rückgängig? Erkläre Grenzen ohne falsche Sicherheitsversprechen.
**Für Experten:** Architektur, Versionen, APIs/Verträge, Datenfluss, Trust Boundaries, Schlüssel-/Berechtigungsmodell, Protokolle, Bedrohungen, Fehlermodi, Kompatibilität, Tests und Restrisiken. Verweise auf tatsächliche Implementierung und relevante RFCs/ADRs.

## Grafiken und Diagramme
- Erstelle sinnvolle Mermaid-Grafiken für Architektur, Komponenten, Datenflüsse, Authentifizierung, Consent, Schlüsselmanagement, Plugin-Isolation, Nostr/Marmot, Backup/Restore und komplexe Onboarding-/Modulabläufe.
- Wähle `flowchart` für Struktur/Entscheidungen, `sequenceDiagram` für Nachrichten-/Datenflüsse, `stateDiagram-v2` für Zustände, `erDiagram` für Modelle und `gantt` nur bei echten Terminplänen.
- Jedes Diagramm erhält einen Titel, einen kurzen Zwecktext, sprechende Labels und eine verständliche Leserichtung. Zeige relevante Offline-, Fehler- und Widerrufspfade; Farbe darf nicht die einzige Informationsquelle sein.
- Verwende Mermaid-Quelltext in Markdown-Codeblöcken mit Sprachkennung `mermaid`. Keine ASCII-Architekturbäume als Ersatz, keine ausschließlich extern gehosteten Bilder. Validiere veränderte Mermaid-Diagramme mit der im Repository vorhandenen Prüfung.
- Bei sichtbaren UI-Funktionen: echte Screenshots mit synthetischen Daten, wenn technisch möglich; Bildunterschriften und Alternativtexte. Mockups eindeutig als Konzept kennzeichnen, niemals als Beleg für fertige Funktionen.

## Aktualität und Prüfbarkeit
- Trenne Status: implementiert und getestet; implementiert, aber ungeprüft; Entwurf; geplant; offen. Keine unbewiesenen Zertifizierungs-, Datenschutz- oder Sicherheitsgarantien.
- Aktualisiere betroffene Grafiken, Anleitungen und technische Dokumente im selben PR. Prüfe interne Links, Mermaid-Syntax und bei geänderten Beispielen deren Ausführbarkeit soweit praktikabel.
- Dokumentation muss dem tatsächlichen Stand entsprechen, nicht der Zielvision. Kurze Änderungen benötigen keine dekorativen Diagramme oder zusätzlichen Freigabeprozess.
