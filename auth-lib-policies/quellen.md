# Quellen, Begriffe und Nachweisgrenzen

Stand der fachlichen Ausarbeitung: 19.10.2026.
Der Talk erklärt die Zielarchitektur anhand konkreter Quellen, ohne Branchcode,
geschriebene Testassertions und produktiven Rollout gleichzusetzen.

## Fixierte Primärquellen

### Abschluss

Untersuchter Checkout: `/Users/Noah.Ruben/dev/dvag/wt-abschluss/develop`.
Commit: `0866420acfc08de2b761cbc14236b77c78a3f7d0`.

Basis für die folgenden relativen Pfade:
[Abschluss-Quellstand](https://github.com/dvag/vp-digital-abschluss-frontend/tree/0866420acfc08de2b761cbc14236b77c78a3f7d0).

| Thema | Pfad und Fundstelle |
| --- | --- |
| Deklarierte Versionen | `backend/pom.xml:73–75`: Auth-Lib 2.0.1, `auth-policies-integration` 1.87.0 |
| Lokale Regeln | `backend/src/main/resources/dpl-resources/app-api-vp-digital-vertragsabschluss-local.dpl` |
| Kontext / Aufrufen / Tätigen | DPL:4–19, 21–32 und 34–44 |
| Sperrpolicies | DPL:46–77: `ANY-OF` mit `inv`, `bank` und `vers` |
| QES | DPL:79–90: VB-/Vertretungszweige mit `qes`, Assistenz-/temp.-IDVB-Zweige mit `vb-qes` |
| Unterschrift / technischer Zugriff | DPL:92–98 und 100–101 |
| Eventfeed | DPL:103–106: `service-account` und Dispatcher-Kennung über `ANY-OF` |
| Library-Einbindung | `backend/src/main/kotlin/com/dvag/abschluss/auth/AuthLibConfiguration.kt` |
| Explizite lokale Quelle | `backend/src/main/kotlin/com/dvag/abschluss/auth/LocalAbschlussDplResourceProviderFactory.kt:9–25` |
| Eingecheckte Providerwahl | `backend/src/main/resources/application.yml:450`: `use-configmap-dpl:false` |
| Policy / Objektzugriff | `backend/src/main/kotlin/com/dvag/abschluss/auth/permissions/MethodSecurityConfig.kt:45–51` |
| Objektzuordnung | `backend/src/main/kotlin/com/dvag/abschluss/auth/permissions/AccessAuthorizationServiceV2.kt:26–80` |
| Einwilligung | `backend/src/main/kotlin/com/dvag/abschluss/antragspartner/controller/EinwilligungenController.kt:24–35` |
| QES-Verwendung | `backend/src/main/kotlin/com/dvag/abschluss/abschluss/service/AbschlussUseCaseService.kt:136`, `auth/rollen/BerechtigungRolleService.kt:64–71`, `vermoegensberater/mapper/VermittlerMapper.kt:7–12` unter derselben Kotlin-Wurzel |
| Warenkorb-Sperrprüfung | `backend/src/main/kotlin/com/dvag/abschluss/handler/warenkorb/validator/WarenkorbAbschlussValidator.kt:90,105–116`; Aufruf in `facade/WarenkorbFacade.kt:107–112` |
| VB-Kontexterkennung | `backend/src/main/kotlin/com/dvag/abschluss/auth/VbKontext.kt:9–18` |

Die lokale DPL enthält zehn Policies und 19 verschiedene Regelrollen.
`uvb` und `assistent` kommen in diesen Regeln nicht vor.
VIP-/ABSL-Rollen werden nicht mehr verwendet.
Die beiden STD-OS-Rollen sind in den Aktionspolicies vorhanden, fehlen jedoch weiterhin
in der lokalen Außendienst-Kontextpolicy.
Deren Kommentar und der entsprechende Kontexttest nennen dafür eine überholte Kataloglücke.

### Rollen-/Attributkatalog

Die deklarierte Integrationsversion 1.87.0 referenziert in ihren Quellen Katalog 1.11.0:
[Integration-Deskriptor](https://github.com/dvag/auth-policies/blob/63b5c433fc4312ab2674d1559d68fe30556c750a/environments/integration.desc#L1).

Fixierter [Katalog 1.11.0](https://github.com/dvag/auth-policies/blob/e0653abce256a2be25351115cfac6a6e84aa17a3/policies/roles-attributes.json).
Er enthält 21 Rollen und 14 Attribute.
Der beim Abgleich gelesene `auth-policies/main`-Stand
`539bfc3a2b7f9fcfdd674ae98fc650a5412d19ff` enthält denselben Katalog-Blob
`45876c776c945b9c2179d81552df6cee5f644b89`.
Der Attributabschnitt ist gegenüber 1.10.0 strukturell unverändert.

Die dortige [zentrale Abschluss-DPL](https://github.com/dvag/auth-policies/blob/539bfc3a2b7f9fcfdd674ae98fc650a5412d19ff/policies/app-api-vp-digital-vertragsabschluss.dpl)
hat am gelesenen Stand weiterhin den älteren Dreierzuschnitt.
Sie ist nicht mit der expliziten lokalen Abschluss-DPL gleichzusetzen.

### Fachliche Definition

Primärquelle für die Fachbedeutung und Kontextübernahme ist der bereitgestellte Export
`~/Downloads/Definition und Mapping der fachlichen Rollen & Attribute.md`, Version 20.
Er wurde in der Recherche tatsächlich gelesen; der Talk benötigt die Datei nicht zur Laufzeit.
Die Versionstabelle enthält keinen belegten Rolloutstand.

Fortbestehende Unterschiede zum Katalog:

- Bei `vm` nennt die Fachdefinition keine Sperrvermerke, der Katalog schon.
- Bei `assistent` nennt die Fachdefinition Sperrvermerke, der Katalog nicht.
- Owner ist fachlich dokumentiert, aber ausdrücklich zurückgestellt und kein aktives Katalogattribut.
- Einzelne Pilotprofilpfade und Beschreibungen von Sondererlaubnissen weichen ab.
- Leere Attributzellen im Fachdefinitions-Export dürfen nicht als automatische Übernahme einer Nachbarzeile ausgelegt werden.

### Auth-Lib und Policy Engine

Fixierter [Auth-Lib-Release 2.0.1](https://github.com/dvag/auth-lib/tree/96a41ae1d3aadf8f40a6a52e57925484eabc4f95).
Relevante Pfade unter `jvm/core/src/main/kotlin/com/dvag/auth/lib/core/`:

- `processor/policy/PolicyProcessorImpl.kt:53–67,82–105,125–184`: Auswertung, Kennungen, Rollenfilter und Mapping.
- `processor/ClientRolesProcessorImpl.kt:39–48`: `resource_access` nach `ROLE_<client>:<rolle>`.
- `api/AuthenticationContext.kt:74–84,113–122`: `hasPolicy` und Authority-Präfixe.
- `jwt/JWTClaimsReader.kt:126–132,166–191`: Kontext- und Kennungsauflösung.
- `processor/policy/DplResourceProviderResolver.kt` und `PolicyAuthorizationServiceFactory.kt`: Quellenwahl und Serviceerzeugung.

Unter `jvm/spring-mvc/src/main/kotlin/com/dvag/auth/lib/spring/mvc/`:
`api/AuthenticationTokenFilter.kt` für den Requestpfad und Debug-Metadaten.
Die entsprechenden untersuchten Dateien sind gegenüber dem beim Abgleich gelesenen
aktuellen lokalen Auth-Lib-Stand unverändert.

Fixierter [Policy-Engine-Release 2.0.1](https://github.com/dvag/auth-policy-engine/tree/dc6425b2f988d492d49896e05d943da6ab3b8585):

- `dpl-engine/src/main/kotlin/com/dvag/auth/dpl/engine/PolicyEngineImpl.kt:13–21,45–51`: passende Regeln und Rollen.
- `dpl-engine/src/main/kotlin/com/dvag/auth/dpl/model/Expression.kt:18–26,37–62`: Mengenvergleiche und logische Ausdrücke.
- `dpl-engine/src/main/kotlin/com/dvag/auth/dpl/engine/PoliciesValidatorImpl.kt`: Katalogvalidierung als eigene Prüffrage.
- `dpl-engine/src/main/kotlin/com/dvag/auth/dpl/engine/RolesAndAttributesResourceLoader.kt:84–99`: Vererbungsmetadaten und Default.

## Vollständige Eintragsabdeckung

Jede aktuelle Rolle wird auf den Rollenfolien einzeln genannt und in den Speaker Notes eingeordnet.
Die drei historischen Namen werden separat und ausdrücklich nicht als aktuelle Rollen erklärt.
Alle 14 Katalogattribute plus der zurückgestellte fachliche Eintrag Owner sind abgedeckt.
Die Anforderung betrifft jeden Rollen-/Attributeintrag, nicht eine Erläuterung jeder der
74 katalogisierten Wertoptionen oder jede mögliche Rolle-Attribut-Kombination.

### Zulässige Attributgruppen der Rollen

Die Kürzel hier sind reine Lesehilfen und keine DPL-Sprachelemente.

| Gruppe | Vollständige zulässige Attribute |
| --- | --- |
| F | `direktion`, `strukturstufe`, `praxisstufe`, `vertriebsgesellschaft`, `vb-kennung`, `erlaubnisse`, `dvag-erlaubnisse`, `lizenz`, `offene-pilotgruppen`, `geschlossene-pilotgruppen`, `sperrvermerke` |
| V | `direktion`, `strukturstufe`, `praxisstufe`, `vertriebsgesellschaft`, `vb-kennung`, `sperrvermerke` |
| U | `erlaubnisse`, `dvag-erlaubnisse`, `geschlossene-pilotgruppen`, `vb-kennung`, `sperrvermerke` |
| E | `erlaubnisse`, `dvag-erlaubnisse`, `lizenz` |
| I | `organisationseinheit`, `dvag-erlaubnisse`, `sondererlaubnisse` |
| S | `nutzer-kennung` |

| Rollen | Gruppe | Kontext |
| --- | --- | --- |
| `vm` | V | Eigen |
| `vb` | F | Eigen |
| `uvb` | U | Eigen |
| `assistent` | E | Eigen |
| `vertretung-voll`, `vertretung-plus`, `vertretung-std`, `vertretung-std-os`, `vertretung-min`, `vertretung-lesen` | F | Fremd |
| `assistenz-voll`, `assistenz-plus`, `assistenz-std`, `assistenz-std-os`, `assistenz-ausb`, `assistenz-tel`, `assistenz-min` | F | Fremd |
| `uvb-gesellschaft`, `temporaere-idvb-vertretung` | F | Fremd |
| `innendienst` | I | Kein Fremdkontext |
| `service-account` | S | Kein Fremdkontext |

`allowed-attributes` ist keine Menge automatisch vorhandener Werte und keine Aktionsfreigabe.
Im Laufzeitpfad werden Rollenmenge und gemeinsame Attributmap getrennt übergeben.

## Demo- und Testfundstellen

Die folgenden Pfadkürzel beziehen sich auf den fixierten Abschluss-Stand:

- `U/`: `backend/src/test/kotlin/com/dvag/abschluss/`.
- `I/`: `backend/src/itest/kotlin/com/dvag/abschluss/`.

Die Speaker Notes verweisen auf die tatsächlich navigierbaren Testnamen.

| Prüffläche | Klasse / Zeilen | Aussagegrenze |
| --- | --- | --- |
| DPL-Matrix | `U/auth/AbschlussPoliciesTest.kt:11–14,18–35,48–59` | 21 Rollen-/Attributkombinationen; echte lokale DPL, keine Tokens |
| Einwilligung positiv | `I/auth/AbschlussBerechtigungenIntegrationTest.kt:133–150` | Änderung und frischer Readback |
| Einwilligung negativ | Dieselbe Klasse:152–175 | Lesen erlaubt, PATCH ohne Tätigen 403, Daten unverändert, berechtigter Kontroll-PATCH erfolgreich |
| QES-Flag | Dieselbe Klasse:109–130 | Aufrufen+QES → 200/true, Aufrufen ohne QES → 200/false, ohne Aufrufen → 403 |
| Vorgaben der Fachmatrix | Dieselbe Klasse:56–63,97–100,348–355 | Security und Guards aktiv; MockMvc ohne Servletfilter, Authorities vorgegeben |
| Tatsächliche Objektzuordnung | `I/service/AccessAuthorizationServiceV2RealIntegrationTest.kt` | Gespeicherte VB-/Vertreter-/Kunden-/SMS-Zuordnungen; nicht mit dem fehlende-Policy-Test verwechseln |
| Eventfeed positiv / negativ | `I/rest/SecurityFilterIntegrationTest.kt:559–605` | Sieben Parameterfälle, signierte synthetische Tokens; nicht produktive IAM-Verteilung |
| Tokenaufbau | Dieselbe Klasse:708–736 | Realmrollen, Kennung und Client-Permission getrennt gesetzt |
| Aktueller Assistenz-QES-Vertrag | Dieselbe Klasse:500–518 | `derl-qes` → 403, `derl-vb-qes` → 200; gelesene Erwartung, kein neuer Lauf |

Arbeitsverzeichnis für Integrationstests ist `backend`.
Spring-Profil ist `itest`, Maven-Profil ist `integration-test`.
Maven-Import und generierte Quellen müssen vorbereitet sein.
Die Integrationsbasis verwendet prozesslokales WireMock und MSSQL-Testcontainers;
Docker-Daemon und Zugriff auf das private Datenbankimage bleiben Voraussetzungen.
Das ist kein Test gegen einen separat gestarteten Docker-Gesamtstack.

## Warum die Eventfeed-Migration nicht 1:1 ist

Historischer korrigierter Permission-Kompatibilitätsstand:
[`305547744`](https://github.com/dvag/vp-digital-abschluss-frontend/commit/305547744b920b3e474fb6064ba8c1373395ec08).
Er prüft weiterhin die alte Client-Permission, nur im von auth-lib erzeugten Authority-Format.
Der davor bestehende rohe Permission-String war ein technischer Formatbruch.

Die spätere neue Policy aus `service-account` und Dispatcher-Kennung verändert dagegen
bewusst die Entscheidungsmerkmale.
Der Standard-PolicyProcessor erhält die Client-Permission nicht als DPL-Eingabe.
Bei ansonsten gleichen Rollen und Attributen kann DPL den Unterschied mit/ohne diese
Client-Permission daher nicht erhalten.
Die finale Kennungsliste ist enger als die zwischenzeitliche Regel `service-account ()`,
aber ebenfalls kein allgemeiner Beweis der Gleichwertigkeit zum alten Berechtigtenkreis.

Der Talk zeigt die logischen und synthetisch getesteten Unterschiede.
Welche produktiven Nutzer tatsächlich Zugriff gewinnen oder verlieren, ist ohne
vollständige effektive IAM-Zuweisungen nicht abschließend belegt.

## Sessions als Entscheidungsquellen

Tatsächliche Gesprächsnachrichten wurden gelesen, einschließlich späterer Nutzerkorrekturen.
Session-Titel allein waren kein fachlicher Nachweis.

| Session | Relevanz | Lokale Session-ID |
| --- | --- | --- |
| Prüfung, ob PermissionEvaluator durch Policies ersetzt werden kann | Policy und konkreten Objektzugriff ausdrücklich trennen | `ses_f7105af66ffecZoC8PpFz4DeBx` |
| Policy-Zuweisung für Nutzer nachvollziehen | Fehlende Policy liefert keine eindeutige Ablehnungsursache | `ses_f1370ce17ffe2S1H6vJqnD7A3D` |
| Check DPL role equivalences | Gleiche Policy-Ergebnisse bedeuten keine allgemeine Rollenäquivalenz | `ses_f08a1a3afffe1NGb2xj14xPh3p` |
| VB-QES im DVAG-Erlaubniskatalog ergänzen | Historische Mapping-/Kataloglücke; aktuell nicht mehr als offen darstellen | `ses_eefb966dfffeWfftJoTa0twDo9` |
| Architekturentscheidung: Token-Nutzung per Library oder WireBlock (fork #1) | Finale Kotlin-Testgrenzen statt zusätzlichem Playwright-/Docker-JWT-Ansatz | `ses_eef158a2cffettMIFcy3ZV16z2` |
| DPL-Regelmatrix implementieren | Eigene Regeln direkt testen | `ses_ee55c2e55ffe9R4S0Zm66mW5Ts` |
| VB-Kontext bei Anmeldung mit Auth-Lib erkennen | Kontextkennung ist keine Rollenklassifikation | `ses_edf751488ffegDBoOnnVMVRIUV` |
| WEBVP-39658 ticket and handout comparison | Historische Sperrplanung; spätere tatsächliche Umsetzung abgleichen | `ses_ed129a313ffeXPbAKnnPm9A4zZ` |
| DPL-Policies nach auth-policies portieren – je Änderung eigener PR (fork #1) | Versions- und Auslieferungsgrenzen | `ses_ed1063f88ffed9rW6nYSBF6TKJ` |
| Fixing branch PR after previous attempt | Client-Permission, Kompatibilitätsfix und neue Dispatcher-Regel | `ses_ecb571840ffelMKK2laBHQS1FI` |

Ausgewertete Nachrichtensequenzen und historische Quellenstände sind in den
[Recherche-Assets](../.scratch/auth-lib-policies-talk/assets/) dokumentiert.
Die [abgeschlossene Wayfinder-Map](../.scratch/auth-lib-policies-talk/map.md)
hält die gemeinsam getroffenen Planungsentscheidungen fest.

## Nicht behauptete Nachweise

- Keine Untersuchung von JAR-Inhalten.
- Keine neuen Unit-/Integrationstestläufe während der Ausarbeitung der Präsentation.
- Keine gemessene aktuelle Laufzeit oder vorgeprüfte IDE-Run-Konfiguration der Live-Auswahl.
- Keine vollständige IAM-/Consumerinventur, echten Produktivtokens oder Deploymentprüfung.
- Keine Entscheidung offener Produktfragen stellvertretend für die zuständigen Teams.

## Präsentationstechnik

[Presenterm 0.16.1 – Bilder](https://github.com/mfontanini/presenterm/blob/v0.16.1/docs/src/features/images.md)
und [Folienstruktur](https://github.com/mfontanini/presenterm/blob/v0.16.1/docs/src/features/introduction.md).
Die grafische Darstellung wurde vom Vortragenden direkt in Ghostty mit
`--image-protocol kitty-remote` bestätigt.
Automatisierte PTY-Prüfungen können Laden und Überläufe prüfen, ersetzen aber keine native
visuelle Ghostty-Abnahme.
