# MFE-Bridge: [Shell][g-shell], [MFE][g-mfe] und Nachrichtenfluss

## Overview

[Zum Glossar](#glossar)

Die [Shell][g-shell] bettet das [MFE][g-mfe] ein.
Beide Seiten tauschen Nachrichten über denselben [Channel][g-channel] aus:
Die [Shell][g-shell] nutzt das [Bridge-Handle][g-bridge-handle] für das Kind;
das [MFE][g-mfe] sendet über seinen [Bridge-Kontext][g-bridge-kontext] zur [Shell][g-shell].

**Attribute und Events nutzen denselben Channel, verhalten sich aber unterschiedlich.**
Mit `sendAttributes(...)` übergibt die Shell Kontext an das Kind-MFE.
Die Bridge merkt sich die zuletzt gesendeten Werte pro Attribut und sendet sie bei einer
neuen Port-Zuordnung erneut.
Normale Events werden nicht als Attributzustand gespeichert und bei einer neuen Port-Zuordnung
nicht erneut gesendet, wenn sie schon übertragen wurden.

```mermaid
sequenceDiagram
    participant S as Bridge-Kontext der Shell
    participant M as Bridge-Kontext des MFE
    S->>S: Kind-MFE mit Bridge-ID registrieren
    opt Startattribute vorab setzen
        S->>S: sendAttributes(...) am Bridge-Handle
    end
    M->>M: Empfangs-Callback registrieren (onEventFromHost)
    M->>S: Mit derselben Bridge-ID anmelden (Announce)
    opt Attribute vorgemerkt
        S-->>M: mfe-bridge:attributes über den Channel (vor dem ACK)
    end
    S-->>M: Anmeldung bestätigen (ACK)
    S<<->>M: Normale Events über denselben Channel
```

## 1. [Shell][g-shell]: [Bridge-Handle][g-bridge-handle] vorbereiten

Die [Shell][g-shell] erzeugt mit `createBridgeContext()` aus `@dvag/mfe-bridge`
ihren [**Bridge-Kontext**][g-bridge-kontext],
ein lokales `BridgeContext`-Objekt.
Der Aufruf legt die Map `mfeConnectionState` an und richtet den `message`-Listener im Fenster
der [Shell][g-shell] ein.

```ts
import { createBridgeContext } from '@dvag/mfe-bridge';

const mfeId = 'example-1'; // Bridge-ID
const bridgeContext = createBridgeContext();
const bridgeHandle = bridgeContext.registerChildMFE(mfeId);
```

Die Beispiele erzeugen den [Bridge-Kontext][g-bridge-kontext] explizit;
**der Default-Import liefert einen bereits beim Laden der Bibliothek erzeugten
[Bridge-Kontext][g-bridge-kontext].**

`registerChildMFE(mfeId)` legt unter der [**Bridge-ID**][g-bridge-id] (`mfeId`) einen Eintrag in der Map an.
Der Eintrag enthält die ID und einen `PortBuffer`.
Der Aufruf liefert das [**Bridge-Handle**][g-bridge-handle] für die [Bridge][g-bridge] zu diesem
[Kind-MFE][g-mfe] zurück.
Ein `channelPort` ist noch nicht zugeordnet.
Die [Shell][g-shell] kann bereits `bridgeHandle.onEventFromMFE(...)` registrieren und mit
`bridgeHandle.sendAttributes(...)` Attribute vormerken.
`interceptSend()` merkt sich die übergebenen Attributwerte: Bei einer erneuten [Port-Zuordnung][g-port]
sendet die Bibliothek die gespeicherten Werte über den neuen [Port][g-port] erneut.
Empfohlene Reihenfolge: erst das [Kind-MFE][g-mfe] registrieren, dann den iFrame laden.

Quellcode: [`createBridgeContext()` und `message`-Listener][core-context],
[`registerChildMFE()`][core-register].

## 2. [MFE][g-mfe]: Anmelden und [Channel][g-channel] aufbauen

### Vorbereitung

Das [MFE][g-mfe] erzeugt seinen eigenen [Bridge-Kontext][g-bridge-kontext] mit derselben Funktion
wie die [Shell][g-shell].
Die [Bridge-ID][g-bridge-id] in `announceToHost(mfeId)` muss mit der aus `registerChildMFE(mfeId)`
übereinstimmen.
So ordnet die [Shell][g-shell] den [Announce][g-announce] der richtigen [Bridge][g-bridge] zu.
Wie die [Shell][g-shell] dem [MFE][g-mfe] die [Bridge-ID][g-bridge-id] übergibt, gibt die Bibliothek
nicht vor.

```js
import { createBridgeContext } from '@dvag/mfe-bridge';

const mfeId = 'example-1'; // Beispiel für die von der Shell übergebene Bridge-ID.
const bridgeContext = createBridgeContext();
bridgeContext.announceToHost(mfeId);
```

`createBridgeContext()` legt `announcedToHost = 0`, den `hostEventBuffer` und den [ACK-Handler][g-ack] an.
Es richtet auch die `mfeConnectionState`-Map und den Fenster-Listener für eigene [Kind-MFEs][g-mfe] ein.
Der Aufruf sendet noch nichts.
Die beiden anfänglichen [Channels][g-channel] bleiben ungenutzt:
Schon der erste [Announce-Versuch][g-announce] erzeugt zwei neue.

`onEventFromHost(...)` ist für den [Handshake][g-handshake] nicht nötig.
Wenn das [MFE][g-mfe] Startattribute erwartet, registriert es den Callback vor dem [Announce][g-announce]:
Die [Shell][g-shell] kann Attribute schon vor dem [ACK][g-ack] senden.
Erst `announceToHost(mfeId)` startet den [Handshake][g-handshake].
Das [MFE][g-mfe] kann die Methode direkt aufrufen.
Alternativ übernimmt ein Framework-Adapter den Aufruf, in Angular etwa `initWithMFEBridge(...)`,
das die Komponente in `ngOnInit()` aufruft.

### [Announce][g-announce] und [ACK][g-ack]

Das Diagramm zeigt die [Registrierung][g-registrierung] und den [Handshake][g-handshake] bis zum [ACK][g-ack].
Die Namen in `{geschweiften Klammern}` stammen aus dem Code.

```mermaid
block-beta
    columns 5

    block:mfe:2
        columns 3
        MH["MFE · Bridge-Kontext {BridgeContext}"] space START
        space:3
        MS["Anmeldestatus {announcedToHost}<br/>0 → 1 → 2 (ACK)"] space TA["MFE: Anmeldeversuch {tryAnnounce()}<br/>erzeugt A und B pro Versuch<br/>vor dem Announce-Versand"]
        space:3
        CA["Anmeldung A {mfe-bridge:announce} · Current Window<br/>windowRef.postMessage(...)<br/>Bridge-ID {mfeId} + A.port2"] space CB["Anmeldung B {mfe-bridge:announce} · Parent Window<br/>windowRef.parent.postMessage(...)<br/>Bridge-ID {mfeId} + B.port2"]
        space:3
        A["Channel A {hostChannel}<br/>= new MessageChannel()"] space B["Channel B {iFrameHostChannel}<br/>= new MessageChannel()"]
        space:3
        PA["channelPort A {port1 : MessagePort}"] space PB["channelPort B {port1 : MessagePort}"]
        space:3
        MB["{PortBuffer}<br/>{hostEventBuffer}<br/>setPorts(A.port1, B.port1)"]:3
        space:3
        MP["Gewählter channelPort {MessagePort}<br/>A.port1 oder B.port1"]:3
    end

    space

    block:shell:2
        columns 3

        SW["Browserfenster {windowRef : Window}"] SH["Shell · Bridge-Kontext {BridgeContext}"]:2
        space:3
        space SS["Anmeldestatus {announcedToHost}<br/>0 (kein eigener Announce)"] CO["Bridge-Handle {MFEConnector}"]

        space:3
        SL["Fenster-Listener {message}"] space:2
        space:3
        space ST["Bridge-Eintrag {MFEConnectionState}<br/>Eintrag in der Map {mfeConnectionState}"] space
        space:3
        SB["{PortBuffer}<br/>{state.portBuffer}"]:3
        space:3
        SP["Empfangener channelPort {MessagePort}<br/>A.port2 oder B.port2"]:3
        space:3
        ACK["Anmeldebestätigung {mfe-bridge:ack}<br/>Antwort über port2"]:3
    end
    MH --> MS
    START -- "createBridgeContext()" --> MH
    MH -- "announceToHost(mfeId)" --> TA
    TA -- "immer" --> CA
    TA -- "wenn Parent ≠ Current" --> CB
    CA --> SW
    CB --> SW

    SH --> SS
    SH -- "bei createBridgeContext erstellt" --> SL
    SH -- "registerChildMFE(mfeId)" --> CO
    CO -- "nutzt" --> ST
    SW -- "Browser: message" --> SL
    SL -- "findet state über Bridge-ID {mfeId}" --> ST
    SL -- "state.portBuffer.setPort(event.ports[0])" --> ST
    ST -- "portBuffer" --> SB
    SB -- "port2 zugeordnet" --> SP

    A --> PA
    B --> PB
    PA --> MB
    PB --> MB
    MB -- "finalizeSet() setzt port" --> MP
    SP --> ACK
    ACK -- "ACK über den Channel" --> MP

    classDef handshake fill:#174E38,stroke:#4ADE80,color:#F0FDF4;
    class MS,CA,CB,ACK,TA,SW,SL,ST,SB,SP,MP handshake
    classDef hidden fill:transparent,stroke:transparent,color:transparent;
    class START hidden
```

`announceToHost(mfeId)` setzt `announcedToHost` auf `1` und startet `tryAnnounce()`.
Der Versuch erzeugt `hostChannel` und `iFrameHostChannel`.
Mit `hostEventBuffer.setPorts(...)` lauscht das [MFE][g-mfe] an beiden `port1`-Enden.

Jeder [`MessageChannel`](https://developer.mozilla.org/en-US/docs/Web/API/MessageChannel) hat zwei
`MessagePort`-Objekte, im Ablauf `channelPort` genannt.
Das [MFE][g-mfe] behält `port1` und überträgt mit jedem [Announce][g-announce] den passenden `port2`:

- `windowRef.postMessage(...)` sendet [Announce][g-announce] und `hostChannel.port2` immer ins eigene Fenster.
- `windowRef.parent.postMessage(...)` sendet [Announce][g-announce] und `iFrameHostChannel.port2` ins Parent-Fenster,
  aber nur wenn `windowRef !== windowRef.parent` gilt.

Dasselbe `port2`-Objekt lässt sich nicht an beide Fenster übertragen.
Die [Announce-Nachrichten][g-announce] enthalten dieselbe [Bridge-ID][g-bridge-id] (`mfeId`);
jedes Zielfenster verarbeitet seinen [Announce][g-announce] unabhängig vom anderen.

1. Der Fenster-Listener der [Shell][g-shell] liest `mfe-bridge:announce` samt [Bridge-ID][g-bridge-id]
   (`mfeId`) aus `event.data`.
2. Ohne passende registrierte [Bridge-ID][g-bridge-id] ignoriert die [Shell][g-shell] den [Announce][g-announce].
3. Andernfalls ordnet `state.portBuffer.setPort(event.ports[0])` den übertragenen `port2` dem
   `PortBuffer` für diese [Bridge][g-bridge] zu.
   `setPort(...)` sendet gepufferte Nachrichten und ruft `onPortReset()` für die gespeicherten
   Attribute auf.
4. Die [Shell][g-shell] sendet `mfe-bridge:ack` über den empfangenen `port2`.

Pro Versuch wählt das [MFE][g-mfe] den [Channel][g-channel], auf dessen `port1` zuerst eine Nachricht eingeht.
Das können vorgemerkte Attribute sein.
Erst das [ACK][g-ack] setzt `announcedToHost` auf `2`.
Es bestätigt die Anmeldung, nicht die Verarbeitung eines fachlichen Events.
Der erste Versuch startet sofort; ohne [ACK][g-ack] folgt alle 100 ms ein neuer.

Quellcode: [Anmeldung und zwei Versandwege][core-announce],
[Fenster-Listener][core-context] für den [Announce][g-announce], [Portwahl und Puffer][port-buffer].

## 3. Nachrichten über den [Channel][g-channel] austauschen

Das Diagramm setzt voraus, dass der [Channel][g-channel] ausgewählt ist und beide Seiten ihren [Port][g-port] haben.
Ein [Bridge-Kontext][g-bridge-kontext] verwaltet höchstens eine [Bridge][g-bridge] nach oben zur [Shell][g-shell]
und kann mehrere [Bridges][g-bridge] nach unten zu [Kind-MFEs][g-mfe] verwalten.
Nach oben steht die [Bridge][g-bridge] zur [Shell][g-shell] für diesen Kontext fest.
Das [MFE][g-mfe] ruft `sendEventToHost(...)` direkt am [Bridge-Kontext][g-bridge-kontext] auf, ohne eine
[Bridge-ID][g-bridge-id] anzugeben oder ein separates [Bridge-Handle][g-bridge-handle] zu verwenden.
Nach unten wählt die [Shell][g-shell] die [Bridge][g-bridge] über die [Bridge-ID][g-bridge-id],
wenn sie das zugehörige [Bridge-Handle][g-bridge-handle] erhält.
Beim Senden über dieses Handle muss sie die ID nicht erneut angeben.
In beiden Richtungen laufen die Nachrichten über den jeweiligen [Channel][g-channel].

Beim Senden ruft der `PortBuffer` der jeweiligen Seite `postMessage({ event, data })` am eigenen [Port][g-port] auf.

```mermaid
block-beta
columns 3

SH["Shell · Bridge-Kontext {BridgeContext}"] space MH["MFE · Bridge-Kontext {BridgeContext}<br/>Senden: sendEventToHost(...)<br/>Empfang: Callback aus onEventFromHost(...)"]

space:3

C["Bridge-Handle {MFEConnector}<br/>Senden: sendToMFE(...) oder sendAttributes(...)<br/>Empfang: Callback aus onEventFromMFE(...)"] space NH["Bridge-Handle<br/>Hier nicht nötig:<br/>Bridge nach oben eindeutig"]

space:3

SB["{PortBuffer}<br/>{state.portBuffer}"] space MB["{PortBuffer}<br/>{hostEventBuffer}"]

space:3

SP["port2"] CH["Channel · { eventName, data }"] MP["port1"]

SH --- C
C <--> SB
SB <--> SP
MH <--- NH
NH ---> MB
MB <--> MP
SP <--> CH
CH <--> MP

classDef notNeeded stroke-dasharray:6 4;

class NH notNeeded
```

- **[Shell][g-shell] → [MFE][g-mfe]:** `bridgeHandle.sendToMFE(name, payload)` sendet ein Event.
  `bridgeHandle.sendAttributes(...)` sendet das vordefinierte Event `mfe-bridge:attributes`.
  Das [MFE][g-mfe] empfängt beides über einen mit `bridgeContext.onEventFromHost(...)` registrierten Callback.
- **[MFE][g-mfe] → [Shell][g-shell]:** `bridgeContext.sendEventToHost(name, payload)` übergibt `{ event, data }`
  an den `hostEventBuffer`, der die Nachricht über den gewählten [Port][g-port] sendet.
  Der `state.portBuffer` auf der [Shell-Seite][g-shell] gibt Eventname und Payload an den mit
  `bridgeHandle.onEventFromMFE(...)` registrierten Callback weiter.

Das Promise von `sendEventToHost(...)` bestätigt nicht, dass die [Shell][g-shell] das Event verarbeitet hat.

## Beispiele

### Ein [MFE][g-mfe] mit Angular anbinden

Der optionale Angular-Adapter übernimmt den Aufruf von `announceToHost(mfeId)`:

```ts
readonly mfeBridgeIdentifier = input('');
private readonly bridgeContext = createBridgeContext();

ngOnInit(): void {
  initWithMFEBridge(this, this.bridgeContext);
}
```

[`initWithMFEBridge(...)`][angular-init] registriert einen Callback, der eingehende
`mfe-bridge:attributes` in `bridgeSignal`s schreibt.
Danach liest der Adapter die [Bridge-ID][g-bridge-id] aus dem Angular-Input `mfeBridgeIdentifier`.
Der Input ist eine Konvention dieses Adapters, keine Voraussetzung für die Bibliothek selbst.

### Verschachtelte iFrames: eine Anwendung, zwei Rollen

Für ein [MFE][g-mfe] im inneren iFrame ist `window.parent` der äußere iFrame, **nicht** die oberste [Shell][g-shell].
Die Anmeldung wird nicht automatisch eine Ebene höher weitergereicht.
Der äußere iFrame ist **[Shell][g-shell] für sein [Kind-MFE][g-mfe]** und
**[MFE][g-mfe] gegenüber der oberen [Shell][g-shell]**.

```mermaid
sequenceDiagram
    participant I as Inneres MFE (Sub-iFrame)
    participant A as Äußerer iFrame (MFE und Shell)
    participant P as Übergeordnete Shell

    P->>P: registerChildMFE(idAussen)
    A->>P: announceToHost(idAussen) → äußerer Channel
    A->>A: registerChildMFE(idInnen)
    I->>A: announceToHost(idInnen) → innerer Channel

    I->>A: Fachliches Event über den inneren Channel
    A->>A: onEventFromMFE(name, payload) empfängt das Event am inneren Bridge-Handle
    A->>P: Relay ruft sendEventToHost(name, payload) auf → äußerer Channel
    P->>P: onEventFromMFE(name, payload) am Bridge-Handle für idAussen
```

Die obere [Shell][g-shell] empfängt das Ereignis am [Bridge-Handle][g-bridge-handle] des **äußeren** iFrames,
nicht am [Bridge-Handle][g-bridge-handle] des inneren.
Das [Relay][g-relay] muss ausdrücklich implementiert werden;
die Bibliothek leitet Nachrichten nicht automatisch weiter.
In Gegenrichtung ist ebenfalls ein [Relay][g-relay] nötig: Der äußere iFrame empfängt über
`onEventFromHost(...)` und sendet mit `sendToMFE(...)` am inneren [Bridge-Handle][g-bridge-handle] weiter.

### Salesforce-Einbettung im Antragsmanager

Salesforce ist hier das [Portal][g-portal] und übernimmt gegenüber dem Wrapper die Rolle der [Shell][g-shell].
Die Kinder in diesem Beispiel sind **keine weiteren iFrames**.
Es sind Produktsuche und Warenkorb im selben iFrame.
Die Rollen sind trotzdem dieselben:

| Beziehung | [Shell][g-shell] | [MFE][g-mfe] | Beleg |
| --- | --- | --- | --- |
| Außen | Salesforce | Antragsmanager-Wrapper | [Einbettungsvertrag][salesforce-vertrag] und [Anmeldung des Wrappers][salesforce-anmeldung] |
| Innen | Antragsmanager-Wrapper | Produktsuche und Warenkorb | Der Wrapper [registriert beide Kinder, sendet Kontext und empfängt die Events][salesforce-kinder]. |
| Weiterleitung nach außen | – | Antragsmanager-Wrapper | Das [Relay][g-relay] [sendet Name und Payload unverändert][salesforce-relay] über den äußeren Kontext. |

Der [Fensteradapter][salesforce-fensteradapter]
hält die inneren Anmeldungen im eigenen iFrame.
Dadurch registriert Salesforce nur den äußeren Wrapper und muss die beiden inneren [Bridge-IDs][g-bridge-id]
nicht kennen.

`@dvag/mfe-toolkit` ist an diesem Nachrichtenfluss nicht beteiligt.
Der Antragsmanager nutzt das Toolkit z. B. [für die URL-Auflösung][antragsmanager-portal-url].

## Stolperfallen

### Dieselbe [Bridge-ID][g-bridge-id] mehrfach registrieren

- **Zwei Zielfenster:** Hat je eine [Shell][g-shell] im eigenen Fenster und im Parent-Fenster dieselbe
  [Bridge-ID][g-bridge-id] registriert, können beide auf ihren jeweiligen [Announce][g-announce] antworten.
  Das [MFE][g-mfe] wählt trotzdem pro Versuch nur den [Channel][g-channel], auf dem zuerst eine Nachricht eingeht.
- **Derselbe [Bridge-Kontext][g-bridge-kontext]:** Ein zweiter Aufruf von `registerChildMFE(mfeId)` mit derselben
  [Bridge-ID][g-bridge-id] ersetzt den vorhandenen Eintrag, statt eine zweite [Bridge][g-bridge] anzulegen.

## Glossar

| Begriff | Im Code | Bedeutung | Abgrenzung |
| --- | --- | --- | --- |
| <a name="glossar-shell"></a>**Shell** | `Host` als Rollenname, z. B. in `sendEventToHost()` | Die einbettende Seite in der Beziehung zu einem **MFE**. | |
| <a name="glossar-mfe"></a>**MFE** (Microfrontend) | `MFE` als Rollenname, z. B. in `registerChildMFE()` | Die eingebettete Seite in der Beziehung zu ihrer **Shell**. | Dieselbe Anwendung kann für ein eigenes Kind-**MFE** die **Shell** sein. |
| <a name="glossar-portal"></a>**Portal** | – | Der übergeordnete Anwendungskontext für Einbettung und Navigation, etwa Salesforce. | **Shell** ist kein Synonym für **Portal**. |
| <a name="glossar-bridge"></a>**Bridge** | `MFEConnectionState` für den Eintrag auf der Shell-Seite | Die Beziehung für den Nachrichtenaustausch zwischen einer **Shell** und einem bestimmten Kind-**MFE**. | Kein einzelnes Objekt für beide Seiten. |
| <a name="glossar-bridge-kontext"></a>**Bridge-Kontext** | `BridgeContext` | Eine lokale Instanz zur Verwaltung von **Bridges**. | Höchstens eine **Bridge** zur **Shell**, mehrere zu eigenen Kind-**MFEs** möglich. |
| <a name="glossar-bridge-id"></a>**Bridge-ID** | `mfeId` | Identifiziert eine registrierte **Bridge** und damit, sobald sie verbunden ist, ihren aktuellen **Channel**. | Die **Shell** registriert sie, das **MFE** verwendet dieselbe Kennung beim **Announce**. |
| <a name="glossar-bridge-handle"></a>**Bridge-Handle** | `MFEConnector` | Der Zugang der **Shell** zu einer konkreten **Bridge** mit einem Kind-**MFE**. | Kann existieren, bevor ein **Channel** zugeordnet ist. |
| <a name="glossar-registrierung"></a>**Registrierung** | `registerChildMFE()` | Die Zuordnung einer **Bridge-ID** zu einer **Bridge** auf der Seite der **Shell**. | Anmeldung ist kein Synonym für Registrierung. |
| <a name="glossar-handshake"></a>**Handshake** | Startet mit `announceToHost()` | Der Verbindungsaufbau zwischen **MFE** und **Shell** vom **Announce** bis zum **ACK**. | |
| <a name="glossar-announce"></a>**Announce** | `mfe-bridge:announce` | Die Anmeldenachricht, mit der das **MFE** den **Handshake** beginnt. | Init ist kein eigener Nachrichtenname. |
| <a name="glossar-ack"></a>**ACK** | `mfe-bridge:ack` | Die Bestätigung der Anmeldung durch die **Shell**. | Keine Bestätigung eines fachlichen Events. |
| <a name="glossar-channel"></a>**Channel** | `MessageChannel` | Der gemeinsame Transportweg, über den **Shell** und **MFE** in beide Richtungen Nachrichten austauschen. | |
| <a name="glossar-port"></a>**Port** | `MessagePort` | Eines der beiden Enden eines **Channels**. | |
| <a name="glossar-relay"></a>**Relay** | – | Die Weiterleitung einer Nachricht von einem **Channel** auf einen anderen. | Die einbettende Anwendung implementiert es selbst. |

[g-shell]: #glossar-shell
[g-mfe]: #glossar-mfe
[g-portal]: #glossar-portal
[g-bridge]: #glossar-bridge
[g-bridge-kontext]: #glossar-bridge-kontext
[g-bridge-id]: #glossar-bridge-id
[g-bridge-handle]: #glossar-bridge-handle
[g-registrierung]: #glossar-registrierung
[g-handshake]: #glossar-handshake
[g-announce]: #glossar-announce
[g-ack]: #glossar-ack
[g-channel]: #glossar-channel
[g-port]: #glossar-port
[g-relay]: #glossar-relay

[core-context]: https://github.com/dvag/mfe-bridge/blob/957f4a6cfee0ac8fd0a114aa98c9dfff77515344/src/core.ts#L92-L173
[core-register]: https://github.com/dvag/mfe-bridge/blob/957f4a6cfee0ac8fd0a114aa98c9dfff77515344/src/core.ts#L145-L173
[angular-init]: https://github.com/dvag/mfe-bridge/blob/957f4a6cfee0ac8fd0a114aa98c9dfff77515344/src/angular/index.ts#L36-L105
[core-announce]: https://github.com/dvag/mfe-bridge/blob/957f4a6cfee0ac8fd0a114aa98c9dfff77515344/src/core.ts#L175-L226
[port-buffer]: https://github.com/dvag/mfe-bridge/blob/957f4a6cfee0ac8fd0a114aa98c9dfff77515344/src/portBuffer.ts#L88-L153
[antragsmanager-portal-url]: https://github.com/dvag/antragsservice/blob/41fbb5f3c079231bfb426dff79fcd96789aa5137/libs/shared/src/lib/services/portal.ts#L41-L48
[salesforce-vertrag]: https://github.com/dvag/antragsservice/blob/41fbb5f3c079231bfb426dff79fcd96789aa5137/specs/integrations/salesforce-antragsmanager-iframe.md#einbettungsvertrag
[salesforce-anmeldung]: https://github.com/dvag/antragsservice/blob/41fbb5f3c079231bfb426dff79fcd96789aa5137/libs/salesforce-einbettung/src/lib/salesforce-einbettung/salesforce-einbettung.component.ts#L149-L163
[salesforce-kinder]: https://github.com/dvag/antragsservice/blob/41fbb5f3c079231bfb426dff79fcd96789aa5137/libs/salesforce-einbettung/src/lib/salesforce-einbettung/salesforce-einbettung.component.ts#L197-L222
[salesforce-relay]: https://github.com/dvag/antragsservice/blob/41fbb5f3c079231bfb426dff79fcd96789aa5137/libs/salesforce-einbettung/src/lib/portal-relay/portal-relay.ts#L12-L17
[salesforce-fensteradapter]: https://github.com/dvag/antragsservice/blob/41fbb5f3c079231bfb426dff79fcd96789aa5137/libs/salesforce-einbettung/src/lib/bridge/bridge-fenster.ts#L20-L34
