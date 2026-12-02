# Lernroute: beide Talk-Teile in 90 Minuten verbinden

Type: grilling
Label: wayfinder:grilling
Mode: HITL
Status: resolved
Assignee: Noah Ruben
Parent: [Auth-Lib und Policies: vom Berechtigungsmodell zum Abschluss](../map.md)
Blocked by: 01, 02, 03, 07

## Question

Welcher rote Faden führt Entwickler:innen ohne Auth-Lib-/DPL-Vorwissen in insgesamt
90 Minuten vom Berechtigungsmodell zur Implementierung und Testbarkeit im Abschluss?

Mit dem Vortragenden anhand der Recherche klären: Reihenfolge der Begriffe,
Verbindung der zwei Teile durch reale Beispiele, Tiefe des Zielbilds, Kennzeichnung
des Umsetzungsstands sowie Zeitbudget für Erklärungen, IntelliJ und Fragen.
Festlegen, was das Publikum anschließend selbst tun können soll und welche Details
für dieses Lernziel entfallen oder nur auf Nachfrage behandelt werden.

Die Auflösung hält eine abgestimmte Kapitelroute und Zeitbudgets fest und benennt
offene inhaltliche Konflikte, die eigene Tickets benötigen.
Keine vollständigen Folien in diesem Ticket ausarbeiten.

### Konkretisierte Grundlage aus der Modellrecherche

Die Antwort in [Berechtigungsmodell: Begriffe, Rollen und Attribute belastbar erklären](01-berechtigungsmodell.md)
macht den bisher unbestimmten Erklärbedarf zu Quellenkonflikten konkret.
Bei der Lernroute entscheiden, wie Katalog-/Integrationsstand, `qes` gegenüber `vb-qes`,
quellunabhängige Sperren und noch offene fachliche Ausnahmen dargestellt werden.
Dabei die im Recherche-Asset belegten Lücken kennzeichnen, statt sie für den Vortrag
durch eigene Produktentscheidungen zu schließen.

Die Antwort in [Auth-Lib aus Anwendungssicht: den Weg zur Autorisierungsentscheidung erklären](02-auth-lib-nutzung.md)
liefert zusätzlich Ablauf, API-Abgrenzungen, VB-Kontexterkennung und Policy-Diagnose.
Mit dem Vortragenden entscheiden, welche dieser Vertiefungen den Kernpfad tragen
und welche erst im Anschluss an das Beispiel „Policy plus Objektzugriff“ behandelt werden.

## Comments

