# Berechtigungsmodell: Begriffe, Regeln und belegter Umsetzungsstand

Stand: 12.10.2026.
Recherche für [Berechtigungsmodell: Begriffe, Rollen und Attribute belastbar erklären](../issues/01-berechtigungsmodell.md).
Grundlage sind gelesener Quelltext, versionierte Kataloge, die Nutzerdefinition Version 20
und gezielt ausgewertete Gesprächsnachrichten aus der read-only geöffneten Session-Datenbank.
Es wurden keine Tests ausgeführt, keine JARs untersucht und keine produktiven Tokens geprüft.

## Ergebnis in Kürze

**Berechtigungsrollen und Attribute beschreiben die Eingabe; DPL-Policies formulieren Regeln;
die Auth-Lib stellt deren erlaubte Ergebnisse als Authorities bereit.**
Die Anwendung verbindet diese Funktionsberechtigung mit dem Zugriff auf konkrete Objekte
und weiteren fachlichen Voraussetzungen. [A1][E1][B2][B3]

**Drei Stände müssen im Talk sichtbar auseinandergehalten werden:**

1. **Fachliche Definition / Ziel:** Version 20 beschreibt unter anderem quellunabhängige Sperren und STD-OS-Rollen. [D1]
2. **Zentraler Quellstand:** Katalog `1.10.0` enthält `vb-qes` und Sperrvermerke, aber keine STD-OS-/VIP-/ABSL-Rollen. [K2]
3. **Abschluss-Integrationscode:** Die eigene DPL enthält bereits die neueren Abschlussregeln; die deklarierte Policy-Abhängigkeit liefert laut Release-Quellen noch Katalog `1.6.0` ohne `vb-qes` und Sperrvermerke. [B1][P1][K1]

Ein Branch, ein veröffentlichter Katalog oder ein Environment-Deskriptor belegt für sich
keinen Rollout dieser Kombination und keine tatsächlich ausgestellten Gruppen.

## 1. Untersuchter Stand

| Quelle | Fixierter Stand / Bedeutung |
| --- | --- |
| Abschluss-Integration | `wt-abschluss/WEBVP-36688-use-auth-lib`, Branch `stack/WEBVP-36688-03-security-problems`, Commit `d78b01b3fce844635b610f99ae1982ccf8f68b94`; gelesene Arbeitskopie sauber |
| Policy-Portierung | `wt-auth-policies/WEBVP-40184-policies`, Branch `feat/WEBVP-40184-vertragsabschluss-policies`, Commit `b9dda75a2e5ed82f7fe6140812fd250ef2ed43c8`; Abschluss-DPL identisch zur Integration |
| Zentraler Remote-Stand | `auth-policies/main` beim eigenen Lesezugriff: `cc52d81d2cc82871bf8fa1dbc64ee09953b99404` |
| Zentraler Katalog | JSON-Blob `f6805053686e1591a60076c76f1a0d6db6dd4e6b`, identisch zur Portierungs-Arbeitskopie und `roles-attributes_1.10.0` bei `2717052cfd7149a8bd962c84d93603b20ec0b8e7` |
| Älterer lokaler Policy-Checkout | `auth-policies`, Branch `feat/WEBVP-36688-vertragsabschluss-policies`, `9b6f81a9a332eec8b55cc4e2b35d960fe902a5e9`; Abschluss-DPL lokal verändert, daher kein Beleg für aktuellen zentralen Stand |
| Auth-Lib | Abschluss deklariert `2.0.1`; Release-Commit `96a41ae1d3aadf8f40a6a52e57925484eabc4f95`; relevante gelesene Dateien identisch zum lokalen `develop` bei `4ebda6b49a9566d33fb2b08d015c23a830536f57` |
| Policy Engine | Auth-Lib `2.0.1` deklariert Engine `2.0.1`; Release-Commit `dc6425b2f988d492d49896e05d943da6ab3b8585`; Quelltext lesend über GitHub geprüft |
| Sperrvermerk-Planung | `wt-abschluss/WEBVP-39658-sperrvermerk-policies`, Branch `feat/WEBVP-39658-sperrvermerk-policies`, `feb89be29e8f09922a847e5f0eaf39ee4203ce6d`; lokale Planungsdateien, kein Implementierungsbeleg |
| Fachliche Definition | Nutzerdatei `~/Downloads/Definition und Mapping der fachlichen Rollen & Attribute.md`, Version 20; Versionstabelle enthält kein Datum und keinen bestätigten Übernahmestand |

Die ältere Sperrvermerk-Recherche referenziert Remote-`main` bei `b795d71a…`.
Der inzwischen weitergelaufene Remote-Commit hat weiterhin denselben Katalog-Blob.
Neu gezählt: `1.6.0` hat **19 Rollen / 13 Attribute**, `1.10.0` **19 Rollen / 14 Attribute**.
Die Wissensnotiz mit „12 Rollen / 13 Attribute“ ist hierfür veraltet. [K1][K2][N1]

## 2. Begriffsklärung für Teil 1

Diese Arbeitsbegriffe beschreiben die Quellen; sie ersetzen kein gemeinsam beschlossenes Glossar.

