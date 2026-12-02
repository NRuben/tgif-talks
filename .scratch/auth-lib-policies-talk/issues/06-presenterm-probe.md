# Presenterm-Probe: Erklärdichte und IDE-Übergang gemeinsam prüfen

Type: prototype
Label: wayfinder:prototype
Mode: HITL
Status: resolved
Assignee: Noah Ruben
Parent: [Auth-Lib und Policies: vom Berechtigungsmodell zum Abschluss](../map.md)
Blocked by: 04, 05

## Question

Welche terminaltaugliche Foliengestaltung und Erklärdichte trägt die abgestimmte Lernroute
und den Wechsel zum IntelliJ-Rundgang?

Mit `prototype` und `creating-presenterm-slides` eine kleine, wegwerfbare Probesequenz
von ursprünglich höchstens fünf, nach Rückmeldung ausdrücklich sieben Folien erstellen: eine Begriffsabgrenzung, ein belegter
Autorisierungsablauf und ein Übergang zum gewählten Abschluss-Beispiel.
Aktualisierte Vorgabe des Vortragenden nach der ersten Bildprobe: grafische,
textarme Folien in Ghostty statt ausschließlich ASCII-Schaubildern.
Der [bestätigte Sprechtext zum Einstieg](../assets/einstieg-sprechtext.md) wird mündlich erzählt;
die Probefolien machen Bändchen, Club-Regeln und den Übergang zu Rollen/Attributen visuell erfassbar.
Die Sequenz mit dem Vortragenden beurteilen, statt allein aus dem Quelltext auf gute
Lesbarkeit oder Verständlichkeit zu schließen.

Die Auflösung hält die akzeptierten Gestaltungsregeln, die Aufteilung zwischen sichtbaren
Folien und mündlicher Erklärung sowie die daraus folgende Ausarbeitungsvorgabe fest.
Die vollständige Präsentation liegt nach dem Ende der Planungs-Map.

## Prototype

Die wegwerfbare [Presenterm-Probe](../assets/presenterm-probe.md) enthält inzwischen sieben Folien:
Bändchen, Club-Regeln, gemeinsame Regeln für Assistenzen, Auth-Lib-Ablauf sowie drei
eigenständige Vergleiche zu Objektzugriff, QES-Erlaubnis und Eventfeed-Migration.
Sie prüft Bildsprache und Erklärdichte, nicht die vollständige Kapitelroute.
Die ausgelassenen Rollen-/Attribut- und DPL-Kapitel bleiben Bestandteil der vollständigen Präsentation.

Start direkt in Ghostty aus dem Repository-Root:

```sh
presenterm --image-protocol kitty-remote \
  .scratch/auth-lib-policies-talk/assets/presenterm-probe.md
```

Die fachlichen Präzisierungen und der Sprechtext stehen in unsichtbaren Speaker Notes.
Alle sieben Folien zeigen vorab gerenderte Illustrationen.
Der Vortragende hat den Stil anhand der Ghostty-Ansicht und anschließend die erweiterten
Vergleichsfolien bestätigt.

## Frühere Prüfung der ASCII-Variante

- Presenterm `0.16.1` ist verfügbar.
- Fünf Diagramme mit maximal 59 Zeichen Breite und 19 Zeilen Höhe; vier explizite Trenner zwischen fünf Folien, kein leerer Abschlussslide.
- Alle fünf Folien mit `presenterm --image-protocol ascii-blocks --validate-overflows` in einer PTY mit 100 Spalten und 32 Zeilen gerendert und bis zur Anzeige `5 / 5` navigiert.
- Keine Lade- oder Overflow-Fehler im Prüflauf; Exit 0.
- Speaker Notes mit YAML-Quoting sind nicht Teil der sichtbaren Diagramme.

Die technische Prüfung ersetzt keine gemeinsame Lesbarkeitsbewertung im Vortragsterminal.
Das Ticket bleibt bis zur Rückmeldung offen und geclaimt.

