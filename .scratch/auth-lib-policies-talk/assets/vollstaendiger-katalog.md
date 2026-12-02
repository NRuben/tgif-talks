# Vollständiges Rollen- und Attributinventar für Teil 1

Stand: 12.10.2026.
Ergänzung zu [Berechtigungsmodell](berechtigungsmodell.md) für
[Vollständiger Katalog: jeden Rollen- und Attributeintrag für den Talk abgleichen](../issues/07-vollstaendiger-katalog.md).
Das Inventar erfasst jeden belegten Eintrag und seine Quellenlücken.
Die Auswahl von Beispielen und die Verteilung auf Folien bleiben beim Vortragenden.

## 1. Quellen und Zählung

Es gelten dieselben fixierten Quellen wie in der vorausgehenden Recherche:

- **D — Fachdefinition Version 20:** `/Users/Noah.Ruben/Downloads/Definition und Mapping der fachlichen Rollen & Attribute.md`; Versionstabelle `3–26`, Rollen `35–57`, Attribute `71–355`.
- **K — Zentraler Katalog `1.10.0`:** [roles-attributes.json](https://github.com/dvag/auth-policies/blob/2717052cfd7149a8bd962c84d93603b20ec0b8e7/policies/roles-attributes.json), Commit `2717052cfd7149a8bd962c84d93603b20ec0b8e7`, JSON-Blob `f6805053686e1591a60076c76f1a0d6db6dd4e6b`.
  Dieser Blob war beim bereits erfolgten Remote-Abgleich identisch mit `main` bei `cc52d81d2cc82871bf8fa1dbc64ee09953b99404`.
- **A — Abschluss-DPL der Integration:** [app-api-vp-digital-vertragsabschluss.dpl](https://github.com/dvag/vp-digital-abschluss-frontend/blob/d78b01b3fce844635b610f99ae1982ccf8f68b94/backend/src/main/resources/dpl-resources/app-api-vp-digital-vertragsabschluss.dpl), Commit `d78b01b3fce844635b610f99ae1982ccf8f68b94`, `1–71`.

`D:…`, `K:…` und `A:…` bezeichnen im Folgenden die Zeilen dieser Quellen.
Für die Zählung wurden Rollenlisten, Attributabschnitte und tatsächlich verwendete
DPL-Regelrollen erneut rein lesend verglichen.

| Quelle / Menge | Rollen | Attribute | Einordnung |
| --- | ---: | ---: | --- |
| Fachdefinition D | 21 | 15 | Attribute einschließlich des ausdrücklich zurückgestellten Eintrags **Owner**; ohne den Metaabschnitt „Attributparameter“. |
| Zentraler Katalog K | 19 | 14 | Alle 19 Rollen auch in D; alle 14 Attribute fachlich auch in D beschrieben. |
| Abschluss-DPL A | 20 Regelrollen | 1 referenziertes Attribut | DPL definiert keine Rollen oder Attribute; verwendet `dvag-erlaubnisse`. Zusätzlich nennt der TODO-Kommentar zwei STD-OS-Rollen, die keine Regeln haben. |
| Vereinigung D + K | 21 | 15 | K ergänzt keine neuen Rollennamen gegenüber D. |
| Nur in A, weder D noch K | 3 | 0 | `assistenz-vip`, `assistenz-absl`, `vertretung-vip`; fachliche Definition ungeklärt. |
| Vereinigung D + K + A | **24** | **15** | **39 Einträge**: 24 Rollennamen und 15 fachliche Attributeinträge. |

Von den 19 Katalogrollen haben 13 `foreign-context: true` und sechs `false`.
D markiert 15 Rollen als Fremdkontext; die zwei zusätzlichen sind die STD-OS-Rollen.
A verwendet 17 Katalogrollen und drei dort nicht definierte Rollen.
Die Katalogrollen `uvb` und `assistent` kommen in keiner Regel von A vor.
Diese Mengen sind keine Aussage über den tatsächlichen Rollout oder die Zahl der Rollen
einer einzelnen Anmeldung.

Die 14 technischen Attributnamen aus K plus der fachliche Eintrag **Owner** bilden die 15er-Menge.
Für Owner ist damit ausdrücklich kein technischer DPL-Bezeichner `owner` bestätigt.

## 2. Rollen: gemeinsame Attributmengen

Die folgenden Kürzel sind ausschließlich Lesehilfen für dieses Inventar.
Sie sind keine Rollen, DPL-Gruppen oder Vererbungsregeln.
Reihenfolgeunterschiede in den JSON-Listen ändern die hier verglichenen Mengen nicht.

| Kürzel | Vollständige Attributmenge | Anzahl |
| --- | --- | ---: |
| **B** | `direktion`, `strukturstufe`, `praxisstufe`, `vertriebsgesellschaft`, `vb-kennung` | 5 |
| **V** | B plus `sperrvermerke` | 6 |
| **F** | B plus `erlaubnisse`, `dvag-erlaubnisse`, `lizenz`, `offene-pilotgruppen`, `geschlossene-pilotgruppen`, `sperrvermerke` | 11 |
| **U** | `erlaubnisse`, `dvag-erlaubnisse`, `geschlossene-pilotgruppen`, `vb-kennung`, `sperrvermerke` | 5 |
| **E** | `erlaubnisse`, `dvag-erlaubnisse`, `lizenz` | 3 |
| **I** | `organisationseinheit`, `dvag-erlaubnisse`, `sondererlaubnisse` | 3 |
| **S** | `nutzer-kennung` | 1 |

Die Kürzel bilden `allowed-attributes` aus K ab; der folgende Vergleich nennt Abweichungen in D.
**„Leer in D“ heißt: Im vorliegenden Markdown-Export ist die Attributzelle leer.**
Das ist weder ein Beleg für „keine Attribute“ noch für eine automatische Übernahme der
Nachbarzeile oder der Attribute einer vermeintlichen Oberrolle.

## 3. Alle 21 Rollen aus D/K einzeln

„Eigen / kein Fremdkontext“ entspricht bei K dem expliziten Wert `false`.
Bei D ist die Fremdkontextzelle dieser sechs Rollen unmarkiert; Eigenzugriff wird bei
`vm`, `vb`, `uvb` und `assistent` zusätzlich in der Bezeichnung beschrieben.
„Fremd“ entspricht `true` in K beziehungsweise `X/x` in D.

| Nr. | Rollenname | Belegte Bedeutung | Kontext | Attribute K | Attribute D / Unterschied | Beleg |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `vm` | VM im eigenen Kontext; die Rollenbeschreibung führt das Kürzel nicht weiter aus. | Eigen | V | B; **D nennt hier keine Sperrvermerke**, K schon. | D:37; K:4–19 |
| 2 | `vb` | VB/VBA im eigenen Kontext. | Eigen | F | F | D:38; K:20–41 |
| 3 | `vertretung-voll` | Vollständige Vertretung. | Fremd | F | Leer in D. | D:39; K:42–63 |
| 4 | `vertretung-min` | Vertretung – Minimalset. | Fremd | F | Leer in D. | D:40; K:108–129 |
| 5 | `vertretung-plus` | Vertreter Plus, in der Quelle als „Vollständig“ bezeichnet. | Fremd | F | Leer in D. | D:41; K:64–85 |
| 6 | `vertretung-std` | Vertreter Standard. | Fremd | F | Leer in D. | D:42; K:86–107 |
| 7 | `vertretung-std-os` | Vertreter Standard ohne „Selektionen“ und ohne „Kampagnen“. | Fremd laut D | Fehlt in K. | Leer in D; zulässige Attribute damit nicht belegt. | D:43; A:3 nur TODO |
| 8 | `vertretung-lesen` | Vertreter lesen. | Fremd | F | Leer in D. | D:44; K:130–151 |
| 9 | `uvb` | Unternehmens-VB im eigenen Kontext. | Eigen | U | U | D:45; K:152–167 |
| 10 | `uvb-gesellschaft` | Unternehmens-VB im Kontext der VB-Gesellschaft. | Fremd | F | F | D:46; K:168–189 |
| 11 | `assistent` | Assistent – Eigenzugriff. | Eigen | E | E plus `sperrvermerke`; **D enthält diese Zuordnung, K nicht**. | D:47; K:190–203 |
| 12 | `assistenz-voll` | Vollständige Assistenz. | Fremd | F | F | D:48; K:204–225 |
| 13 | `assistenz-min` | Assistenz – Minimalset. | Fremd | F | Leer in D. | D:49; K:314–335 |
| 14 | `assistenz-plus` | Persönliche Assistenz Plus, in der Quelle als „Vollständig“ bezeichnet. | Fremd | F | Leer in D. | D:50; K:226–247 |
| 15 | `assistenz-std` | Persönliche Assistenz Standard. | Fremd | F | Leer in D. | D:51; K:248–269 |
| 16 | `assistenz-std-os` | Persönliche Assistenz Standard ohne „Selektionen“ und ohne „Kampagnen“. | Fremd laut D | Fehlt in K. | Leer in D; zulässige Attribute damit nicht belegt. | D:52; A:3 nur TODO |
| 17 | `assistenz-ausb` | Assistenz in Ausbildung. | Fremd | F | Leer in D. | D:53; K:270–291 |
| 18 | `assistenz-tel` | Assistenz – Telefonzentrale. | Fremd | F | Leer in D. | D:54; K:292–313 |
| 19 | `innendienst` | Innendienst; keine weitergehende Rollenbeschreibung in diesen beiden Quellen. | Kein Fremdkontext | I | I | D:55; K:344–356 |
| 20 | `service-account` | Service-Account; keine weitergehende Rollenbeschreibung in diesen beiden Quellen. | Kein Fremdkontext | S | S plus **Owner**; dessen Übernahme ist laut Versionshistorie zurückgestellt. | D:19,56; K:336–343 |
| 21 | `temporaere-idvb-vertretung` | VPD-Support-Beziehungsrolle: Vertretung eines VBs durch den Innendienst; laut D Übergang bis zum Einsatz einer neuen Rolle. | Fremd | F | F | D:57; K:357–377 |

**Bedeutungsgrenze:** „Minimalset“, „Standard“, „Plus“, „Vollständig“, „lesen“,
„Ausbildung“ und „Telefonzentrale“ sind hier belegte Rollenbezeichnungen.
Diese Quellen enthalten keine vollständigen Aktionslisten, die diese Rollen allgemein
gegeneinander abgrenzen.
Gleiche zulässige Attributmengen beweisen weder gleiche Berechtigungen noch Rollenhierarchien.
Die historischen Hinweise zur Weiterverwendung alter Voll-/Minimalrollen stehen in D:11,14;
sie begründen keine automatische Gleichsetzung mit Plus-/Standardrollen.
Die Historienzeile D:11 schreibt zudem `vertreter-voll/min`, die maßgebliche Rollentabelle
dagegen `vertretung-voll/min`; diese Historienformulierung zählt nicht als weitere Rolle.

## 4. Drei zusätzliche, nur in Abschluss-DPL belegte Rollen

Diese drei Namen vervollständigen die **24er-Vereinigung**.
Aus dem Namen allein werden weder ein fachlicher Titel noch ein Kontext oder zulässige
Attribute abgeleitet.

| Nr. | Rollenname | Tatsächliche Verwendung in A | Bedeutung / Kontext / zulässige Attribute |
| --- | --- | --- | --- |
| 22 | `assistenz-vip` | Aufrufen, Tätigen; QES-Regel mit `dvag-erlaubnisse = vb-qes`. | In D und K nicht definiert; alle drei Angaben ungeklärt. A:25,39,52. |
| 23 | `assistenz-absl` | Aufrufen, Tätigen; QES-Regel mit `dvag-erlaubnisse = vb-qes`. | In D und K nicht definiert; alle drei Angaben ungeklärt. A:28,42,55. |
| 24 | `vertretung-vip` | Aufrufen, Tätigen, VB-Unterschrift; QES-Regel mit `dvag-erlaubnisse = qes`. | In D und K nicht definiert; alle drei Angaben ungeklärt. A:29,43,56,65. |

Dass eine DPL-Regel ein Attribut verwendet, ersetzt keine fehlende Katalogzulassung.
Die vorhandene Recherche beschreibt die daraus folgende Mapping-/Validierungsgrenze;
dieses Inventar ergänzt dafür keine eigene Rollendefinition.

## 5. Attributübernahme: Leseschlüssel

D:63–69 definiert:

- **Ja:** immer vom Hauptnutzer in den Kontext übernehmen.
- **Eingeschränkt:** nur übernehmen, wenn beide Nutzer den Attributwert besitzen.
- **Quellunabhängig:** übernehmen, sobald Haupt- oder Kontextnutzer den Wert besitzt.
- **Nein:** bei `nutzer-kennung` ausdrücklich angegeben, D:92.

K hat nur das boolesche Feld `unconditional-inheritance`.
In den Tabellen bedeutet **Default true**, dass dieses Feld im JSON fehlt und der bereits
geprüfte Loader `true` als Default verwendet; **true** oder **false** sind explizit gesetzt.
Beleg: [RolesAndAttributesResourceLoader.parseAttributes:84–99](https://github.com/dvag/auth-policy-engine/blob/dc6425b2f988d492d49896e05d943da6ab3b8585/dpl-engine/src/main/kotlin/com/dvag/auth/dpl/engine/RolesAndAttributesResourceLoader.kt#L84-L99).
Das Boolean-Feld ist keine vollständige technische Darstellung aller fachlichen Übernahmefälle.
Die bereits belegte Trennung von fachlichem Übernahmevertrag und Gruppenbereitstellung
gilt weiterhin; hierzu erfolgt keine neue Laufzeitrecherche.

## 6. Alle 15 Attributeinträge einzeln

Die Optionslisten in Abschnitt 7 sind vollständig für den fixierten Katalog.
**Regex-Wertebereich** bedeutet ein Muster statt einer katalogisierten Einzelwertliste,
auch wenn ein Muster mathematisch nur endlich viele Zeichenfolgen zulässt.
**Keine Einschränkung angegeben** bedeutet lediglich: kein `value-options` und kein
`value-regex` in K; daraus folgt kein beliebiger fachlicher Einsatz.

| Nr. | Attribut | Belegte Bedeutung | Gruppenpräfix K/D | Werteart | Übernahme D / Feld K | Beleg |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `vb-kennung` | VB-Nummer, in deren Kontext der Nutzer agiert; bei persönlichen VB-Konten Nutzername, im Fremdkontext Kontextnutzer. | K nicht gesetzt; D `-`. | Keine Optionsliste oder Regex; fachlich kontextbezogene Kennung. | Ja / Default true | D:71–84; K:546–549 |
| 2 | `nutzer-kennung` | Kennung für die Anmeldung; entspricht dem Nutzernamen. | K nicht gesetzt; D `-`. | Keine Optionsliste oder Regex; fachlich Anmeldekennung. | Nein / false | D:86–97; K:514–518 |
| 3 | `vertriebsgesellschaft` | Vertriebsgesellschaft. | `vg` | Geschlossene Liste mit 4 Optionen. | Ja / Default true | D:99–115; K:380–390 |
| 4 | `strukturstufe` | Strukturstufe; D ergänzt numerische Zuordnungen zu den benannten Werten. | `sst` | Geschlossene Liste mit 11 Optionen. | Ja / Default true | D:117–140; K:391–408 |
| 5 | `praxisstufe` | Praxisstufe. | `pst` | Geschlossene Liste mit 7 Optionen. | Ja / Default true | D:142–161; K:409–422 |
| 6 | `direktion` | Direktion; zulässige Kennung durch Regex beschrieben. | `dir` | Regex `^[1-9][0-9]{2,3}$`: drei oder vier Ziffern, erste Ziffer ungleich null; keine Liste tatsächlicher Direktionen. | Ja / Default true | D:163–170; K:423–428 |
| 7 | `erlaubnisse` | Allgemeine gesetzliche Erlaubnisse; die Kategorie enthält auch den negativen GWG-Prüfbefund. | `erl` | Geschlossene Liste mit 10 Optionen: 5 Grundwerte und 5 ausdrücklich benannte `vb-*`-Werte. | Eingeschränkt, zusätzlich Sonderwerte für den vertretenen VB / false | D:172–195; K:429–446 |
| 8 | `dvag-erlaubnisse` | DVAG-spezifische Erlaubnisse, Schulungen und Qualifikationen. | `derl` | Geschlossene Liste mit 24 Optionen: 12 Grundwerte und 12 ausdrücklich benannte `vb-*`-Werte. | Eingeschränkt, zusätzlich Sonderwerte für den vertretenen VB / false | D:197–234; K:447–478 |
| 9 | `sperrvermerke` | Marker für Sperrungen von Produkten, Antragsstrecken oder anderem. | `sperr` | Geschlossene Liste mit 3 Optionen. | Quellunabhängig / true | D:236–251; K:535–545 |
| 10 | `offene-pilotgruppen` | Piloten, deren Teilnehmerkreis Vertretungen und Assistenzen implizit umfasst. | `opg` | Regex-Wertebereich `^pilot-[A-Za-z]{2,10}[0-9]{0,3}$`; D nennt zusätzlich Beispiele, keine abschließende Liste. | Ja / Default true | D:253–268; K:479–484 |
| 11 | `geschlossene-pilotgruppen` | Piloten, die sich auf explizit berechtigte Nutzer beschränken. | `gpg` | Regex-Wertebereich `^pilot-[A-Za-z]{2,10}[0-9]{0,3}$`; keine abschließende Optionsliste. | Eingeschränkt / false | D:270–283; K:485–491 |
| 12 | `sondererlaubnisse` | Besondere Rechte eines Anwenders in der DVAG, beispielsweise Support- und Auskunftsrechte. | `serl` | Geschlossene Liste mit 8 Optionen. | Eingeschränkt / false | D:285–305; K:519–534 |
| 13 | `lizenz` | Lizenzen des Nutzers; D nennt den Eintrag „Lizenzen“, K verwendet Singular. | `lz` | Geschlossene Liste mit 3 Optionen. | Ja / Default true | D:307–322; K:492–501 |
| 14 | `organisationseinheit` | Organisationseinheit des Nutzers: Bereich, Abteilung oder Gruppe. | `org` | Geschlossene Liste mit 4 Optionen. | Eingeschränkt / false | D:324–345; K:502–513 |
| 15 | **Owner** | Die drei Wertbeschreibungen benennen Zugehörigkeit zu DVAG, Generali oder Badenia; keine zusätzliche allgemeine Attributbeschreibung. | In D nicht angegeben; K-Eintrag fehlt. | D führt 3 Werte unter „Liste erlaubter Werte“ auf; keine technische Katalogvalidierung belegt. | In D nicht angegeben; in K nicht vorhanden. | D:19,56,347–355 |

**Owner ist ein zurückgestellter fachlicher Eintrag, kein aktives fünfzehntes Katalogattribut.**
D:19 hält ausdrücklich fest, dass seine Änderung wegen Klärungsbedarfs noch nicht in die
Modelldefinition übernommen wurde.
Eine Zugehörigkeit zu einem Unternehmen darf daher nicht als belegte Eigentümerschaft an
konkreten Abschlüssen oder Kundenakten umgedeutet werden.

## 7. Vollständige Optionen und offene Wertebereiche

Dieser Abschnitt macht das Inventar nachprüfbar.
Er begründet **keine Vorgabe, jede einzelne Wertoption im Vortrag zu erklären**.
Die Entscheidung „jeden Eintrag“ betrifft hier 24 Rollen und 15 Attributeinträge.
K enthält neun Optionslisten mit zusammen **74 attributbezogenen Optionsvorkommen**,
drei Regex-Wertebereiche und zwei Kennungsattribute ohne Options-/Regex-Einschränkung.

### Vertriebsgesellschaft: 4 Optionen

| Wert | Bedeutung |
| --- | --- |
| `dvag` | DVAG |
| `allf1` | Allfinanz |
| `allf2` | Allfinanz AG |
| `dvag-at` | DVAG Österreich |

D:112–115; K:384–388.

### Strukturstufe: 11 Optionen

| Wert | Bedeutung D | Numerische Zuordnung nur aus D |
| --- | --- | --- |
| `dl` | Direktionsleiter | 667 |
| `pd` | Partnerdirektion | 591 |
| `rd2` | Regionaldirektion 2 | 566 |
| `rd1` | Regionaldirektion 1 | 465 |
| `hgs` | Hauptgeschäftsstelle | 464 |
| `gs` | Geschäftsstelle | 363 |
| `rgs` | Regionalgeschäftsstelle | 272 |
| `al` | Agenturleiter | 161 |
| `alp` | Agenturleiter auf Probe | 149 |
| `vba` | VBA | 16, 13 |
| `vm` | Vertrauensmitarbeiter | 3, 2, 1, 0 |

D:130–140; K:395–406.
K beschreibt `rd2` und `rd1` jeweils nur als „Regionaldirektion“ und enthält die numerische
Zuordnung nicht.
Die Werte `vm`/`vba` dieses Attributs sind keine zusätzliche Definition von DPL-Rollen;
insbesondere gibt es in K keine eigene Rolle `vba`.

### Praxisstufe: 7 Optionen

`1`, `2`, `3`, `4`, `5`, `6`, `7`; Bedeutung jeweils „Praxisstufe n“.
D:155–161; K:413–420.
Eine weitergehende fachliche Erklärung der einzelnen Stufen enthalten diese Quellen nicht.

### Erlaubnisse: 10 Optionen

| Grundwert | Bedeutung | Separater Zusatzwert |
| --- | --- | --- |
| `gwg` | Prüfung nach GWG auf Geldwäsche negativ. | `vb-gwg` |
| `p34c` | Erlaubnis nach §34c vorhanden. | `vb-p34c` |
| `p34f` | Erlaubnis nach §34f vorhanden. | `vb-p34f` |
| `p34i` | Erlaubnis nach §34i vorhanden. | `vb-p34i` |
| `p34k` | Erlaubnis nach §34k vorhanden. | `vb-p34k` |

Jede Zelle der rechten Spalte ist eine eigene katalogisierte Option.
Ihre Katalogbeschreibung lautet sinngemäß „Nur vertretener VB hat den jeweiligen Befund
beziehungsweise die jeweilige Erlaubnis“; `vb-gwg` bezieht sich auf die negative Prüfung.
D:185–195; K:434–444.
D:190 verwendet in der Einleitung „Kontextnutzer“, während D:191–195 „VB(Hauptnutzer)“
nennt; für die Zusatzwerte ist K mit „Nur vertretener VB“ eindeutiger.
Eine allgemeine Präfixregel für beliebige weitere `vb-*`-Werte folgt daraus nicht.

### DVAG-Erlaubnisse: 24 Optionen

| Grundwert | Bedeutung | Separater Zusatzwert |
| --- | --- | --- |
| `dv` | DV-Schulung vorhanden. | `vb-dv` |
| `mifid-telefon` | MiFID Telefonberatung. | `vb-mifid-telefon` |
| `mifid-telefon-und-video` | MiFID Telefon- und Videoberatung. | `vb-mifid-telefon-und-video` |
| `dvag-hyp` | DVAG Hyp Check. | `vb-dvag-hyp` |
| `dv-finanzierung-plus` | DV Finanzierung Plus. | `vb-dv-finanzierung-plus` |
| `enpal` | Enpal. | `vb-enpal` |
| `portfolio-check` | Portfolio-Check. | `vb-portfolio-check` |
| `qes` | QES. | `vb-qes` |
| `sdm` | Schadensmanagement. | `vb-sdm` |
| `ghtl` | Generali Haustarif Leben. | `vb-ghtl` |
| `ghtk` | Generali Haustarif Kranken. | `vb-ghtk` |
| `ghts` | Generali Haustarif Sach. | `vb-ghts` |

Die rechte Spalte enthält zwölf eigene Optionen mit der Katalogbedeutung
„Nur vertretener VB hat …“ für den jeweiligen Grundwert.
D:210–234; K:452–476.
Weitergehende Voraussetzungen der einzelnen Schulungen, Qualifikationen oder Produkte
sind in diesen beiden Quellen nicht definiert.
Auch hier ist die Einleitung D:222 gegenüber den anschließenden Wertbeschreibungen
terminologisch uneindeutig; K beschreibt den vertretenen VB ausdrücklich.

### Sperrvermerke: 3 Optionen

| Wert | Bedeutung laut D/K |
| --- | --- |
| `inv` | 290 – Sperrung Investment |
| `bank` | 289 – Sperre Bank |
| `vers` | 248 – Sperre Versicherung |

D:249–251; K:540–543.
Keine `vb-inv`, `vb-bank` oder `vb-vers` in diesen beiden Listen.
Die vollständige Produkt-/Produktgeber-Zuordnung ist keine weitere Werteliste dieses Attributs.

### Pilotgruppen: zwei Regex-Wertebereiche, keine vollständigen Optionslisten

Beide Katalogattribute verwenden `^pilot-[A-Za-z]{2,10}[0-9]{0,3}$`:
`pilot-`, dann zwei bis zehn ASCII-Buchstaben und optional bis zu drei Ziffern.
D:260,277 zeigt das Muster mit Markdown-escapten eckigen Klammern;
für die technische Schreibweise ist der JSON-Regex in K maßgeblich.

- `offene-pilotgruppen`: D nennt `pilot-do` (Digitalisierungsoffensive), `pilot-vpd` (VPD) und das Muster `pilot-{pilotname}`. Das sind keine drei abschließend erlaubten Optionen. D:266–268; K:479–484.
- `geschlossene-pilotgruppen`: D nennt nur das Muster `pilot-{pilotname}` mit dem Profil `profil.ad.rrm.geschlossen.pilot.{Pilotname}`. D:283; K:485–491.

**Quellenwiderspruch:** Auch die offene Pilotgruppe verweist in D:268 auf
`profil.ad.rrm.geschlossen.pilot.{Pilotname}`.
K:481 nennt für offene Pilotgruppen dagegen `profil.ad.rrm.offen.pilot.sdm` als Beispiel.
Diese Stelle nicht als gesicherten offenen Profilpfad aus D übernehmen.

### Sondererlaubnisse: 8 Optionen

| Wert | Bedeutung aus K | Abweichende oder ergänzende Formulierung D |
| --- | --- | --- |
| `ad-impersonifizierung` | Darf in bestimmten Umgebungen einen VB impersonifizieren. | Gleichlautender Kern. |
| `bui-support` | Unterstützt VBs im Rahmen der Aufgaben von B&I. | Gleichlautender Kern. |
| `vdl-support` | Unterstützt VBs im Rahmen der Aufgaben von VdL. | Gleichlautender Kern. |
| `vvs-support` | Unterstützt VBs im Rahmen der Aufgaben der VVS. | Gleichlautender Kern. |
| `kd-support` | Unterstützt VBs im Rahmen der Aufgaben des Generali-KD. | Gleichlautender Kern. |
| `kunden-suche` | Aktensuche ohne Bestandseinsicht und Selektionen. | Kunden- und Vertragssuche über alle Mandanten. |
| `kunden-vertrag-auskunft` | Kunden- und Vertragsauskunft mit Bestandseinsicht. | Umfangreiche Auskunft mit Bestandseinsicht über alle Mandanten. |
| `kunden-vertrag-auskunft-aktionen` | Kunden- und Vertragsauskunft mit Bestandseinsicht, plus Vertragsaktionen (BDL, VDL). | Umfangreiche Auskunft mit Bestandseinsicht über alle Mandanten sowie Berechtigung für Vertragsaktionen. |

D:298–305; K:524–532.
Die unterschiedlichen Beschreibungen sind keine Grundlage, die genaue Reichweite oder
Mandantengrenze selbst festzulegen.

### Lizenz: 3 Optionen

`basis` = DVAG Basis; `premium` = DVAG Premium; `vb365` = Microsoft VB365.
D:320–322; K:496–500.

### Organisationseinheit: 4 Optionen

| Wert | Bedeutung |
| --- | --- |
| `kbv` | Gruppe Bestandsverwaltung/Zusatzleistungen |
| `datenschutz` | Datenschutzbeauftragte |
| `vvs` | VVS-Support |
| `orgab` | Organisationsbetreuer |

D:341–344; K:507–512.
D:335 beschreibt für Test und QS direkte Organisationszugehörigkeiten durch den
IAM-Baustein statt eigener Test-/QS-Rollen; daraus entstehen hier keine zusätzlichen Rollen.

### Owner: 3 dokumentierte Werte, kein Katalogeintrag

`dvag` = Zugehörig zur DVAG; `gen` = Zugehörig zur Generali; `bad` = Zugehörig zur Badenia.
D:347–355 enthält diese vollständige dokumentierte Liste.
Präfix, Übernahmemodus, technischer Attributname und technische Zulassung bleiben unbelegt.

### Direktion und Kennungen: keine aufzuzählenden Optionslisten

- `direktion`: Regex-Wertebereich wie in Abschnitt 6, kein Inventar existierender Direktionen.
- `vb-kennung`: keine Options-/Regex-Liste; fachliche Bedeutung ist der handelnde VB-Kontext.
- `nutzer-kennung`: keine Options-/Regex-Liste; fachliche Bedeutung ist die Anmeldekennung.

Es werden hierfür keine konkreten Nutzerkennungen benötigt oder aus früheren Sessions übernommen.

## 8. Stoffumfang und verbleibende Lücken

Die vollständige Vereinigung ergibt **39 zu benennende Einträge**:

- 19 in D und K definierte Rollen, einzeln in Abschnitt 3;
- zwei zusätzliche STD-OS-Rollen nur aus D, ebenfalls einzeln in Abschnitt 3;
- drei nur in Abschluss-DPL belegte und fachlich ungeklärte Rollennamen, Abschnitt 4;
- 14 Katalogattribute plus den zurückgestellten fachlichen Eintrag Owner, Abschnitt 6.

Die zentralen offenen Punkte sind begrenzt und ausdrücklich markiert:

1. Rollenbeschreibungen liefern nicht überall mehr als den fachlichen Titel; allgemeine Aktionsmatrizen fehlen.
2. Leere Attributzellen in D dürfen nicht stillschweigend fortgeschrieben werden; für STD-OS fehlen auch in K die Zuordnungen.
3. `vm` und `assistent` widersprechen sich zwischen D und K hinsichtlich Sperrvermerken.
4. Owner ist dokumentiert, aber zurückgestellt; Präfix und Übernahmemodus sind offen.
5. VIP-/ABSL-Rollen sind ohne fachliche Definition, Kontextkennzeichnung und Attributzulassung.
6. Pilotprofilpfad und einzelne Sondererlaubnisbeschreibungen weichen zwischen D und K ab.

Diese Lücken ändern die Vollständigkeit der Namensinventur nicht;
sie begrenzen lediglich, wie weit einzelne Einträge sachlich erklärt werden können.

**Zeitbezug ohne didaktische Festlegung:** 40 Minuten Teil 1 entsprechen rechnerisch etwa
61,5 Sekunden je Eintrag, falls man die gesamte Zeit ausschließlich auf diese 39 Einträge
verteilen würde.
Modellgrundlagen, Permissions/Policies, Beispiele und Auth-Lib-Nutzung sind darin noch nicht enthalten.
Die Nutzervorgaben 40 Minuten Teil 1 + 20 Minuten Teil 2 + 20 Minuten Fragen ergeben
80 Minuten; im bisherigen 90-Minuten-Rahmen sind damit rechnerisch zehn Minuten noch
keinem dieser drei Blöcke zugeordnet.
Das Inventar entscheidet weder diese Verwendung noch die Dauer einzelner Einträge oder
die Auswahl der im Vortrag vertieften Wertoptionen.