| Begriff | Belastbare Erklärung | Wichtige Abgrenzung |
| --- | --- | --- |
| Berechtigung / Permission | Allgemein die Erlaubnis für eine Aktion; im bisherigen Abschluss auch der konkrete technische Enum `Permission`. | Der alte Enum bündelte unterschiedliche Prüfanlässe und war kein Rollen-/Attributkatalog. `VB_ZUGRIFF` kombinierte Grundberechtigung und optional Objektzugriff. [H1] |
| Policy | Benannte DPL-Regel, deren passende Rollen-/Attributkombination einen erlaubten Policy-Namen ergibt. | Regeldefinition und positives Ergebnis unterscheiden: „Policy definiert“ heißt nicht „für diese Anmeldung erlaubt“. [E1][A1] |
| Berechtigungsrolle | Fachliche Funktion der Anmeldung im Eigen- oder Fremdkontext, etwa `vb`, `assistenz-std` oder `innendienst`. | Kein automatischer Zugriff auf alle Objekte; auch keine Gleichsetzung mit der Produkt-/Antragspartnerrolle im Abschluss. [K2][B3][B5] |
| Attribut | Benannte Eigenschaft mit einer Menge von Werten, etwa `dvag-erlaubnisse={qes}`. | Ein Attributwert ist noch keine erlaubte Aktion; erst die Policy verknüpft ihn mit einer Rolle. [A1][E1][E2] |
| Gesetzliche Erlaubnisse | Katalogattribut `erlaubnisse`: unter anderem `p34f`, `p34i`, `p34k`, außerdem `gwg`. | Der Katalog bezeichnet die Kategorie so; sie ist nicht synonym mit allen technischen „Permissions“. [K2:430–445] |
| DVAG-Erlaubnisse | `dvag-erlaubnisse`: DVAG-spezifische Erlaubnisse, Schulungen und Qualifikationen, etwa `qes`. | Die Werte sind Eingabefakten für Policies, keine eigenständigen Rollen. [K2:448–477] |
| Sperrvermerke | Eigenes Attribut mit Markern für Sperrungen: `inv`, `bank`, `vers`. | Kein globales Verbot durch bloßes Vorhandensein; die fachlich zuständige Policy und Anwendung müssen den Marker berücksichtigen. [K2:535–545][E1] |
| Gruppe | Im untersuchten Mapping eine aus `groups` gelesene Zeichenfolge, beispielsweise `derl-qes`. | Transportdarstellung eines Attributwerts; nicht die DPL-Schreibweise und keine Policy-Zuweisung. [A1:125–184] |
| Authority | Technisches Ergebnis für Berechtigungsprüfungen, beispielsweise `POLICY_app-api-vp-digital-vertragsabschluss.abschluss.taetigen`. | Auth-Lib kennt getrennte Präfixe `ROLE_`, `POLICY_`, `SCOPE_`; kein eigener Typ `PERMISSION_`. [A2:99–122] |
| Objektzugriff | Prüfung, ob die konkrete Abschluss-ID zur Anmeldung beziehungsweise zum zulässigen VB-, Kunden- oder SMS-Kontext gehört. | Die hier eingesetzte DPL-Auswertung erhält weder Abschluss-ID noch Datenbankobjekt. [E1:13–21][B3] |

**„Permissions vs. Policies“ sollte deshalb nicht als pauschaler Ersatz eines Systems durch
ein anderes erklärt werden.**
Belegt ist die Ablösung des alten Abschluss-Dispatchers durch explizite Policy- und
Objektzugriffsfunktionen; die fachliche Objektprüfung bleibt bestehen. [H1][B2]
Client-Rollen sind noch einmal etwas anderes:
`ClientRolesProcessorImpl.process` liest `resource_access` und erzeugt `ROLE_<client>:<rolle>`;
`PolicyProcessorImpl` leitet Policies aus Realm-Rollen und Attributen ab. [A3][A1]

Das Abschluss-Glossar verwendet „Rolle“ bereits für die fachliche Funktion eines Antragspartners
in einem Produkt; im Talk ist **Berechtigungsrolle** die eindeutige Bezeichnung für DPL-Rollen. [B5:39–41]

## 3. Wie eine Policy für eine Anmeldung entsteht

Der Quellpfad in Auth-Lib `2.0.1` ist konkret nachvollziehbar: [A1]

1. `getRoles` schneidet Realm-Rollen mit den Rollen des geladenen Katalogs.
2. `mapGroupsToAttributes` zerlegt jede gelieferte Gruppe am ersten `-` und sammelt ihre Werte.
3. `getAttribute` ordnet über `group-prefix` zu und akzeptiert nur passende Optionen beziehungsweise Regex-Werte.
4. `enrichAttributesWithIdentifiers` ergänzt `vb-kennung` und `nutzer-kennung` aus Claims.
5. `getAllowedPolicies(roles, attributes)` wertet die DPL-Regeln aus.
6. `process` ergänzt die erlaubten Namen mit `POLICY_` in den Authorities.

Eine Anmeldung „bekommt eine Policy“ hier also durch Auswertung, nicht durch eine in diesem
Code sichtbare direkte Zuordnung eines Policy-Namens zum Nutzerkonto.
Unbekannte Rollen und nicht katalogisierte Gruppenwerte können vor der Auswertung entfallen. [A1:103–184]

### Rolle und Attribut sind fachlich zugeordnet, technisch getrennte Eingabemengen

`allowed-attributes` legt fest, welche Attribute eine DPL-Regel für eine Rolle verwenden darf.
Der Validator prüft das ausdrücklich. [E3:140–183]
Beispiele aus dem aktuellen Katalog:

