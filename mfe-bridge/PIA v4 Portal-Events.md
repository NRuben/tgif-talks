# PIA v4: Portal-Events über die MFE-Bridge

**PIA v4 definiert versionierte Portal-Events, die ein Microfrontend (MFE) über die MFE-Bridge
an seine Shell senden kann.**
Das npm-Paket [`@dvag/vp-digital-schnittstellen`][pia-paket] veröffentlicht die Eventnamen und
Payload-Typen neben den OpenAPI-Spezifikationen.
Die Portal-Events sind Browsernachrichten, keine HTTP-Aufrufe an eine Produktstrecke.

| Wer? | Aufgabe |
| --- | --- |
| PIA v4 | Definiert den Eventnamen, die erlaubten Payloads und deren Bedeutung. |
| MFE | Sendet das Event über `sendEventToHost(...)` an seinem Bridge-Kontext. Eine Ziel-ID oder ein separates Handle braucht es dafür nicht. |
| MFE-Bridge | Transportiert Eventname und Payload über den Channel. |
| Shell | Empfängt das Event über `onEventFromMFE(...)` am Bridge-Handle des Kindes und verarbeitet es nach dem Eventvertrag. |

## Welche Nachrichten definiert die MFE-Bridge selbst?

Die [MFE-Bridge-Dokumentation][bridge-events] unterscheidet den Handshake von Nachrichten
für Attribute, iFrame-Größe und Speichern.

| Nachricht | Richtung | Zweck |
| --- | --- | --- |
| `mfe-bridge:announce` | MFE → Shell | Kind-MFE anmelden und einen Port übergeben |
| `mfe-bridge:ack` | Shell → MFE | Anmeldung bestätigen |
| `mfe-bridge:attributes` | Shell → MFE | Attributwerte übergeben oder aktualisieren |
| `mfe-bridge:frame-resize` | MFE → Shell | iFrame-Größe melden |
| `mfe-bridge:saveRequest` | Shell → MFE | Speichern anfordern |
| `saveResponseOK`, `saveResponseError` | MFE → Shell | Ergebnis des Speicherns melden |
| `dirtyState` | MFE → Shell | Melden, ob ungespeicherte Änderungen vorliegen |

Announce und ACK verarbeitet die Bridge intern.
Bei einer Event-Nachricht von der Shell bekommt der mit `onEventFromHost(...)` registrierte
Callback den Eventnamen und die Daten.
Am Namen `mfe-bridge:attributes` erkennt das MFE, dass die Daten Attributwerte sind.

## Zwei Portal-Events aus PIA v4

- **`portalNavigationAngefordert.v4`:** Das MFE fordert eine Navigation an. Um beispielsweise eine Produktstrecke zu öffnen, sendet es den `portalIntegrationName` und den relativen `pfad`. Die Shell löst das Ziel auf, prüft die URL und navigiert.
- **`warenkorbauswahlGeaendert.v4`:** Der Antragsmanager meldet, dass eine Änderung der Warenkorbauswahl gespeichert wurde. Das Event hat keine Payload. Das Portal lädt den aktuellen Auswahlzustand selbst nach.

Beim Warenkorb-Event sieht man die Aufteilung direkt: Der Eventname kommt aus dem PIA-Paket,
die Sendemethode vom Bridge-Kontext.

```ts
import { WARENKORBAUSWAHL_GEAENDERT_V4 } from '@dvag/vp-digital-schnittstellen';

await bridgeContext.sendEventToHost(WARENKORBAUSWAHL_GEAENDERT_V4, undefined);
```

## Gegenrichtung: Startkontext vom Portal zum MFE

Die Shell kann Startattribute mit `sendAttributes(...)` am Bridge-Handle senden.
Das MFE empfängt sie am Bridge-Kontext über `onEventFromHost(...)` als `mfe-bridge:attributes`.
Welche Felder das MFE bekommt, legt der jeweilige Einbettungsvertrag fest.
Die PIA-v4-Doku nennt im allgemeinen Ablauf eine oder mehrere Kundennummern als Kundenkontext,
definiert dort aber keinen vollständigen Attributsatz.

Bei der [Salesforce-Einbettung][salesforce] übergibt das Portal an den Antragsmanager-Wrapper
eine oder mehrere Kundennummern, bei Privatkunden die Haushalts-ID und optional die
Beratungssitzungs-ID im URL-Fragment.
Der Wrapper ist die Shell für Produktsuche und Warenkorb und reicht den Kontext an beide
als Bridge-Attribute weiter.
Die VB-Nummer ist hier kein Startattribut: Der Antragsservice leitet sie aus dem
authentifizierten Backend-Request ab.

## Weiterlesen und ausprobieren

- Die [PIA-v4-Dokumentation zu Portal-Events][portal-event] beschreibt Varianten, Payloads und das erwartete Verhalten des Portals.
- [MFE-Bridge: Rollen und Nachrichtenfluss](MFE-Bridge%20Shell%2C%20MFE%20und%20Nachrichtenfluss.md) erklärt Bridge-Kontext, Bridge-Handle, Bridge-ID und Channel.
- Die [Demo mit Startanleitung](demo/README.md) zeigt den Nachrichtentransport mit eigenen Demo-Events.

[pia-paket]: https://github.com/dvag/vp-digital-schnittstellen/blob/4.0.1/src/main/resources/service-api-package/README.md
[bridge-events]: https://github.com/dvag/mfe-bridge/blob/957f4a6cfee0ac8fd0a114aa98c9dfff77515344/INTERNAL-EVENTS.md
[portal-event]: https://github.com/dvag/vp-digital-schnittstellen/blob/4.0.1/src/docs/asciidoc/_details/_MfeBridgeEvents.adoc
[salesforce]: https://github.com/dvag/antragsservice/blob/41fbb5f3c079231bfb426dff79fcd96789aa5137/specs/integrations/salesforce-antragsmanager-iframe.md#fragmentvertrag-v1