- Im Gespräch bestätigt: „Modell → Praxis“. Teil 1 erklärt das Modell eigenständig und systematisch; Teil 2 wendet es im Abschluss an. Die Leitfrage „Darf diese Person diesen Abschluss ändern?“ verbindet beide Teile.
- Zeitvorgabe des Vortragenden: 40 Minuten Teil 1, 20 Minuten Teil 2, 20 Minuten Fragen. Mit Bestätigung der gesamten Lernroute sind zusätzlich 10 Minuten flexibler Puffer innerhalb des 90-Minuten-Rahmens angenommen.
- Vertiefung ausdrücklich gewählt: jede Rolle und jedes Attribut einzeln erklären, nicht auf repräsentative Fälle oder Abschluss-relevante Einträge beschränken. Die vollständige Stoffmenge wird anhand der Primärquellen ergänzt.
- DPL-Lernziel bestätigt: Regeln lesen und erklären; Rollen und Attributbedingungen zuordnen und Erlaubnis/Ablehnung an realen Qualifikations- und Sperrbeispielen nachvollziehen.
- Priorisierung am 13.10.2026: Die Abgrenzung zu Permissions ist der Einstieg und die wichtigste Aussage des Talks. Dafür dient das Club-Beispiel des Vortragenden. Die Kapitelgewichtung muss diese Priorität berücksichtigen; der vollständige Katalog ist ihr nachgeordnet.
- Einstieg vom Vortragenden geliefert: Club-Zugang. Rotes, grünes und blaues Bändchen stehen für bereits zugewiesene Permissions zu Club A, B und C; mehrere Bändchen erlauben mehrere Clubs. Im Policy-Bild erhält jeder Türsteher dieselben Angaben aus dem Ausweis, wendet aber die Regel seines Clubs an: A mit Altersgrenze, B mit höherer Altersgrenze und Staatsangehörigkeit. Die Regeln unterscheiden sich, die vorgelegten Angaben bleiben gleich.
- Im zusammenhängenden Sprechtext bestätigt: Altersgrenzen „ab 18“ und „ab 21“; der Türsteher wendet eine festgelegte Policy an. Die Metapher beschreibt zugewiesene Berechtigungen gegenüber deren regelbasierter Herleitung, nicht pauschal jede historische `Permission`-Implementierung. Beim anschließenden Auth-Lib-Bezug erklären, dass auch Policy-Auswertung ein prüfbares Berechtigungsergebnis liefert.
- Gewünschter Nutzen laut Vortragendem: Individuelle Berechtigungs-„Schneeflocken“ vermeiden. Beispiel ist eine Assistenz, die als Neffe des VBs beliebige zusätzliche Permissions erhält und dadurch mehr darf als vergleichbare Assistenzen. Das Zielbild sind gemeinsame, nachvollziehbare Regeln statt personenbezogener Sondervergabe.
- Fachliche Präzisierung mit dem Sprechtext bestätigt: Gleichbehandlung bezieht sich auf dieselben relevanten Rollen und Attribute im jeweiligen Kontext. Dieselbe Assistenzrolle allein garantiert keine identischen Policy-Ergebnisse. Policies können weiterhin ausdrückliche Ausnahmen modellieren; „Schneeflocken technisch unmöglich“ wäre daher zu absolut.
- Der Vortragende hat den [vollständigen Sprechtext zum Einstieg](../assets/einstieg-sprechtext.md) bestätigt. Sichtbare Folien sollen ausschließlich ASCII-Schaubilder mit knappen Beschriftungen zeigen; die ausführliche Erzählung bleibt mündlich. Diese Vorgabe gilt auch für die anschließende Presenterm-Probe.
- Zeitbudget für den Einstieg bestätigt: 10 der 40 Minuten von Teil 1 für das Club-Beispiel, Permissions/Policies und das Ziel gemeinsamer Regeln statt individueller Berechtigungs-Schneeflocken.

## Answer

Die vollständige Lernroute wurde am 13.10.2026 im Gespräch bestätigt.
Der Aufbau lautet **Modell → Praxis**; die wichtigste Botschaft ist die Abgrenzung
direkt zugewiesener Permissions von regelbasiert hergeleiteten Berechtigungen.

### Beschlossene Kapitelroute und Zeitbudgets

| Block | Minuten | Inhalt und Aussage |
| --- | ---: | --- |
| Teil 1: Einstieg | 10 | Club-Beispiel, Permissions vs. Policies und gemeinsame fachliche Regeln statt individueller Berechtigungs-Schneeflocken. |
| Teil 1: Rollen und Attribute | 20 | Jeden Eintrag erklären; Eigen-/Fremdkontext, Erlaubnisse, Qualifikationen, Sperrvermerke und Übernahme. |
| Teil 1: DPL verstehen | 5 | Reale Regeln zu Qualifikationen und Sperren lesen und ihre Ergebnisse nachvollziehen. |
| Teil 1: Auth-Lib verstehen | 5 | Token → Rollen/Attribute → Policy-Auswertung → Ergebnis für die Anwendung. |
| Teil 2: Abschluss in IntelliJ | 20 | Etwa 10 Minuten Implementierung und konkreter Objektzugriff, 10 Minuten zugehörige Tests. |
| Fragen und Vertiefung | 20 | Publikumsfragen; Policy-Diagnose und konkrete VB-Kontexterkennung als vorbereitete Vertiefungen. |
| Flexibler Puffer | 10 | Übergänge, Technik und Überziehungen. |