- `vb` darf unter anderem `dvag-erlaubnisse`, `lizenz`, Pilotgruppen und `sperrvermerke` verwenden. [K2:20–41]
- `vm` darf Direktion, Struktur-/Praxisstufe, Vertriebsgesellschaft, VB-Kennung und Sperrvermerke verwenden, aber keine DVAG-Erlaubnisse. [K2:4–19]
- `innendienst` darf Organisationseinheit, DVAG-Erlaubnisse und Sondererlaubnisse verwenden, aber keine Sperrvermerke. [K2:344–356]
- `service-account` hat nur `nutzer-kennung`; `assistent` im Eigenkontext nur Erlaubnisse, DVAG-Erlaubnisse und Lizenz. [K2:190–203,336–343]

Zur Laufzeit übergibt Auth-Lib **eine Rollenmenge und eine gemeinsame Attributmap**.
Es gibt in diesem Aufruf keine separate Attributmap je Rolle und keine getrennten Eingaben
für Haupt- und Kontextnutzer. [A1:53–67][E1:45–51]
Der normale Authorization-Service erzeugt Engine und Modellservice getrennt;
er ruft den fachlichen DPL-Validator dabei nicht auf. [E4:54–62,87–105]
„Gegen den Katalog gültig“ und „zur Laufzeit ausgewertet“ sind deshalb unterschiedliche Aussagen.

### Gruppierung ist keine automatische Vererbung

- **Mehrere Regeln einer Policy:** ODER; eine passende Regel genügt. [E1:13–21]
- **Mehrere Rollen einer Regel:** ODER; mindestens eine muss in der Eingabemenge vorkommen. [E1:45–51]
- **Mehrere Bedingungen:** explizit durch `AND`/`OR`; `()` ist immer wahr. [E2:37–62]
- **Mehrere Policy-Namen:** unabhängig ausgewertete Flags; der Namensraum bildet keine Berechtigungshierarchie. [E1:13–21]
- **Rollentags / `foreign-context`:** geladene Metadaten; der gezeigte Laufzeit-Matcher prüft Rollenname und Bedingung, keine Tag- oder Rollenhierarchie. [E5:73–81][E1:45–51]

So impliziert `abschluss.taetigen` nicht technisch automatisch `abschluss.aufrufen`.
Im Abschluss sind ihre Rollenlisten weitgehend gleich; das ist Inhalt der konkreten DPL. [B1:21–46]
Die Kontext-Policy `kontext.aussendienst` ist ebenfalls keine Abschlussberechtigung:
Sie enthält etwa `vm` und `assistenz-min`, die in Aufrufen/Tätigen fehlen. [B1:4–46]

## 4. Kontext und Attributübernahme

### Identität und Handlungskontext

`nutzer-kennung` entspricht dem angemeldeten Nutzernamen.
`vb-kennung` bezeichnet fachlich die VB-Nummer, in deren Kontext gehandelt wird. [D1:71–97]
Technisch liest `getVbKennung` zuerst `context.preferred_username`, dann den Legacy-Claim
`context_preferred_username`, dann `preferred_username`. [A4:166–191]
Die Bildung von `contextUser` hat einen eigenen Pfad mit dem angemeldeten Nutzer als Fallback;
die beiden Mechanismen sollte man nicht als identisch erklären. [A4:126–132]

Die bestehenden Abschluss-Funktionspolicies vergleichen diese Kennungen nicht. [B1]
Ihr Ergebnis ändert sich bei unveränderten Rollen und relevanten Attributen nicht allein
durch einen anderen Kontextnamen.
Der Objektzugriff kann sich trotzdem ändern: `vbAuth` prüft `contextUsername`, gegebenenfalls
den handelnden Vertreter und die Datenbankzuordnung. [B3:56–80]

### Fachliches Ziel der Übernahme, Version 20

| Kennzeichnung | Definition in der Nutzerquelle | Beispiele |
| --- | --- | --- |
| `ja` | Immer vom Hauptnutzer in den Kontext übernehmen. | Vertriebsgesellschaft, Direktion, Lizenz, offene Pilotgruppen. |
| `eingeschränkt` | Nur übernehmen, wenn beide Nutzer den Wert besitzen. | Gesetzliche Erlaubnisse, DVAG-Erlaubnisse, geschlossene Pilotgruppen. |
| `quellunabhängig` | Übernehmen, sobald Haupt- oder Kontextnutzer den Wert besitzt. | Sperrvermerke. |

Quelle: [D1:63–69,99–105,163–178,197–203,236–277,307–313].
Die Dokumentation verwendet daneben teilweise missverständliche Formulierungen zu
„Hauptnutzer“ und „Kontextnutzer“ bei den Zusatzwerten.
Für konkrete Beispiele ist die eindeutige Katalogbeschreibung **„Nur vertretener VB hat …“**
belastbarer als eine selbst abgeleitete Zuordnung dieser beiden Wörter. [D1:190–195,222–234][K2:440–476]

Der technische Katalog besitzt hierfür nur `unconditional-inheritance: Boolean`,
mit Default `true` beim Laden. [E5:84–99]
Dieses Feld allein kodiert nicht die drei fachlichen Fälle vollständig.
**Auth-Lib `PolicyProcessorImpl` führt selbst keine Übernahme oder Vereinigung zweier
Nutzergruppenmengen durch.**
Sie verarbeitet die eine gelieferte `groups`-Menge; die fachliche Zusammenführung muss für
diesen Integrationspfad bereits vorgelagert erfüllt sein. [A1:125–184]
Ihre tatsächliche Umsetzung beim Aussteller wurde hier nicht nachgewiesen.

