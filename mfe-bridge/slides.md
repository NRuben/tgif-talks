---
title: "MFE Bridge"
sub_title: "Ein Microfrontend anbinden und den Nachrichtenfluss verstehen"
author: Noah Ruben
options:
  implicit_slide_ends: false
theme:
  name: dark
  override:
    default:
      margin:
        percent: 0
    code:
      alignment: left
      margin:
        fixed: 0
---

<!-- jump_to_middle -->
<!-- column_layout: [1, 4, 1] -->
<!-- column: 1 -->

## Was wir heute machen

<!-- list_item_newlines: 1 -->

1. **Überblick:** Was tun Shell und MFE?
2. **Referenzprodukt-Demo:** Wie fordert ein Tarifrechner die Rücknavigation an?
3. **Deep Dive:** Wie baut die Bridge die Verbindung auf und wie fließen Events?

<!--
speaker_note: |
  Rund 30 Minuten Inhalt: 2 Min. Überblick, 8 Min. Referenzprodukt-Demo,
  20 Min. Deep Dive (5 Min. Folien, 15 Min. Browser-Demos). Insgesamt 7 Min. Folien.
  Bis zu 15 Minuten für Fragen und optional Salesforce. Die technische Doku ist die Nachlese.
-->

<!-- end_slide -->

<!-- new_lines: 6 -->
<!-- column_layout: [1, 4, 1] -->
<!-- column: 1 -->

## Eine Shell bettet ein MFE ein

![Startkontext und Navigationsanfrage image:width:80%](graphics/diagramme-1.png)

- **Shell:** bettet das MFE ein (`Host` in der Bridge-API).
- **MFE:** etwa ein Tarifrechner im iFrame.
- Die Rollen gelten **pro Einbettung**.

<!-- end_slide -->

<!-- jump_to_middle -->
<!-- column_layout: [1, 4, 1] -->
<!-- column: 1 -->

## Referenzprodukt-Demo: Die lokale MFE-Test-Shell

Die Test-Shell verwendet die **Tarifrechner-ID (TRID)** als Bridge-ID.

![Test-Shell übergibt die TRID an den Tarifrechner image:width:100%](graphics/diagramme-5.png)

Im Ergebnis auf **Weiter zur Vermögensplanung** klicken.

<!--
speaker_note: |
  Lokaler Tilt-Stack aus einem Checkout mit der gemergten Test-Shell aus PR #5486.
  URL: http://localhost:36200/mfe-test/editieren/<trid>
  Eine TRID mit fertig tarifiertem Vorgang bereitlegen.
  Vor dem Klick sagen: Im Shell-Log sehen wir gleich die Anfrage zur Rücknavigation.
  Danach im Shell-Log zeigen:
  portalNavigationAngefordert.v4 mit ziel: 'zurueck-navigieren', art: 'vorherige-anwendung'.
  Der Adapter fordert ohne Kundennummern die Rücknavigation zur vorherigen Anwendung an.
  Einstiegspunkte zum Nachschlagen: frontend/mfe-test/shell.js, provide-portal-integration.ts,
  mfe-bridge.adapter.ts. Bei Bedarf im Frontend-README unter Lokale MFE-Test-Shell nachsehen.
  Falls der Stack nicht bereit ist: zeigen, wie die Shell die ID setzt und das Event protokolliert,
  und wo der Adapter im MFE sendet.
-->

<!-- end_slide -->

<!-- jump_to_middle -->
<!-- column_layout: [1, 4, 1] -->
<!-- column: 1 -->

## Wer macht was bei einer Navigationsanfrage?

- **PIA v4** definiert Eventname und Payload.
- **MFE Bridge** transportiert Eventname und Payload.
- **Shell** empfängt die Anfrage und entscheidet, wohin.

Die lokale Test-Shell zeigt die Anfrage im Log an.