Damit sind 40 Minuten Grundlagen, 20 Minuten Anwendung und Tests sowie 20 Minuten Fragen
innerhalb eines 90-Minuten-Rahmens vorgesehen.
Der Puffer wird nach Bedarf verwendet, nicht als zusätzliches Inhaltskapitel.

### Einstieg und Verbindung der Teile

Der [bestätigte Sprechtext](../assets/einstieg-sprechtext.md) ist die verbindliche Grundlage
des Einstiegs: Bändchen für bereits erteilte Berechtigungen, derselbe Ausweis mit
unterschiedlichen Regeln je Club, anschließend das Beispiel einer individuell bevorzugten Assistenz.
Die Überleitung lautet sinngemäß: Was steht bei uns auf diesem Ausweis?
Darauf folgen Berechtigungsrollen, Kontext und Attribute.

Die Leitfrage **„Darf diese Person diesen Abschluss ändern?“** verbindet das Modell
mit seiner Anwendung in Teil 2.
Gemeinsame Regeln liefern bei gleichen relevanten Voraussetzungen dieselben Grundberechtigungen;
der Zugriff auf einen konkreten Abschluss und weitere Fachregeln bleiben zusätzliche Prüfungen.
Die Metapher verspricht weder identische Rechte allein aufgrund derselben Rolle noch
die technische Unmöglichkeit von Ausnahmen.

### Umfang und Erklärungstiefe

- Alle Rollen- und Attributeinträge aus dem [vollständigen Inventar](../assets/vollstaendiger-katalog.md) einzeln behandeln; nicht auf repräsentative Rollen oder Abschluss-relevante Attribute reduzieren.
- Fachdefinition, Katalog und Implementierung direkt an den Beispielen unterscheiden. Zurückgestellte und ungeklärte Einträge entsprechend benennen.
- DPL-Lernziel ist Lesen und Erklären: relevante Rolle und Attributbedingungen erkennen und positive beziehungsweise negative Ergebnisse nachvollziehen.
- Den normalen Auth-Lib-Consumer-Ablauf im Hauptteil vermitteln. Diagnose und die konkrete VB-Kontexterkennung gehören zur vorbereiteten Vertiefung im Fragenblock.
- Im IntelliJ-Teil Implementierung und Tests zusammenhängend zeigen. Die konkrete Operation, Dateien, Testfälle und Live-Ausführung wählt das nachfolgende Ticket.

### Darstellungsform

Sichtbare Folien verwenden ausschließlich ASCII-Schaubilder mit knappen Beschriftungen.
Die ausführliche Erklärung erfolgt mündlich; der bestätigte Fließtext ist Sprechtext.
Die Darstellung und Lesbarkeit konkreter Diagramme wird in der Presenterm-Probe gemeinsam geprüft.

### Lernziel und Anschluss

Nach dem Talk soll das Publikum zugewiesene Berechtigungen und Policy-Regeln unterscheiden,
Rollen und Attribute einordnen, eine DPL-Regel erklären sowie im Abschluss die getrennten
Policy-, Objekt- und Fachprüfungen und deren Testverantwortungen nachvollziehen können.
Das unterstützt das übergeordnete Ziel, eine policy-geschützte Abschluss-Funktion
selbst implementieren und testen zu können.

Die Route ist geklärt; die konkret gewählten Code- und Teststationen werden in
[IntelliJ-Rundgang: einen Abschluss-Pfad samt Tests auswählen](05-intellij-rundgang.md) festgelegt.
Die anschließende [Presenterm-Probe: Erklärdichte und IDE-Übergang gemeinsam prüfen](06-presenterm-probe.md)
prüft die visuelle Umsetzung dieser Route.