### Weitere Attribute: eine überschaubare Landkarte

| Kategorie | Attribute und Gruppendarstellung im Katalog `1.10.0` |
| --- | --- |
| Vertriebszuordnung | `vertriebsgesellschaft` → `vg-*`, `direktion` → `dir-*` |
| Entwicklungs-/Strukturmerkmale | `strukturstufe` → `sst-*`, `praxisstufe` → `pst-*` |
| Befähigungen | `erlaubnisse` → `erl-*`, `dvag-erlaubnisse` → `derl-*` |
| Einschränkungen | `sperrvermerke` → `sperr-*` |
| Teilnahme / Ausstattung | `offene-pilotgruppen` → `opg-*`, `geschlossene-pilotgruppen` → `gpg-*`, `lizenz` → `lz-*` |
| Innendienstmerkmale | `organisationseinheit` → `org-*`, `sondererlaubnisse` → `serl-*` |
| Identifikatoren | `nutzer-kennung`, `vb-kennung`; gesonderte Ableitung aus Claims |

Quellen: [K2:379–549][A1:82–90].
Die Liste beschreibt verfügbare Attribute; welche Rolle sie verwenden darf, steht separat
in `allowed-attributes`.

## 5. Drei reale Beispiele mit klarer Aussagegrenze

### A. Eine Rolle kann mehrere, aber nicht alle Aktionen erlauben

Aus der Abschluss-DPL am Integrationsstand: [B1:21–71]

| Einzelne Berechtigungsrolle | Aufrufen | Tätigen | QES-Schulungs-Policy bei passendem Attribut | VB-Unterschrift | Service-Account-Zugriff |
| --- | --- | --- | --- | --- | --- |
| `vb`, `vertretung-voll/plus/std`, `innendienst` | ja | ja | `qes` | ja | nein |
| `assistenz-voll/plus/std` | ja | ja | `vb-qes` | nein | nein |
| `temporaere-idvb-vertretung` | ja | nein | `vb-qes` | nein | nein |
| `service-account` | nein | nein | nein | nein | ja |

Dies ist eine **DPL-Matrix**, keine Zusage über ausgestellte Gruppen oder Endpunktzugriff.
Die QES-Spalte ist ohne den angegebenen Wert jeweils falsch.
Die im DPL zusätzlich genannten VIP-/ABSL-Rollen fehlen im Katalog und sind hier bewusst
nicht als wirksam unterstützte Rollen aufgeführt. [K1][K2][A1:103–105]

Die Tabelle erklärt die Rollenäquivalenz-Session korrekt:
Rollen können für diese fünf Policy-Ergebnisse gleich reagieren, ohne fachlich identisch
zu sein oder dieselben konkreten Abschlüsse sehen zu dürfen.
Insbesondere **QES-Schulungs-Policy impliziert nicht Tätigen**: temporäre IDVB-Vertretung
ist das direkte Gegenbeispiel. [B1:32,35–60][S1]

### B. `qes` und `vb-qes` sind verschiedene Werte

Realer Ausschnitt aus `abschluss-mit-qes-schulung.taetigen`: [B1:48–60]

```dpl
vb (dvag-erlaubnisse = qes)
assistenz-std (dvag-erlaubnisse = vb-qes)
```

Das ist ein Regelausschnitt, keine vollständige eigenständige DPL-Datei.
`derl-qes` wird zu `dvag-erlaubnisse={qes}`.
`derl-vb-qes` wird nur mit passendem Katalog zu `{vb-qes}`; das erste `-` trennt Präfix
und Wert, weitere Bindestriche bleiben Teil des Werts. [A1:125–184]
`vb-qes` bedeutet laut neuem Katalog: **Nur der vertretene VB hat QES**. [K2:472]
Es gibt keinen generischen `vb-`-Vererbungsoperator und keine automatische Umwandlung
von `qes` in `vb-qes` im Mapper.

**Vorhandener Stand:** Katalog `1.6.0` kennt nur `qes`.
Mit ihm entfällt `derl-vb-qes` vor der Auswertung, und die genannte Assistenzregel trifft
nicht zu; der fehlende Wert allein verursacht in diesem Laufzeitpfad keinen Startfehler. [K1:430–444][A1][E4]
Die separate Katalogvalidierung würde den Vergleich als `INVALID_ATTRIBUTE_VALUE`
beanstanden. [E3:173–183,228–239]
Damit ist die Aussage der VB-QES-Session für ihre damalige Baseline bestätigt,
aber kein allgemeines Versprechen „ungültige DPL kann nie zum Startfehler führen“. [S2]

**Zentral vorhanden:** `1.10.0` kennt `vb-qes` bereits.
„VB-QES fehlt noch im zentralen Katalog“ ist am Recherchetag daher falsch;
es fehlt im deklarierten Abschluss-Katalogstand. [K2:472][P1]

