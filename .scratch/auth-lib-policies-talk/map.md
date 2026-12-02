# Auth-Lib und Policies: vom Berechtigungsmodell zum Abschluss

Label: wayfinder:map
Status: resolved

## Destination

Ein fachlich belegter, umsetzungsreifer inhaltlicher und didaktischer Plan für eine
deutschsprachige 90-Minuten-Presenterm-Präsentation über Auth-Lib und Policies.
Der Plan klärt Teil 1 zu Begriffen und Nutzung sowie Teil 2 zur Abschluss-Implementierung
und ihren Tests einschließlich eines geführten IntelliJ-Rundgangs.

## Notes

- Zielgruppe: Entwickler:innen mit Projektwissen; kein Vorwissen zur neuen Auth-Lib oder zu DPL voraussetzen.
- Lernziel: Autorisierungsentscheidungen nachvollziehen und eine policy-geschützte Abschluss-Funktion implementieren und testen können.
- Der 90-Minuten-Rahmen umfasst beide Teile, IntelliJ, Fragen und Puffer; die beschlossene Aufteilung steht in [Lernroute: beide Talk-Teile in 90 Minuten verbinden](issues/04-lernroute.md#answer).
- Teil 1: Permissions vs. Policies, Rollen, DVAG-Erlaubnisse, Sperrvermerke, weitere Rollenattribute sowie Auth-Lib und Policy Engine aus Anwendungssicht.
- Teil 2: konkrete Implementierung im Abschluss und deren Tests; dafür wechselt der Vortrag nach IntelliJ.
- Zielarchitektur als Leitbild; bei jeder relevanten Aussage zwischen Ziel, vorhandenem Code und noch offener Umsetzung unterscheiden.
- Frühere Sessions sind ausdrücklich wichtige Quellen für Begründungen und Entscheidungen; Implementierungsbehauptungen mit Code und Tests abgleichen.
- Quellenstand und Branch/Commit der untersuchten Repositories erfassen; ein lokaler Worktree belegt keinen produktiven Rollout.
- Quellen-Einstieg: [Quellen für Auth-Lib, Policies und Abschluss](sources.md).
- Skills: immer `creating-presenterm-slides`; bei Begriffsklärungen `domain-modeling`, bei HITL-Entscheidungen `grilling`, bei DPL-Fakten `dpl-skill`, bei Recherche `research`.
- Arbeitsstil: KISS; eine Frage nach der anderen; korrektes Deutsch; kurze sichtbare Folien, ausführliche Erklärung im Vortrag.
- Sichtbare Folien sind grafisch und textarm; die frühere reine ASCII-Vorgabe wurde nach der Bildprobe geändert. Präsentation in Ghostty mit echten Bildern: Club-Beispiel als SVG-Illustrationen, vorab lokal nach PNG gerendert; technische Abläufe können als gerenderte Diagramme gestaltet werden. Die ausführliche Erklärung bleibt Sprechtext. Bestätigter Wortlaut im [Sprechtext zum Einstieg](assets/einstieg-sprechtext.md).
- Der grafische Stil der Club-Folien ist anhand der funktionierenden Ghostty-Ansicht bestätigt: dunkler Hintergrund, klare Karten, wenige Wörter und farbige Akzente. Start direkt in Ghostty mit `--image-protocol kitty-remote`.
- Lokaler Markdown-Tracker: einzelne Kind-Tickets unter `issues/`; `Blocked by` enthält lokale Ticketnummern, ein leeres Feld bedeutet keine Abhängigkeit.
- Claim: vor Arbeitsbeginn `Status: claimed` und `Assignee: Noah Ruben` setzen. Auflösung unter `## Answer`, anschließend `Status: resolved` und ein verlinkter Eintrag unten.
- Frontier: offene, nicht zugewiesene Tickets, deren Blocker alle `resolved` sind; Reihenfolge nach Dateinummer.
- Pro Folgesession höchstens ein HITL-Ticket auflösen; Recherche darf parallel erfolgen. Map-Änderungen vor dem Schreiben neu lesen.
- Recherche-Assets liegen hier unter `assets/`. Es ist kein Worktree-Ort für dieses Repository freigegeben; die entsprechende Arbeitsstil-Regel hat Vorrang vor automatischen Research-Worktrees. Keine Commits ohne Freigabe.
- Diese Map klärt die Route; die vollständige Präsentation wird anschließend in einem eigenen Talk-Verzeichnis ausgearbeitet.

## Decisions so far

- [Berechtigungsmodell: Begriffe, Rollen und Attribute belastbar erklären](issues/01-berechtigungsmodell.md): Rollen und Attribute führen zu Policy-Ergebnissen; Objektzugriff bleibt separat, Zieldefinition und eingebundener Katalogstand unterscheiden sich.
- [Auth-Lib aus Anwendungssicht: den Weg zur Autorisierungsentscheidung erklären](issues/02-auth-lib-nutzung.md): Policies entstehen beim Kontextaufbau als Authorities; Consumer-Prüfungen, Kontextklassifikation und Diagnose haben klar belegte Grenzen.
- [Abschluss als Beleg: Implementierung und Teststrategie nachvollziehen](issues/03-abschluss-implementierung-tests.md): Einwilligungsänderung verbindet Policy, Objektprüfung und Fachwirkung; vorhandene Kotlin-Tests belegen getrennte Verantwortungen und liefern IntelliJ-Kandidaten.
- [Vollständiger Katalog: jeden Rollen- und Attributeintrag für den Talk abgleichen](issues/07-vollstaendiger-katalog.md): Die Quellen ergeben 24 Rollennamen und 15 Attributeinträge einschließlich ausdrücklich markierter Definitionslücken und zurückgestellter Einträge.
- [Lernroute: beide Talk-Teile in 90 Minuten verbinden](issues/04-lernroute.md): Club-Einstieg als Kernbotschaft; 40 Minuten Modell, 20 Minuten IntelliJ, 20 Minuten Fragen und 10 Minuten Puffer.
- [Migrationsgrenzen: warum Permissions nicht immer 1:1 zu Policies werden](issues/08-migrationsgrenzen.md): Die alte Eventfeed-Client-Permission fehlt als DPL-Eingabe; die neue Dispatcher-Regel ändert den Berechtigtenkreis und ist kein gleichwertiger Ersatz.
- [IntelliJ-Rundgang: einen Abschluss-Pfad samt Tests auswählen](issues/05-intellij-rundgang.md): Einwilligung, QES-Erlaubnis und vierminütiger Eventfeed-Vergleich; ausgewählte Unit- und Integrationstests live aus IntelliJ, Testinfrastruktur im Hintergrund.
- [Presenterm-Probe: Erklärdichte und IDE-Übergang gemeinsam prüfen](issues/06-presenterm-probe.md): Sieben grafische Folien bestätigt; Bilder erklären konkrete Vergleiche statt bloßer Themen-Icons, ausführliche Erklärung bleibt mündlich.

## Not yet specified

Keine offenen Planungsfragen nach der gemeinsamen Freigabe der Probesequenz.

## Out of scope

- Änderungen an Auth-Lib, Policy Engine, zentralen Policies oder Abschluss-Code zur Vorbereitung des Talks.
- Fachliche oder architektonische Produktentscheidungen stellvertretend für die zuständigen Teams treffen.
- Vollständiges Ausarbeiten und Durchproben der Präsentation innerhalb dieser Planungs-Map.
- Umfassende Engine-Interna, Betriebs- und Deployment-Schulungen jenseits dessen, was zum Verständnis der Nutzung benötigt wird.