## Grafische Variante

Nach der Rückmeldung zur ASCII-Probe sind zunächst nur die ersten beiden Folien ersetzt.
Der Vortragende verwendet Ghostty und hat die Umstellung auf echte Illustrationen bestätigt.
Die Bildsprache zeigt eine Person mit farbigen Bändchen und drei Club-Türen beziehungsweise
einen Ausweis und zwei unterschiedliche Einlassregeln.
Die fachlichen Beispiele und der Sprechtext bleiben unverändert.

Bearbeitbare Quellen: [Permissions](../assets/graphics/permissions.svg)
und [Policies](../assets/graphics/policies.svg).
Die lokal gerenderten PNGs liegen daneben unter `graphics/export/` und werden von Presenterm eingebunden.
Keine Diagramm-Renderer oder Netzwerkzugriffe sind während der Präsentation erforderlich.

Erneutes Rendern der PNGs unter macOS, aus dem Repository-Root:

```sh
sips -s format png .scratch/auth-lib-policies-talk/assets/graphics/permissions.svg \
  --out .scratch/auth-lib-policies-talk/assets/graphics/export/permissions.png
sips -s format png .scratch/auth-lib-policies-talk/assets/graphics/policies.svg \
  --out .scratch/auth-lib-policies-talk/assets/graphics/export/policies.png
```

Die Illustration selbst wurde als PNG auf vollständigen Bildinhalt geprüft.
Eine Bestätigung des neuen Stils im tatsächlichen Ghostty-Fenster steht noch aus.

### Prüfung der grafischen Variante

- Beide SVG-Dateien als XML geprüft und mit `sips` nach PNG gerendert; jeweils 1600 × 860 Pixel ohne Beschnitt.
- Beide PNGs visuell geprüft; Einlassentscheidungen stimmen mit dem Sprechtext überein.
- Zwei eingebundene Bilder, drei vorläufige ASCII-Skizzen und insgesamt fünf Folien geprüft.
- PNG-Einbindung und Navigation bis `5 / 5` mit Presenterm `0.16.1` in PTY 100 × 32 ohne Lade-/Overflow-Fehler geprüft; Exit 0. Für diesen technischen Lauf wurde der Blockgrafik-Fallback verwendet.
- Native Grafikausgabe in einer tatsächlichen Ghostty-Sitzung nicht automatisiert bestätigt; ein separater PTY-Versuch mit `kitty-remote` wurde ohne Prüfergebnis beendet.
- Anschließend bestätigt der Vortragende die funktionierende Bildanzeige nach dem Start direkt in Ghostty mit `--image-protocol kitty-remote`. Die zuvor sichtbare Protokollausgabe ist damit für diesen Startweg nicht mehr vorhanden; ihre genaue Ursache im vorherigen Terminalweg wurde nicht abschließend nachgewiesen.

Die funktionierende Anzeige bestätigt noch nicht die gestalterische Abnahme.
Der Vortragende hat anschließend den neuen Stil anhand eines Screenshots ausdrücklich bestätigt.
Daraufhin wurden auch gemeinsame Regeln, Auth-Lib-Ablauf und IntelliJ-Übergang grafisch umgesetzt.
Die SVG-Quellen liegen unter `assets/graphics/`, die PNGs unter `assets/graphics/export/`.
Die Freigabe des Stils ist damit erfolgt; eine Rückmeldung zu den drei neuen Darstellungen bleibt offen.

Auch die vollständig grafische Probe ist technisch geprüft: fünf gültige SVGs,
fünf PNGs mit jeweils 1600 × 860 Pixeln, keine ASCII-Codeblöcke mehr.
Alle fünf Bildfolien wurden in einer PTY mit 100 × 32 Zeichen und Blockgrafik-Fallback
bis `5 / 5` ohne Lade-/Overflow-Fehler geladen; Exit 0.
Die drei ergänzten PNGs wurden außerdem als vollständige Bilder visuell geprüft.