**Offene fachliche Anschlussfrage:** Die aktuelle DPL akzeptiert für Assistenz ausschließlich
`vb-qes`, nicht `qes`; der Anwendungstest beschreibt genau diese Unterscheidung. [B6:18–44]
Ob dies für alle realen Gruppenbereitstellungen, insbesondere wenn beide Personen die
Qualifikation haben, fachlich gewollt ist, lässt sich aus diesen Quellen nicht zusätzlich ableiten.
Diese Recherche ändert die Regel nicht und entscheidet den Fall nicht.

### C. Sperrvermerk und Erlaubnis-Policy

**Fachliches Ziel:** Sperrvermerke werden quellunabhängig zusammengeführt;
die gültigen Werte sind `inv`, `bank`, `vers`. [D1:63–69,236–251]
**Aktuelle Planung:** je Bereich eine Erlaubnis-Policy mit `NONE-OF`;
fehlt die für das Produkt erforderliche Policy, wird die Aktion abgelehnt. [S3][L1:25–29]

Die belegten Bedingungen lauten daher:

```dpl
sperrvermerke NONE-OF [inv]
sperrvermerke NONE-OF [bank]
sperrvermerke NONE-OF [vers]
```

Das sind Bedingungsausschnitte der Planung, keine bereits ausgelieferte Abschluss-DPL.
`vb-inv`, `vb-bank` und `vb-vers` sind weder in Version 20 noch im aktuellen Katalog
definiert; die frühere Skizze `[inv, vb-inv]` ist damit überholt. [D1][K2:535–545][S3]
Ein hypothetisches `sperr-vb-inv` würde nicht zu `inv` normalisiert, sondern als unbekannter
Wert verworfen. [A1:125–184]

**Entscheidende Integrationsgrenze:** Bei fehlendem Attribut verwendet die Engine die leere
Menge; `NONE-OF [inv]` ist dann wahr. [E2:18–26]
Nur die neue DPL einzuführen, während Katalog `1.6.0` keine Sperrwerte an die Engine
durchreichen kann, würde bei passender Rolle trotz einer gelieferten Gruppe `sperr-inv` erlauben.
Modell, Gruppenbereitstellung und Policy müssen zusammenpassen. [K1][A1][E2]

Eine **fehlende Erlaubnis-Policy** beweist umgekehrt keinen Sperrvermerk:
Auch eine fehlende Rolle oder eine nicht geladene Policy kann das Ergebnis erklären. [E1][S4]
Für welches Produkt eine Bereichserlaubnis benötigt wird, bleibt eine Zuordnung der Anwendung;
die Rollen-/Attributdefinition enthält keinen Produktgeber-Objektbestand. [L1:26–27,42–45]

## 6. Policy und konkreter Objektzugriff

Die am Ende der PermissionEvaluator-Session bestätigte Trennung ist im Integrationscode vorhanden:

```text
hasPolicy(…)                 → passende Funktionsberechtigung?
hasAccessToAbschluss(id)      → Zugriff auf diesen konkreten Abschluss?
weitere fachliche Prüfungen  → Aktion im aktuellen Zustand zulässig?
```

`AbschlussSecurityExpressions.hasPolicy` prüft die Authority;
`hasAccessToAbschluss` ruft die eigene Zugriffskontrolle auf. [B2:45–55]
`AccessAuthorizationServiceV2` unterscheidet VB-, Kunden- und SMS-Zugänge und prüft deren
konkrete Zuordnung im Datenbestand. [B3:26–80]
Für gemischte Zugangswege darf deshalb nicht pauschal eine Außendienst-Policy vor jede
Objektprüfung gesetzt werden; die eigene Anwendungskonfiguration aktiviert den PolicyProcessor
hier für den ZOB-Zugang, nicht für die Kunden-/SMS-Konfigurationen. [B4:41–63]

Die alten Vorschläge `hasAuthority + hasPermission` waren Zwischenstände der Session.
Der Nutzer bestätigte später ausdrücklich `hasPolicy + hasAccessToAbschluss` beziehungsweise
`hasAccessToAntragskopie`. [S5]
Ein erfolgreiches Policy-Ergebnis ersetzt weder Eigentums-/Vertreterzuordnung noch
produktbezogene Zustandsprüfungen.

## 7. Widersprüche und offene Faktenlücken