<!--
speaker_note: |
  Überleitung: Wie kommt ein solches Event vom iFrame bei genau der Shell an, die ihn eingebettet hat?
  Falls Zeit bleibt und ein Salesforce-Beispiel bereitsteht: dieselbe Rollenverteilung dort zeigen.
  Zweites lokales Beispiel bei Fragen: /mfe-test/vorlagen. Die Vorlagen-Webkomponente verwendet
  die weitergereichte ID und meldet sich direkt bei der Test-Shell an. Das ist eine Bridge.
-->

<!-- end_slide -->

<!-- jump_to_middle -->
<!-- column_layout: [1, 4, 1] -->
<!-- column: 1 -->

## Deep Dive: Eine Nachricht verfolgen

**Select product** in A → Event im Log der Shell → Antwort im Log von A.

Welche Verbindung nutzt A? Über welches Handle antwortet die Shell?

<!--
speaker_note: |
  Vor dem Talk gemäß demo/README.md in mfe-bridge/demo mit bun run start starten.
  Öffnen: http://127.0.0.1:4747/shell-siblings.html
  Auf Connected warten. Den Rückweg mit demo.receipt zeigen. B ist hier ein zweites, unabhängiges Kind.
  Fallback: im Code A und die Empfangsfunktion der Shell nebeneinander zeigen.
-->

<!-- end_slide -->

<!-- new_lines: 3 -->
<!-- column_layout: [1, 4, 1] -->
<!-- column: 1 -->

## Shell: Kind registrieren und einbetten

```ts
import { createBridgeContext } from '@dvag/mfe-bridge';

const shell = createBridgeContext();
const id = 'A';
const child = shell.registerChildMFE(id);

child.onEventFromMFE((name, data) => console.log(name, data));

const frame = document.querySelector('iframe')!;
frame.src = `/a.html?mfe-bridge-identifier=${id}`;
```

Die Shell gibt die **Bridge-ID** in der iFrame-URL mit.

<!--
speaker_note: |
  Das Bridge-Handle child gehört genau zu diesem Kind. In der Demo antwortet die Shell darüber
  mit child.sendToMFE('demo.receipt', receipt). Der iFrame hat im Beispiel noch kein src.
  Beim Registrieren gibt es noch keinen Port. Pro Kind-Instanz eine eindeutige ID verwenden.
  mfe-bridge-identifier ist die Konvention der lokalen Test-Shell, kein Pflichtparameter der Bridge.
-->

<!-- end_slide -->

<!-- new_lines: 3 -->
<!-- column_layout: [1, 4, 1] -->
<!-- column: 1 -->

## MFE: ID lesen, anmelden und senden

```ts
import { createBridgeContext } from '@dvag/mfe-bridge';

const mfe = createBridgeContext();
const params = new URLSearchParams(location.search);
const id = params.get('mfe-bridge-identifier');
if (!id) throw new Error('Bridge-ID fehlt');

mfe.announceToHost(id);

document.querySelector('button')!.onclick = () => {
  void mfe.sendEventToHost('product.selected', {
    source: id, sequence: 1, sku: 'NOTEBOOK',
  });
};
```

Nach oben sendet das MFE direkt über seinen **Bridge-Kontext**.

<!--
speaker_note: |
  Im Browser hat die Shell mit demo.receipt geantwortet.
  Die Demo nutzt feste IDs und zählt die Sequenznummer bei jedem Klick hoch.
  Die Referenzprodukt-Demo hat die TRID per URL übergeben, genauso wie hier die Bridge-ID A.
  Ein Bridge-Kontext hat höchstens eine Bridge nach oben. Beim Senden braucht das MFE daher weder
  die ID noch ein separates Handle. Der Versand bestätigt keine fachliche Verarbeitung durch die Shell.
-->

<!-- end_slide -->

<!-- new_lines: 6 -->
<!-- column_layout: [1, 4, 1] -->
<!-- column: 1 -->

## Announce: Das MFE übergibt einen Port

![Übergabe von port2 mit dem Announce image:width:100%](graphics/diagramme-2.png)

Die Shell ordnet `port2` anhand der Bridge-ID dem registrierten Kind zu.

<!--
speaker_note: |
  Die Grafik zeigt den erfolgreichen iFrame-Pfad. Ein MessagePort ist ein Browserobjekt, kein Netzwerkport.
  Die Vertiefungsfolie danach zeigt beide Anmeldepfade und die Portwahl.
