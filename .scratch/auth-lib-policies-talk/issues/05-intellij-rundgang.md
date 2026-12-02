# IntelliJ-Rundgang: einen Abschluss-Pfad samt Tests auswählen

Type: grilling
Label: wayfinder:grilling
Mode: HITL
Status: resolved
Assignee: Noah Ruben
Parent: [Auth-Lib und Policies: vom Berechtigungsmodell zum Abschluss](../map.md)
Blocked by: 03, 04, 08

## Question

Welche konkrete Abschluss-Operation und welche vorhandenen Tests zeigt der Vortragende
in IntelliJ, damit der Rundgang die Lernroute in der vorgesehenen Zeit belegt?

Die [beschlossene Lernroute](04-lernroute.md#answer) gibt dafür 20 Minuten vor:
etwa 10 Minuten Implementierung/Objektzugriff und 10 Minuten zugehörige Tests.
Die Leitfrage ist „Darf diese Person diesen Abschluss ändern?“.
Policy-Diagnose und konkrete VB-Kontexterkennung sind als Vertiefung für den Fragenblock vorgesehen.

Mit dem Vortragenden die Navigationsfolge aus tatsächlich vorhandenen Dateien und
Symbolen auswählen: Anwendungsoperation, Auth-Einbindung, DPL, gegebenenfalls Objektprüfung
und die passenden Tests einschließlich eines relevanten Ablehnungsfalls.
Der Rundgang muss außerdem eine attributabhängige Policy mit einer Erlaubnis zeigen:
Rolle plus Erlaubnisattribut → Policy-Ergebnis → Verwendung und Tests im Abschluss.
Ein ausschließlich rollenbasierter Aktionscheck reicht für die gewünschte Vertiefung nicht aus.
Die ausgewertete Diskussion „Fixing branch PR after previous attempt“ liefert eine weitere
Migrationsgrenze: Die Eventfeed-Client-Permission wird nicht als DPL-Eingabe abgebildet;
die neue Regel aus Service-Account-Rolle und Dispatcher-Kennung entscheidet anders.
Dieser Vorher-/Nachher-Vergleich bildet nach Einwilligung und QES einen vierminütigen
dritten Abschnitt innerhalb der unveränderten 20 Minuten.
Klären, welche Tests nur erklärt und welche live ausgeführt werden und wie die jeweiligen
Voraussetzungen sowie ein sinnvoller Ersatz bei ausbleibendem Lauf berücksichtigt werden.

Die Auflösung enthält die gewählten Einstiegspunkte, die jeweilige Aussage,
Folien-/IDE-Übergänge und das Zeitbudget.
Keine zusätzlichen Demo- oder Runbook-Dateien ohne Bedarf anlegen.

### Recherchegrundlage

Die [Recherche zu Abschluss-Implementierung und Tests](../assets/abschluss-implementierung-tests.md)
enthält sechs Kandidaten mit konkreten Einstiegspunkten und Tradeoffs, darunter
Einwilligung lesen/ändern, QES-Regel und Flag, Objektzuordnung und VB-Unterschrift.
Ihre Abschnitte zu Testverantwortungen und IntelliJ-Voraussetzungen bei der Auswahl verwenden.
Die gewählte Kombination ist Einwilligung, QES und ein kurzer Eventfeed-Migrationsvergleich;
konkrete Stationen und Live-Ausführung werden hier festgelegt.
Historische Testberichte ersetzen keine aktuelle Laufprobe des später ausgewählten Beispiels.
Der [aktualisierte IntelliJ-Quellenstand](../assets/intellij-quellenstand.md) enthält die am
13.10. erneut geprüften Dateien, Symbole, Testbeschreibungen und Laufvoraussetzungen im
aktuellen `wt-abschluss/develop`-Checkout.
Die [Recherche zu den Migrationsgrenzen](../assets/migrationsgrenzen.md) enthält den
abweichenden finalen Eventfeed-Stand im eigenen Worktree, historische Konfiguration,
finale DPL und parameterisierte Testgegenbeispiele.

## Comments

- Der Vortragende weist beim Vorschlag „Einwilligung ändern“ auf den fehlenden fortgeschrittenen Teil mit einer Erlaubnis hin. Die endgültige Auswahl muss zusätzlich eine attributabhängige Regel abdecken. QES ist dafür ein belegter Kandidat; die konkrete Kombination der Beispiele ist noch nicht bestätigt.
- Kombination bestätigt: „Einwilligung ändern“ als kurzer Basisfall für Policy plus Objektzugriff, QES als Vertiefung mit Rolle plus DVAG-Erlaubnis. Bei den Tests sowohl die DPL-Regelauswertung als auch die Verwendung der Policy-Ergebnisse in der Anwendung erklären.
- Quellenabgleich vom 13.10.: Der frühere Integrations-Worktree existiert nicht mehr; die relevanten Beispiele und Tests sind im aktuellen `develop`-Checkout vorhanden und inhaltlich unverändert. Die noch offene Live-Ausführungsentscheidung ist von dieser Quellenprüfung getrennt.
- Neuer Quellenhinweis des Vortragenden: In „Fixing branch PR after previous attempt“ wurde diskutiert, dass die bisherige Autorisierung nicht immer 1:1 migriert werden kann. Die [Recherche zu den Migrationsgrenzen](08-migrationsgrenzen.md) klärt die konkreten Fälle vor der endgültigen Festlegung des Rundgangs.
- Recherche abgeschlossen: Gemeint ist `permission.ki.abschluss.lesen`. Einwilligung und QES decken diese konkrete Migrationsgrenze noch nicht ab. Der finale Eventfeed-Stand verwendet eine Kennungsliste, nicht die zwischenzeitlich diskutierte pauschale Service-Account-Regel.
- Am 15.10. bestätigt: Eventfeed als dritter, vierminütiger Abschnitt nach Einwilligung und QES innerhalb der insgesamt 20 Minuten. Gezeigt werden alte Bedingung, finale Policy und zwei unterscheidende Testfälle.
- Am 19.10. bestätigt: Unit- und ausgewählte Integrationstests direkt aus IntelliJ ausführen und erklären. Kein separat gestarteter Docker-Anwendungsstack; Testcontainers für MSSQL bleibt im Hintergrund. Vor dem Vortrag einmal laufen lassen, um Voraussetzungen und Dauer zu prüfen.

## Answer

Der Rundgang ist im Gespräch einschließlich der Live-Testausführung bestätigt.
Er zeigt **Einwilligung → QES-Erlaubnis → Eventfeed-Migrationsgrenze** in 20 Minuten.
Die Implementierung und ihre Tests werden jeweils zusammenhängend erklärt, statt
alle Code-Stationen und danach alle Tests getrennt abzuarbeiten.

### Gewählte Stationen

Alle drei Beispiele liegen inzwischen im selben `wt-abschluss/develop`-Checkout.
Die am 19.10. geprüften Quellen, Symbole und Zeilen stehen im
[IntelliJ-Quellenstand](../assets/intellij-quellenstand.md#aktualisierung-vom-19102026).

1. **Einwilligung als Basisfall:** Von Aufrufen/Tätigen in der lokalen DPL zu `EinwilligungenController`, den getrennten Ausdrücken `hasPolicy` und `hasAccessToAbschluss` und der gespeicherten Objektzuordnung in `AccessAuthorizationServiceV2` navigieren.
   Die Tests `Tätigenpolicy erlaubt das Speichern einer Einwilligung` und `Temporäre IDVB-Vertretung darf lesen aber keine Einwilligung ändern` zeigen erfolgreiche Mutation, Ablehnung, unveränderten Readback und berechtigte Kontrolländerung.
2. **QES als attributabhängige Vertiefung:** VB ohne und mit `dvag-erlaubnisse=qes` in DPL und `AbschlussPoliciesTest` gegenüberstellen.
   Aufrufen und Tätigen bleiben gleich; die zusätzliche QES-Policy unterscheidet sich.
   Über `BerechtigungRolleService` und den Abschlussabruf zum DTO-Flag `gueltigeQesSchulungVorhanden` führen.
   `Abschlussabruf prüft Aufrufpolicy und liefert das QES-Schulungsrecht` zeigt denselben erlaubten Abruf mit Flag true/false und die Ablehnung ohne Aufrufpolicy.
3. **Eventfeed als vierminütiger Abschluss:** Historische Client-Permission-Bedingung, finale DPL-Regel aus `service-account` plus Dispatcher-Kennung und die zwei unterscheidenden Testgruppen in `SecurityFilterIntegrationTest` gegenüberstellen.
   Dispatcher ohne alte Permission darf nun lesen; anderer Service Account mit alter Permission wird nun abgewiesen.
   Das ist eine bewusste neue Freigaberegel, keine bewiesene Rekonstruktion aller bisherigen Berechtigten.

Die [Migrationsrecherche](../assets/migrationsgrenzen.md) enthält die historische
Vergleichsgrundlage, insbesondere Commit `305547744`.
Ein Lauf der heutigen Eventfeed-Tests belegt die neue Regel, nicht automatisch das alte Verhalten.
Die zwischenzeitliche pauschale Freigabe aller Service Accounts wird nicht als finaler Stand gezeigt.

### Testvorführung und Aussagegrenzen

- QES-Unit-Test und ausgewählte Einwilligungs-, QES- und Eventfeed-Integrationstests live aus IntelliJ ausführen und ihre Eingaben und Assertions erklären.
- DPL-Regelmatrix: direkte Rollen-/Attribut-Eingaben prüfen die Herleitung der Policies, nicht die Tokenverarbeitung.
- Fachliche Integrationstests: vorgegebene Authorities prüfen Durchsetzung, gespeicherte Fachwirkung und QES-Flag, nicht die Herleitung der Policies aus Tokens.
- Eventfeed-Integrationstests: synthetische signierte Tokens durchlaufen die Auth-Lib-/Policy-Verarbeitung; dies ist kein Nachweis produktiver IAM-Zuweisungen.
- Testinfrastruktur ist kein eigener Demonstrationsschritt: kein separat hochzufahrender Docker-Gesamtstack. Spring, WireMock und MSSQL-Testcontainers gehören zum JUnit-Testaufbau.

### Zeit und Übergänge

Der vereinbarte Rahmen bleibt 20 Minuten, ungefähr je zur Hälfte Implementierung und Tests.
Die ersten 16 Minuten gehören Einwilligung und QES einschließlich ihrer Testläufe;
die letzten vier Minuten dem bestätigten Eventfeed-Vergleich einschließlich Testaussage.
Dies ist ein Vortragsbudget, keine gemessene Testlaufzeit.

Die Übergangsfolie führt die allgemeine Frage aus Teil 1 zu
„Darf diese Person diesen Abschluss ändern?“ und leitet nach IntelliJ über.
Nach dem Rundgang zurück zur knappen visuellen Zusammenfassung und den Publikumsfragen wechseln.
Sichtbare Folien bleiben ASCII-Schaubilder; der konkrete Code wird in IntelliJ gezeigt.

### Vorbereitung und Ersatz bei Laufproblemen

Vor dem Vortrag die ausgewählten Tests im tatsächlich gezeigten Codestand einmal ausführen,
IDE-Konfiguration und Testcontainers-Voraussetzungen prüfen und Laufzeiten feststellen.
Die Recherche hat diese Laufprobe nicht ausgeführt und behauptet keine aktuellen grünen Ergebnisse.
Die Vorbereitung ist Teil der späteren Vortragsausarbeitung, keine weitere Planungsentscheidung.

Wenn ein Live-Lauf ausbleibt, an denselben Testeingaben und Assertions weiter erklären
und gegebenenfalls das vorab verifizierte Ergebnis des benannten Codestands zeigen.
Einen fehlgeschlagenen oder ausgebliebenen Live-Lauf nicht als erfolgreich darstellen;
keine Infrastrukturdiagnose während des Vortrags beginnen.
Keine zusätzlichen Demo- oder Runbook-Dateien erforderlich.