| Befund | Konsequenz für den Talk |
| --- | --- |
| Neuer zentraler Katalog gegenüber alter Abschluss-Abhängigkeit. | Bei QES/Sperren immer Modellversion nennen; „zentral vorhanden“ nicht als „im Abschluss wirksam“ ausgeben. [K1][K2][P1] |
| Zentrale Abschluss-DPL auf Remote-`main` enthält erst drei Policies und andere QES-Regeln; der Portierungsbranch enthält die sechs Regeln der Integration. | Die Beispiele ausdrücklich als Integrations-/Portierungsstand kennzeichnen. [P2][B1][P3] |
| VIP-/ABSL-Rollen stehen in Abschluss-DPL, fehlen aber im Katalog. | Textuelle Regeln nicht als unterstützte Tokenrollen darstellen; der Mapper filtert die Namen. [B1][K2][A1] |
| STD-OS-Rollen stehen in Definition Version 20, fehlen in aktuellem Katalog und Integrations-DPL. | Fachliches Ziel, mit TODO im Code; kein belegter Rollouttermin. [D1:6,43,52][K2][B1:3] |
| Definition Version 20 erlaubt bei `assistent` Sperrvermerke; aktueller JSON-Katalog erlaubt sie dort nicht. | Zusätzlicher Dokument-/Implementierungsunterschied; für eine neue `assistent`-Regel nicht stillschweigend übergehen. [D1:47][K2:190–203] |
| Innendienst darf heute Aufrufen/Tätigen, aber im Katalog keine Sperrvermerke verwenden. | Seine Behandlung in den neuen Erlaubnis-Policies bleibt eine offene Nutzer-/Fachentscheidung; eine unbedingte Ausnahme ist erst Empfehlung. [B1][K2:344–356][S3:790] |
| Boolesche Vererbungsmetadaten gegenüber drei fachlichen Übernahmefällen. | Keine Aussage „Auth-Lib vereinigt die Sperren“; vorgelagerten Vertrag und tatsächliche Gruppenbereitstellung getrennt behandeln. [D1][A1][E5] |
| Neue Kataloge können zusammen mit gleichnamiger zentraler Abschluss-DPL ausgeliefert werden. | Eine Modellanhebung allein beweist nicht die wirksame DPL; File-Provider überschreibt gleiche Dateinamen nach Aufzählungsreihenfolge. [P4][E6:122–135] |
| Direkter DPL-Test verwendet Rollen/Attribute ohne Auth-Lib-Mapping. | Positive `vb-qes`-Tests belegen die Anwendungsregel, nicht die Erreichbarkeit mit dem deklarierten Katalog. [B6:41–45] |
| Vorhandener Katalogvalidierungstest schneidet nur die Kontext-Policy aus. | Er belegt keine vollständige Kataloggültigkeit aller sechs Abschluss-Policies. [B7:60–66] |

Nicht belegt sind die tatsächlich geladenen Ressourcen einer laufenden Umgebung,
der Aussteller-Rollout für `vb-qes`/Sperrvermerke, eine vollständige Erklärung jeder
Policy-Ablehnung sowie die noch offenen fachlichen Sperrvermerk-Ausnahmen.
Diese Lücken verhindern die Begriffserklärung nicht, müssen aber bei Implementierungs-
oder Rolloutbehauptungen sichtbar bleiben.

## 8. Ausgewertete Sessions und spätere Korrekturen

Quelle ist jeweils `session_message`, verbunden über `session_id`, in
`~/.local/share/opencode/opencode.db`, lesend geöffnet.
Die `seq`-Angaben identifizieren die tatsächlich gelesenen Gesprächsnachrichten;
Session-Aussagen dienen als Entscheidungsbeleg, Quellcode als Implementierungsbeleg.

- **[S1] Rollenäquivalenz:** `ses_f08a1a3afffe1NGb2xj14xPh3p`, 01.10.2026, `seq 0,11`.
  Fünf-Flag-Matrix, `Q` impliziert nicht `T`, Kataloglücken und unabhängiger Objektzugriff.
  Die damalige Aussage zum standardmäßig aktiven ConfigMap-Pfad ist durch `application.yml:449`
  der heutigen Baseline überholt: dort steht `false`. [B4][P1]
- **[S2] VB-QES:** `ses_eefb966dfffeWfftJoTa0twDo9`, 06.10.2026, `seq 4,175`.
  Fehlender Katalogwert wird herausgefiltert; Laufzeit-Auswertung und separate Validierung unterscheiden.
  Der historische Testreport wurde nicht als aktueller Nachweis übernommen.
- **[S3] Sperrvermerke:** `ses_ed129a313ffeXPbAKnnPm9A4zZ`, 12.10.2026,
  insbesondere `seq 279,290,291,364,563,575,706,790`.
  `290`: ausdrückliche Nutzerkorrektur zu `NONE-OF` und invertierter Prüfung.
  `364/706`: spätere Korrektur der `vb-*`-Sperrwerte anhand Version 20 und Katalog.
  `563`: Produktgeber-Zuordnung stammt aus dem Ticket, nicht aus einer neuen Agentenentscheidung.
  `790`: Innendienst-Ausnahme war zuletzt eine offene Frage, kein Beschluss.
- **[S4] Policy-Zuweisung:** `ses_f1370ce17ffe2S1H6vJqnD7A3D`, 29.09.2026,
  `seq 4,11,14,15`.
  Keine nutzerbezogenen Ablehnungsgründe im verwendeten Auth-Lib-Auswertungspfad;
  zunächst Sammel-Sperrpolicy mit zusätzlichem Gruppenlesen.
  Dieses damalige Sperrkonzept wurde durch [S3] abgelöst.
- **[S5] PermissionEvaluator:** `ses_f7105af66ffecZoC8PpFz4DeBx`, ab 11.09.2026,
  insbesondere `seq 0,9,11,23–35,49,52,53`.
  Der Nutzer korrigiert die Vermischung von Policy und darüber hinausgehendem Zugriff;
  `seq 33–35` bestätigt die expliziten `hasAccessTo…`-Namen.

## 9. Primärquellen

Alle GitHub-Links sind auf den untersuchten Commit fixiert.
Zeilenangaben in den Abschnitten beziehen sich auf die jeweilige Quelle hier.