-->

<!-- end_slide -->

<!-- new_lines: 6 -->
<!-- column_layout: [1, 4, 1] -->
<!-- column: 1 -->

## ACK: Die Shell antwortet über den Channel

![ACK und Events über den MessageChannel image:width:80%](graphics/diagramme-3.png)

Das **ACK** bestätigt die Anmeldung. Über denselben Channel laufen die späteren Events.

<!--
speaker_note: |
  Wechsel zur manuellen Demo: http://127.0.0.1:4747/manual-siblings.html
  Für A: Register A, Announce … to host, Send ack to A. Nach jedem Schritt das Log erklären.
  Die Demo hält das sonst automatische ACK zurück, damit man Übergabe und Bestätigung getrennt sieht.
  Connected kann schon beim Empfang des Ports erscheinen. Nach Send ack im MFE-Log ack-received zeigen.
  Fallback: am Diagramm zeigen, wo Announce und ACK jeweils ankommen.
-->

<!-- end_slide -->

<!-- column_layout: [1, 8, 1] -->
<!-- column: 1 -->

## Vertiefung: Der vollständige Handshake bis zum ACK

![Beide Announce-Pfade, PortBuffer und ACK image:width:100%](graphics/handshake-detail.png)

<!--
speaker_note: |
  Erst links beide Announce-Pfade verfolgen: eigenes Fenster und, im iFrame, das Parent-Fenster.
  Dann rechts Registrierung, Zuordnung über die Bridge-ID und Übernahme des übertragenen port2 zeigen.
  Links wählt der PortBuffer den Channel mit der ersten Nachricht; das können schon Attribute sein.
  Erst das ACK setzt announcedToHost auf 2. Ohne ACK folgt ein weiterer Anmeldeversuch.
  Zum Zoomen das SVG vorab öffnen: open graphics/handshake-detail.svg
-->

<!-- end_slide -->

<!-- jump_to_middle -->
<!-- column_layout: [1, 4, 1] -->
<!-- column: 1 -->

## Startattribute: Kontext von der Shell

- **Shell:** `child.sendAttributes(...)`
- **MFE:** `onEventFromHost(...)` empfängt `mfe-bridge:attributes`.
- Empfänger **vor dem Announce** registrieren.

Attribute können vor dem ACK eintreffen. Das MFE hält die Werte bei Bedarf selbst.

<!--
speaker_note: |
  Die Bridge merkt sich auf der Shell-Seite die letzten Werte pro Attribut und sendet sie bei einer
  neuen Port-Zuordnung erneut. Bereits übertragene normale Events werden dabei nicht erneut gesendet.
  Die lokale Test-Shell in der Referenzimplementierung demonstriert Navigation und sendet keine Startattribute.
-->

<!-- end_slide -->

<!-- jump_to_middle -->
<!-- column_layout: [1, 4, 1] -->
<!-- column: 1 -->

## Browser-Demo: Eine Shell in der Shell

![Zwei Channels mit A als MFE und Shell image:width:100%](graphics/diagramme-4.png)

A ist **MFE** für die äußere Shell und **Shell** für B.

Ein Event aus B erreicht zuerst A. A entscheidet, ob es das Event weitersendet.

<!--
speaker_note: |
  Öffnen: http://127.0.0.1:4747/shell-nested.html
  In B auf Add item klicken. Erst das Log von A zeigen, dann das Log der äußeren Shell (B via A).
  Fallback: im Code von A die Empfangsfunktion für B und den Sendeaufruf nach oben nebeneinander zeigen.
-->

<!-- end_slide -->

<!-- jump_to_middle -->
<!-- column_layout: [1, 4, 1] -->
<!-- column: 1 -->

## Für die nächste Integration

<!-- list_item_newlines: 1 -->

1. **Bridge-ID absprechen:** Wie bekommt das MFE die ID?
2. **Empfang festlegen:** Welche Attribute und Events?
3. **Im Browser prüfen:** Stimmt der Inhalt der Nachricht?

Fragen?
