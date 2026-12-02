# Auth-Lib und Policies

Ausführlicher TGIF-Talk: vom Berechtigungsmodell zur Implementierung und zu Tests im Abschluss.
Agenda, Definitionen, Rollen-/Attributlisten, DPL-Ausschnitte, Zusammenfassungen und
Reservefolien verwenden natives Presenterm-Markdown.
Nur zehn erklärende Illustrationen und Ablauf-/Vergleichsschaubilder bleiben als Bilder eingebunden.
Die Agenda enthält keine sichtbaren Zeitangaben.
Die ausführliche Erklärung und die Code-Einstiegspunkte stehen in den Speaker Notes
von [`slides.md`](slides.md).
Die Präsentation enthält 38 Folien einschließlich Titel und drei Reservefolien.

## Start

Direkt in Ghostty, aus dem Repository-Root:

```sh
presenterm --image-protocol kitty-remote auth-lib-policies/slides.md
```

Die PNGs sind vorab gerendert und lokal eingebunden.
Während des Talks sind weder ein Diagramm-Renderer noch Netzwerkzugriffe für die Folien nötig.
Für den IDE-Teil wird unabhängig davon das vorbereitete Abschluss-Projekt verwendet.

## Ablauf

| Teil | Zeit | Schwerpunkt |
| --- | ---: | --- |
| Einstieg | 10 Min. | Club-Beispiel, Permissions vs. Policies, gemeinsame Regeln |
| Rollen und Attribute | 20 Min. | Jeder aktuelle Eintrag; historische und zurückgestellte Begriffe gekennzeichnet |
| DPL | 5 Min. | Regeln lesen, Qualifikationen und Sperrpolicies |
| Auth-Lib | 5 Min. | Consumer-Ablauf, Verantwortungen und geladene Ressourcen |
| Abschluss | 20 Min. | Einwilligung, QES und Eventfeed; ausgewählte Tests live aus der IDE |
| Fragen | 20 Min. | Drei Reservefolien für passende Vertiefungen |
| Puffer | 10 Min. | Übergänge, Technik und Überziehungen |

Einwilligung und QES teilen sich die ersten 16 Minuten des Anwendungsteils;
der Eventfeed-Vergleich bekommt die letzten vier Minuten.
Die drei Reservefolien nach „Fragen“ sind kein zusätzliches Pflichtkapitel.

## Grafiken bearbeiten

Die sieben freigegebenen Illustrationen liegen als bearbeitbare SVGs unter `graphics/`.
Die drei ergänzten Ablauf-/Vergleichsdiagramme werden aus den Daten in `render.py` erzeugt.
Die von Presenterm verwendeten PNGs liegen unter `export/graphics/`.

Unter macOS nach Grafikänderungen neu rendern:

```sh
python3 auth-lib-policies/render.py
```

Das Skript verwendet Python-Standardbibliothek und `sips`, keine zusätzlich zu installierenden Pakete.
Es überschreibt die von ihm erzeugten SVGs und rendert sämtliche SVGs dieses Talk-Verzeichnisses neu.
Die sieben übernommenen Illustrationen werden dabei nicht aus der Probe zurückkopiert.

## Quellen und Vorbereitung

Fachliche Quellen, Sessions und Versionsgrenzen: [`quellen.md`](quellen.md).
Planungsentscheidungen und die ursprüngliche Probe bleiben unter
[`../.scratch/auth-lib-policies-talk/`](../.scratch/auth-lib-policies-talk/) erhalten.
Die vollständige Präsentation ist davon zur Laufzeit unabhängig.

Die Quellenprüfung hat keine aktuellen erfolgreichen Anwendungstestläufe oder produktiven
Rollouts nachgewiesen.
Vor dem Vortrag die in den Speaker Notes ausgewählten Unit- und Integrationstests einmal
am gezeigten Codestand ausführen und deren Laufzeit prüfen.
Integrationstests starten MSSQL über Testcontainers; kein separater Docker-Anwendungsstack
gehört zur Präsentation.
Falls ein Live-Lauf ausbleibt, mit denselben Eingaben und Assertions weiter erklären;
nur tatsächlich vorab verifizierte Ergebnisse als Laufnachweis zeigen.

## Prüfung dieser Fassung

- Alle 38 Folien mit Presenterm 0.16.1 bei 100 × 32 Zeichen bis zum Ende geladen, ohne Lade- oder Overflow-Fehler.
- Der automatisierte Terminal-Prüflauf verwendet den Blockgrafik-Fallback; die native Bildanzeige in Ghostty wurde zuvor an der freigegebenen Probe bestätigt.
- SVG-/PNG-Dateien, Bildpfade, Eintragsabdeckung und lokale Quellenverweise geprüft; Rollen und Attribute bleiben nach der Umstellung vollständig in den sichtbaren Folien enthalten.
- Sieben freigegebene Illustrationen und drei zusätzliche Ablaufdiagramme bleiben erhalten; reine Textgrafiken und deren Generatorabschnitte wurden entfernt.
- Keine Anwendungstests, Builds oder produktiven Autorisierungsprüfungen für diese Ausarbeitung ausgeführt.