- **[K1] Katalog der deklarierten Baseline:** [roles-attributes.json, `1.6.0`](https://github.com/dvag/auth-policies/blob/d2b1cdc1fcf24fb2db86471323da71202c013bad/policies/roles-attributes.json), Rollen `3–362`, Attribute `363–511`, DVAG-Erlaubnisse `430–444`.
- **[K2] Aktueller zentraler Katalog:** [roles-attributes.json, Remote-Snapshot](https://github.com/dvag/auth-policies/blob/cc52d81d2cc82871bf8fa1dbc64ee09953b99404/policies/roles-attributes.json), Rollen `3–378`, Attribute `379–551`; identisch mit Katalog `1.10.0`.
- **[A1] Auth-Lib-Mapping:** [PolicyProcessorImpl.kt, `2.0.1`](https://github.com/dvag/auth-lib/blob/96a41ae1d3aadf8f40a6a52e57925484eabc4f95/jvm/core/src/main/kotlin/com/dvag/auth/lib/core/processor/policy/PolicyProcessorImpl.kt), `process:53–67`, `enrichAttributesWithIdentifiers:82–90`, `getRoles:103–105`, `mapGroupsToAttributes/getAttribute:125–184`.
- **[A2] Auth-Lib-Authorities:** [AuthenticationContext.kt](https://github.com/dvag/auth-lib/blob/96a41ae1d3aadf8f40a6a52e57925484eabc4f95/jvm/core/src/main/kotlin/com/dvag/auth/lib/core/api/AuthenticationContext.kt), `hasPolicy:74–84`, `AuthorityType:113–122`.
- **[A3] Client-Rollen:** [ClientRolesProcessorImpl.kt](https://github.com/dvag/auth-lib/blob/96a41ae1d3aadf8f40a6a52e57925484eabc4f95/jvm/core/src/main/kotlin/com/dvag/auth/lib/core/processor/ClientRolesProcessorImpl.kt#L39-L49), `process`.
- **[A4] Identifikatoren:** [JWTClaimsReader.kt](https://github.com/dvag/auth-lib/blob/96a41ae1d3aadf8f40a6a52e57925484eabc4f95/jvm/core/src/main/kotlin/com/dvag/auth/lib/core/jwt/JWTClaimsReader.kt), `getContextUser:126–132`, `getNutzerKennung/getVbKennung:166–191`.
- **[E1] Policy-Auswertung:** [PolicyEngineImpl.kt, `2.0.1`](https://github.com/dvag/auth-policy-engine/blob/dc6425b2f988d492d49896e05d943da6ab3b8585/dpl-engine/src/main/kotlin/com/dvag/auth/dpl/engine/PolicyEngineImpl.kt), `getAllowedPolicies:13–21`, `matches:45–51`.
- **[E2] Bedingungen:** [Expression.kt](https://github.com/dvag/auth-policy-engine/blob/dc6425b2f988d492d49896e05d943da6ab3b8585/dpl-engine/src/main/kotlin/com/dvag/auth/dpl/model/Expression.kt), `Comparison.evaluate:18–26`, `And/Or/TrueExpression:37–62`.
- **[E3] Katalogvalidierung:** [PoliciesValidatorImpl.kt](https://github.com/dvag/auth-policy-engine/blob/dc6425b2f988d492d49896e05d943da6ab3b8585/dpl-engine/src/main/kotlin/com/dvag/auth/dpl/engine/PoliciesValidatorImpl.kt), `validateRule:78–95`, `validateComparisonExpression:140–183`, `validateOptions:228–239`.
- **[E4] Laufzeitinitialisierung:** [PolicyAuthorizationServiceImpl.kt](https://github.com/dvag/auth-policy-engine/blob/dc6425b2f988d492d49896e05d943da6ab3b8585/dpl-engine/src/main/kotlin/com/dvag/auth/dpl/service/PolicyAuthorizationServiceImpl.kt), `initializeServices:54–62`, `createPolicyEngine/createRolesAndAttributes:87–105`.
- **[E5] Metadaten:** [RolesAndAttributesResourceLoader.kt](https://github.com/dvag/auth-policy-engine/blob/dc6425b2f988d492d49896e05d943da6ab3b8585/dpl-engine/src/main/kotlin/com/dvag/auth/dpl/engine/RolesAndAttributesResourceLoader.kt#L73-L99), `parseRoles`, `parseAttributes`.
- **[E6] Classpath-DPL:** [FileDplResourceProvider.kt](https://github.com/dvag/auth-policy-engine/blob/dc6425b2f988d492d49896e05d943da6ab3b8585/dpl-engine/src/main/kotlin/com/dvag/auth/dpl/engine/FileDplResourceProvider.kt#L122-L135), `loadPoliciesFromClasspath`.
- **[B1] Abschluss-DPL:** [app-api-vp-digital-vertragsabschluss.dpl, Integrationsstand](https://github.com/dvag/vp-digital-abschluss-frontend/blob/d78b01b3fce844635b610f99ae1982ccf8f68b94/backend/src/main/resources/dpl-resources/app-api-vp-digital-vertragsabschluss.dpl), Kontext `1–19`, Aufrufen `21–33`, Tätigen `35–46`, QES `48–60`, Unterschrift `62–68`, Service-Account `70–71`.
- **[B2] Explizite Zugriffsausdrücke:** [MethodSecurityConfig.kt](https://github.com/dvag/vp-digital-abschluss-frontend/blob/d78b01b3fce844635b610f99ae1982ccf8f68b94/backend/src/main/kotlin/com/dvag/abschluss/auth/permissions/MethodSecurityConfig.kt#L33-L57), `AbschlussSecurityExpressions`.
- **[B3] Objektzugriff:** [AccessAuthorizationServiceV2.kt](https://github.com/dvag/vp-digital-abschluss-frontend/blob/d78b01b3fce844635b610f99ae1982ccf8f68b94/backend/src/main/kotlin/com/dvag/abschluss/auth/permissions/AccessAuthorizationServiceV2.kt), `checkAccessByAbschlussId:26–35`, `smsAuth/kundenAuth/vbAuth:40–80`.
- **[B4] Processor-/Provider-Wahl:** [AuthLibConfiguration.kt](https://github.com/dvag/vp-digital-abschluss-frontend/blob/d78b01b3fce844635b610f99ae1982ccf8f68b94/backend/src/main/kotlin/com/dvag/abschluss/auth/AuthLibConfiguration.kt), `35–69`; tatsächlicher Konfigurationswert in [application.yml:449](https://github.com/dvag/vp-digital-abschluss-frontend/blob/d78b01b3fce844635b610f99ae1982ccf8f68b94/backend/src/main/resources/application.yml#L449).
- **[B5] Abschluss-Fachsprache:** [CONTEXT.md](https://github.com/dvag/vp-digital-abschluss-frontend/blob/d78b01b3fce844635b610f99ae1982ccf8f68b94/CONTEXT.md#L31-L41), insbesondere „Rolle“.
- **[B6] Direkte Regelmatrix:** [AbschlussPoliciesTest.kt](https://github.com/dvag/vp-digital-abschluss-frontend/blob/d78b01b3fce844635b610f99ae1982ccf8f68b94/backend/src/test/kotlin/com/dvag/abschluss/auth/AbschlussPoliciesTest.kt#L16-L56), nur gelesen.
- **[B7] Begrenzte Katalogvalidierung:** [AussendienstKontextPolicyTest.kt:60–66](https://github.com/dvag/vp-digital-abschluss-frontend/blob/d78b01b3fce844635b610f99ae1982ccf8f68b94/backend/src/test/kotlin/com/dvag/abschluss/auth/AussendienstKontextPolicyTest.kt#L60-L66), nur gelesen.
- **[H1] Historische Permissions:** [AccessPermissionEvaluator.kt vor seiner Ablösung](https://github.com/dvag/vp-digital-abschluss-frontend/blob/5e2e778727921e4284f633c48d334d736f8864d8/backend/src/main/kotlin/com/dvag/abschluss/auth/permissions/AccessPermissionEvaluator.kt), `Permission:10–20`, `hasPermission:30–89`, besonders `VB_ZUGRIFF:52–63`.
- **[P1] Deklarierte Versionskette:** [Abschluss-POM:73–75](https://github.com/dvag/vp-digital-abschluss-frontend/blob/d78b01b3fce844635b610f99ae1982ccf8f68b94/backend/pom.xml#L73-L75), [Auth-Lib Core-POM:21](https://github.com/dvag/auth-lib/blob/96a41ae1d3aadf8f40a6a52e57925484eabc4f95/jvm/core/pom.xml#L21), [Integration `1.30.0`, Deskriptor:1](https://github.com/dvag/auth-policies/blob/059e72bd8508a9da2fa662a5fce7cf6dac910812/environments/integration.desc#L1); Ressourcenübernahme nach Tags in [publish_oci.sh:46–61](https://github.com/dvag/auth-policies/blob/059e72bd8508a9da2fa662a5fce7cf6dac910812/.github/scripts/publish_oci.sh#L46-L61), Verpackung in `publish_maven.sh:24–36` am selben Commit.
- **[P2] Zentrale Abschluss-DPL:** [Remote-`main`-Snapshot:1–16](https://github.com/dvag/auth-policies/blob/cc52d81d2cc82871bf8fa1dbc64ee09953b99404/policies/app-api-vp-digital-vertragsabschluss.dpl).
- **[P3] Portierte Abschluss-DPL:** [Portierungscommit:1–71](https://github.com/dvag/auth-policies/blob/b9dda75a2e5ed82f7fe6140812fd250ef2ed43c8/policies/app-api-vp-digital-vertragsabschluss.dpl).
- **[P4] Zentraler Integration-Deskriptor:** [Remote-Snapshot:1–18](https://github.com/dvag/auth-policies/blob/cc52d81d2cc82871bf8fa1dbc64ee09953b99404/environments/integration.desc#L1-L18), Katalog `1.9.0` und Abschluss-DPL `1.0.0`; `entwicklung.desc:1` referenziert `1.10.0`.
- **[D1] Fachliche Primärdefinition:** lokale Nutzerdatei `/Users/Noah.Ruben/Downloads/Definition und Mapping der fachlichen Rollen & Attribute.md`, Version 20, `3–11`, Rollentabelle `35–57`, Übernahme `63–69`, Erlaubnisse `172–234`, Sperren `236–251`.
- **[L1] Lokaler Planungsstand:** `/Users/Noah.Ruben/dev/dvag/wt-abschluss/WEBVP-39658-sperrvermerk-policies/.scratch/wayfinder/WEBVP-39658-sperrvermerke/map.md`, `20–29`, `40–47`; ergänzend `tickets/04-fremdkontext-attributmodell.md:25–46`.
- **[N1] Historischer Wissenseinstieg:** `~/dev/pers/tools/.agentfiles/knowledge/DVAG Wissen/integrations/dpl-auth-policy-engine.md:36–41`; nur zum Aufzeigen der veralteten Zählung, nicht als aktueller Katalogbeleg.