## Überarbeitung der Abschlussfolie nach Rückmeldung

Die erste grafische Abschlussfolie wurde als zu textlastig und inhaltlich vermischt verworfen.
Der Vortragende hat die Reduktion auf drei gleichwertige, bildhafte Fälle bestätigt
und zusätzlich verlangt, IntelliJ-Verweise aus dem Bild zu entfernen.

- Geschütztes Dokument mit Stift: **Einwilligung ändern**.
- Ausweis mit Qualifikationsnachweis: **QES-Erlaubnis prüfen**.
- Alte und neue Zugangstür mit unterschiedlichem Ergebnis: **Migration ist nicht 1:1**.

Prüfungsformel, HTTP-Codes, Testdetails, Verarbeitungspfeile und IDE-Beschriftung sind entfernt.
Auch die sichtbare Folienüberschrift lautet nun **Abschluss: Drei konkrete Fälle**.
Der IDE-Wechsel wird mündlich angekündigt.
Die Alt-/Neu-Illustration steht für den belegten Fall eines anderen Service Accounts mit
alter Permission, nicht für eine pauschale Einschränkung aller Berechtigungen bei der Migration.

Die überarbeitete SVG-/PNG-Grafik wurde erneut gerendert und visuell geprüft.
SVG-XML, PNG-Größe und die Entfernung der nicht gewünschten Beschriftungen sind geprüft.
Die gemeinsame Abnahme der abschließenden Probe bleibt offen.

## Drei erklärende Vergleiche statt einer Themenübersicht

Auch die vereinfachte Dreierübersicht wurde als zu einfach verworfen:
Die Symbole benannten die Themen, erklärten aber ihre Unterschiede nicht.
Der Vortragende hat ausdrücklich bestätigt, die Übersicht durch drei eigenständige
Vergleichsfolien zu ersetzen und die Probe dafür auf sieben Folien zu erweitern.

- **Objektzugriff:** Beide Anmeldungen besitzen die Tätigen-Policy, aber nur eine passt zur Zuordnung desselben Abschlusses. Im Beispiel bleiben andere fachliche Voraussetzungen konstant.
- **QES:** Gleiche VB-Rolle ohne beziehungsweise mit `qes`; zusätzliche Policy und Schulungsflag unterscheiden sich, Aufrufen/Tätigen bleiben gleich.
- **Migration:** Dispatcher ohne alte Client-Permission gewinnt Zugriff; anderer Service Account mit alter Permission verliert ihn. Neue und alte Entscheidungsregel werden ausdrücklich gegenübergestellt.

Die Bilder zeigen Voraussetzungen, Prüfstellen beziehungsweise Regeln und Ergebnisse,
nicht nur dekorative Symbole.
Keine IntelliJ-, Testablauf- oder HTTP-Beschriftung wurde wieder in die Bilder aufgenommen.
Der IDE-Wechsel bleibt mündlich; die drei Fälle sind kein gemeinsamer Verarbeitungsprozess.
Die SVG-/PNG-Dateien heißen `einwilligung`, `qes` und `migration` unter den bisherigen Grafikpfaden.
Der bisherige Übersichtsentwurf `intellij.svg` ist damit überholt und wird nicht mehr eingebunden.

Technisch geprüft: sieben gültige Bildpfade mit PNGs von jeweils 1600 × 860 Pixeln,
sechs Folientrenner und Navigation bis `7 / 7` mit Presenterm in PTY 100 × 32 ohne
Lade-/Overflow-Fehler, Exit 0.
Dieser Prüflauf verwendete den Blockgrafik-Fallback; die drei neuen Bilder wurden
zusätzlich als PNGs visuell auf vollständige Darstellung geprüft.
Die neuen Vergleichsfolien sind mit „ja passt“ durch den Vortragenden freigegeben.

## Answer

