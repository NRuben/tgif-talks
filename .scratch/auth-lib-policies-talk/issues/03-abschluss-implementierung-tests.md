# Abschluss als Beleg: Implementierung und Teststrategie nachvollziehen

Type: research
Label: wayfinder:research
Mode: AFK
Status: resolved
Assignee: Noah Ruben
Parent: [Auth-Lib und Policies: vom Berechtigungsmodell zum Abschluss](../map.md)
Blocked by:

## Question

Wie setzt der Abschluss die angestrebte Autorisierung konkret um, und welche vorhandenen
Tests belegen welche Eigenschaften und Grenzen dieser Implementierung?
Welche Dateien und Testfälle eignen sich als zusammenhängende Kandidaten für einen
geführten IntelliJ-Rundgang, und wo weicht der Code noch von der Zielarchitektur ab?

Ausgehend von [Quellen für Auth-Lib, Policies und Abschluss](../sources.md):
Integrations-Worktree, ergänzenden Test-Worktree, Policy-Portierung, lokale Entscheidungs-Maps
und tatsächliche Sessions zu PermissionEvaluator, Token-Nutzung, Kotlin-Testmigration,
DPL-Regelmatrix und Policy-Portierung gegeneinander prüfen.
Spätere Entscheidungen müssen frühere verworfene Testansätze erkennbar ablösen.

Den Weg von einer konkreten Anwendungsoperation über Policy- und Objektprüfung bis
zu relevanten Tests mit Dateipfaden, Symbolen und Zeilen belegen.
Die Verantwortungsgrenzen der vorhandenen Testarten erklären; nicht aus Testnamen
auf tatsächlich abgedecktes Verhalten schließen.
Test- und Laufzeitvoraussetzungen aus den Projektdateien ermitteln, ohne Tests auszuführen.
Branch/Commit und uncommittete Abweichungen als Quellenstand benennen.
Kandidaten sammeln; die didaktische Auswahl trifft ein anschließendes HITL-Ticket.

Asset: [Recherche zu Abschluss-Implementierung und Tests](../assets/abschluss-implementierung-tests.md).

## Answer

Die aktuelle Abschluss-Integration trennt Policy-Prüfung und konkreten Objektzugriff bereits
über eigene SpEL-Ausdrücke.
Der belegte Pfad „Einwilligung ändern“ führt von DPL und Controller über VB-/Vertreter-/Kunden-/SMS-Zuordnung
und fachliche Guards bis zu persistierter Mutation beziehungsweise unverändertem Readback nach Ablehnung.
Die vorhandenen Tests prüfen getrennt eigene DPL-Regeln, Endpunkt-/Fachwirkungen mit vorgegebenen
Policies sowie Filter und echte HTTP-Fehlerantworten.
Der frühere zusätzliche Playwright-/Docker-JWT-Testansatz wurde ausdrücklich durch Kotlin ersetzt.

Das [Recherche-Asset](../assets/abschluss-implementierung-tests.md) enthält konkrete Dateien,
Symbole und Zeilen, Branch-/Commitstände, ausgewertete Sessionstellen, IntelliJ-Voraussetzungen
sowie Rundgangskandidaten mit Tradeoffs.
Die didaktische Auswahl bleibt beim anschließenden HITL-Ticket.

Wichtige Quellenkonflikte: ältere Angaben zu fünf Policies, Innendienst-Ausschluss und
`hasPolicy` ohne `POLICY_` sind gegenüber dem aktuellen Code überholt.
Die aktuelle zentrale Portierung ist bytegleich zur Abschluss-DPL, aber drei verwendete Rollen
fehlen im zentralen Katalog; vier Draft-PRs sind aus der Portierungssession belegt.
Der aktuelle Katalog enthält `vb-qes` bereits, während der gepinnte Abschluss-Teststack weiterhin
eine dokumentierte Assistenz-Ablehnung erwartet.

Lücken: keine aktuelle Laufprobe oder vollständige Systemabnahme, kein tatsächlicher Deploymentnachweis,
kein nachgewiesener echter Tokenpfad für vererbtes QES und offene fachliche Abnahme der vereinheitlichten
Vertreterzugriffe.
Tests, Builds und JAR-Inspektion wurden nicht ausgeführt; Quellenrepositories wurden nicht geändert.
Diese abgegrenzten Nachweislücken blockieren die beantwortete Recherchefrage nicht.
