# Mermaid-Quellen für das Foliendeck

Die Reihenfolge entspricht den Bildern `graphics/diagramme-1.png` bis `graphics/diagramme-5.png`.
Zum Neurendern aus `mfe-bridge/` mit installierter Mermaid-CLI:

```sh
mkdir -p graphics
output=$(mktemp -d)
mmdc -i diagramme.md -o "$output/diagramme.md" -a graphics -e png -t dark -b transparent -s 2
```

Das ausführliche ACK-Diagramm kommt direkt aus der [technischen Doku](MFE-Bridge%20Shell%2C%20MFE%20und%20Nachrichtenfluss.md#announce-und-ack).
Zum Neurendern separat aus derselben Quelle lesen:

```sh
awk '/^[[:space:]]*block-beta$/ { diagram = 1 } diagram && /^```$/ { exit } diagram { print }' \
  'MFE-Bridge Shell, MFE und Nachrichtenfluss.md' > "$output/handshake.mmd"
mmdc -i "$output/handshake.mmd" -o graphics/handshake-detail.png -t dark -b transparent -s 2
mmdc -i "$output/handshake.mmd" -o graphics/handshake-detail.svg -t dark -b '#090812'
```

## 1. Shell und MFE

```mermaid
---
config:
  sequence:
    mirrorActors: false
---
sequenceDiagram
    participant S as Shell
    participant M as MFE im iFrame
    S->>M: Startkontext
    M->>S: Navigationsanfrage
```

## 2. Announce und Port-Übergabe

```mermaid
---
config:
  sequence:
    mirrorActors: false
---
sequenceDiagram
    participant S as Shell
    participant M as MFE im iFrame
    Note over S: Kind mit Bridge-ID registrieren
    Note over M: MessageChannel erzeugen,<br/>port1 behalten
    M->>S: Announce per Fensternachricht<br/>mit Bridge-ID und port2
    Note over S: port2 dem Kind zuordnen
```

## 3. ACK und Nachrichten auf dem Channel

```mermaid
---
config:
  sequence:
    mirrorActors: false
---
sequenceDiagram
    participant S as Shell · port2
    participant M as MFE · port1
    S->>M: ACK
    M->>S: Fachliches Event
    S->>M: Beispiel: Antwort auf das Event
```

## 4. Verschachtelte Shells

```mermaid
flowchart LR
    S["Äußere Shell"] <-->|Channel 1| A["A · MFE und Shell"]
    A <-->|Channel 2| B["B · MFE"]
```

## 5. Einbettung in der lokalen Test-Shell

```mermaid
flowchart LR
    S["Test-Shell<br/>/mfe-test/editieren/&lt;trid&gt;"]
    M["Tarifrechner im iFrame<br/>/editieren/&lt;trid&gt;"]
    S -->|"mfe-bridge-identifier = TRID"| M
    M -->|"portalNavigationAngefordert.v4"| S
```