Die [siebenfolige Presenterm-Probe](../assets/presenterm-probe.md) wurde gemeinsam
überarbeitet und durch den Vortragenden bestätigt.
Sie beantwortet die Frage nach Bildsprache, Erklärdichte und der Überleitung zur Anwendung.

### Verbindliche Gestaltungsregeln

- Grafische, textarme Folien statt ASCII-Codeblöcken: dunkler Hintergrund, klare Karten, große lesbare Beschriftungen und gezielte Farbakzente.
- Bilder müssen einen Zusammenhang erklären, nicht nur Themen mit dekorativen Icons benennen. Voraussetzungen, Regeln beziehungsweise Prüfstellen und Ergebnisse sichtbar machen.
- Gegenbeispiele jeweils gegenüberstellen: gleicher Policy-Check mit anderem Objektzugriff; gleiche VB-Rolle ohne/mit QES-Erlaubnis; Zugriff vor/nach der Eventfeed-Migration in beiden Änderungsrichtungen.
- Inhaltlich unterschiedliche Fälle auf eigene Folien verteilen. Keine Pfeile zwischen unabhängigen Beispielen, die einen gemeinsamen Verarbeitungsprozess suggerieren.
- Keine IDE-Beschriftung, Navigationsanweisung oder Testablauf-Metadaten im Bild. Den Wechsel nach IntelliJ mündlich ankündigen; Code, Testeingaben und Assertions dort zeigen.
- Ausführliche Erklärung und fachliche Einschränkungen bleiben Sprechtext beziehungsweise unsichtbare Speaker Notes. Das Bild darf durch die Kürzung keine falsche Pauschalaussage erzeugen.

### Akzeptierte Probesequenz

1. Bändchen als direkt zugewiesene Permissions.
2. Derselbe Ausweis mit unterschiedlichen Club-Regeln.
3. Individuelle Sondervergabe gegenüber gemeinsamen fachlichen Regeln.
4. Auth-Lib: Tokenprüfung, Rollen-/Attributaufbereitung, Katalog/DPL, Engine und Policy-Ergebnis.
5. Tätigen-Policy ist vorhanden, aber der konkrete Objektzugriff unterscheidet sich.
6. Gleiche VB-Rolle ohne/mit `qes`: zusätzliche Policy und Schulungsflag unterscheiden sich.
7. Eventfeed: Die neue Regel lässt den Dispatcher ohne alte Permission zu und weist einen anderen Service Account trotz alter Permission ab.

Die Erweiterung von fünf auf sieben Folien ist ausdrücklich bestätigt.
Die Probe bleibt ein Gestaltungsbeleg, keine vollständige Kurzfassung des Talks;
Rollen-/Attributkatalog und DPL-Kapitel müssen gemäß der beschlossenen Lernroute ergänzt werden.

### Technik und Übergabe

Bearbeitbare Quellen liegen unter `assets/graphics/`, vorab gerenderte PNGs unter
`assets/graphics/export/` relativ zur Map.
Presenterm bindet die lokalen PNGs ein; während des Vortrags ist kein Renderingdienst erforderlich.
Der bestätigte Startweg ist direkt in Ghostty mit `--image-protocol kitty-remote`.

Alle sieben Bildfolien sind auf gültige SVGs/PNGs, Pfade, Folienzahl und auf Lade-/Overflow-Fehler
in einer PTY mit 100 × 32 Zeichen geprüft; die menschliche Ghostty-Rückmeldung ergänzt
diesen technischen Prüflauf.
Die fachlichen Aussagen und Quellenstände bleiben über die Recherche-Assets nachvollziehbar.

Es ist keine weitere Gestaltungsentscheidung für die Ausarbeitung offen.
Die vollständige Präsentation in einem eigenen Talk-Verzeichnis und die Laufprobe der
ausgewählten Unit-/Integrationstests sind die anschließende Ausführung, nicht Teil dieser Planungs-Map.
