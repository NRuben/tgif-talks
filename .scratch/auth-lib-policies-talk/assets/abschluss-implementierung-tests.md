# Abschluss: Implementierung, Testverantwortungen und IntelliJ-Kandidaten

Recherchezeitpunkt: 12. Oktober 2026.
Das Ergebnis ist eine belegte Materialsammlung für das nachfolgende HITL-Ticket.
Es legt weder den Lernpfad noch die Zeitaufteilung des 90-Minuten-Talks fest.

**Kernbefund:** Der Abschluss hat die Trennung aus Policy-Prüfung und konkretem Objektzugriff
bereits implementiert.
Eigene DPL-Regeln, ihre Durchsetzung mit Fachdaten und HTTP-Security werden auf unterschiedlichen
Testebenen geprüft.
Der zusätzliche Playwright-/Docker-JWT-Ansatz wurde zugunsten dieser Kotlin-Nachweise zurückgebaut.
Die zentrale Policy-Portierung und ein tatsächlich ausgerolltes System sind davon zu unterscheiden.

## 1. Quellenstand und Zitierkonvention

Alle Codezeilen beziehen sich auf den folgenden lokalen Stand, nicht auf einen produktiven Rollout.
Die Git-Stände und Arbeitskopien wurden lesend geprüft.

| Kürzel | Checkout | Branch | HEAD | Lokaler Befund |
| --- | --- | --- | --- | --- |
| A | `/Users/Noah.Ruben/dev/dvag/wt-abschluss/WEBVP-36688-use-auth-lib` | `stack/WEBVP-36688-03-security-problems` | `d78b01b3fce844635b610f99ae1982ccf8f68b94` | Keine von `git status --porcelain=v1` gemeldeten Änderungen. |
| T | `/Users/Noah.Ruben/dev/dvag/wt-abschluss/WEBVP-36688-auth-tests-integration` | `integration/WEBVP-36688-auth-tests-kotlin` | `ddfb2e9fd2c9794870147b00caa93ec129b5da0b` | Keine gemeldeten Änderungen; historischer Abnahmestand vom 8. Oktober. |
| P | `/Users/Noah.Ruben/dev/dvag/wt-auth-policies/WEBVP-40184-policies` | `feat/WEBVP-40184-vertragsabschluss-policies` | `b9dda75a2e5ed82f7fe6140812fd250ef2ed43c8` | Keine gemeldeten Änderungen; aktuelle Portierung. |
| L | `/Users/Noah.Ruben/dev/dvag/auth-policies` | `feat/WEBVP-36688-vertragsabschluss-policies` | `9b6f81a9a332eec8b55cc4e2b35d960fe902a5e9` | DPL lokal verändert; zusätzlich unversionierte `.idea`-Dateien. Kein aktueller Portierungsstand. |

Für kurze, eindeutig auflösbare Codeverweise gelten unter A:

- `K/` = `backend/src/main/kotlin/com/dvag/abschluss/`.
- `U/` = `backend/src/test/kotlin/com/dvag/abschluss/`.
- `I/` = `backend/src/itest/kotlin/com/dvag/abschluss/`.
- `DPL` = `backend/src/main/resources/dpl-resources/app-api-vp-digital-vertragsabschluss.dpl`.
- Andere Pfade mit `A:`, `T:`, `P:` oder `L:` sind relativ zum jeweiligen Checkout.

Die zitierten `.scratch`-Maps und Spezifikationen in A sind lokale, nicht von HEAD versionierte
Planungsquellen.
Ein sauberer Git-Status macht diese Dokumente nicht zu Bestandteilen des genannten Commits.

Der gezielte Vergleich T → A zeigt:
`AbschlussPoliciesTest.kt` ist unverändert; bei `AbschlussBerechtigungenIntegrationTest.kt`
wurden nur die Lifecycle-Namen auf `setUp`/`tearDown` vereinheitlicht.
A ergänzt unter anderem die Außendienst-Kontextpolicy, deren Tests, die zugehörige VB-Kontextableitung
und den SpEL-Ausdruck `canVbEditSignatur()`.
Weitere fachfremde Änderungen im Gesamtvergleich werden hier nicht dem Auth-Vorhaben zugerechnet.

## 2. Entscheidungsverlauf aus tatsächlichen Sessions

Quelle ist `/Users/Noah.Ruben/.local/share/opencode/opencode.db`, lesend geöffnet.
Das tatsächliche Schema von `session_v2` und `session_message` wurde geprüft.
Die folgenden Belege sind Nutzer-/Assistenztexte aus `session_message`, keine Session-Titel
oder vollständigen Tool-Payloads.
Die `seq`-Nummern erlauben gezielte spätere Nachprüfung.

| Session und Stellen | Aussage und spätere Korrektur |
| --- | --- |
| `ses_f7105af66ffecZoC8PpFz4DeBx`, 11. September, `seq 0–11` | Ausgangsfrage: Kann der generische `PermissionEvaluator` durch Policies entfallen? Ergebnis: Dispatcher/Enum können entfallen, die DB-basierte Zugehörigkeitsprüfung bleibt. |
| Dieselbe Session, `seq 24–35` | Frühere Alternativen `hasPermission`, Bean-Aufruf und deutsche Funktionsnamen werden durch die ausdrücklich bestätigten Namen `hasPolicy`, `hasAccessToAbschluss`, `hasAccessToAntragskopie` abgelöst. |
| Dieselbe Session, `seq 48–54` | Der Assistent schlägt wegen verschiedener alter VB-Prüfungen eine weitere Zugriffsfunktion vor. Der Nutzer korrigiert dies ausdrücklich: Policy und darüber hinausgehender Objektzugriff sind die zwei getrennten Fragen; interne Unterschiede rechtfertigen keine zusätzliche Annotation-Funktion. |
| `ses_eef158a2cffettMIFcy3ZV16z2`, `seq 4, 125` | Ausgangspunkt ist die Diskussion Token-Library in WebVP Commons versus WireMock, im Nutzertext zunächst „WireBlock“. Das ist noch keine Entscheidung für eine gemeinsame Library. |
| Dieselbe Session, 7. Oktober, `seq 337, 435, 462, 451, 513` | Nutzer gewichtet KISS: Schutz des eigenen Controller-Endpunkts in Kotlin/Spring prüfen. Signatur-/Claim-Verarbeitung bei jeder fachlichen Variante erneut durch den Docker-Stack zu führen testet vor allem auth-lib. Eigene DPL-Regeln bleiben eine separate Anwendungsprüfung. |
| Dieselbe Session, `seq 822, 839, 1001` | Spätere Eingrenzung auf Backend-only: 29 fachliche API-Aussagen und Backend-ProblemDetails bleiben; zusätzliche Browser-Auth-Nachweise entfallen. Die frühere Empfehlung in `seq 513`, diese Browser-Nachweise zu behalten, ist damit überholt. |
| Dieselbe Session, `seq 1226, 1371, 1510–1511, 1641` | Bestehende Browser-Fachtests werden durch den Rückbau wieder tokenfrei. Nutzer korrigiert die Vermischung von „UI“ und den neuen Kotlin-Tests; Video-Ident-Anpassungen betreffen die bestehenden Browser-Szenarien. |
| `ses_ee55c2e55ffe9R4S0Zm66mW5Ts`, 8. Oktober, `seq 111, 342, 442` | DPL-Matrix wird direkt mit `PolicyEngine` aus der produktiven Classpath-DPL implementiert. Historisch gemeldet: 22 ausgewählte Fälle grün; Aufgabencommit `f391508d0`. Das ist keine Behauptung über die heutige Gesamtsuite. |
| `ses_eef158a2cffettMIFcy3ZV16z2`, 8. Oktober, `seq 4277, 4291, 4328` | Abnahme für T gemeldet: 3.856 Unit-Fälle, 584 Integrationstestfälle, bestehende Skips, sieben Browser-Regressionsfälle und manueller Einstieg. PRs 9959/9960 betreffen Tests/ProblemDetails; das Review des Basis-PRs 9958 ist davon getrennt. |
| `ses_ed1063f88ffed9rW6nYSBF6TKJ`, 12. Oktober, `seq 308, 433, 464, 653` | Aktuelle sechs Policies werden 1:1 portiert. Zuerst werden Environment-PRs noch auf später verschoben; nach Nutzerkorrektur werden alle vier Draft-PRs erstellt: 544–547. Fehlende Rollen und der noch benötigte Policy-Tag bleiben Blocker. |

Die abgeschlossene Kotlin-Spezifikation bestätigt die endgültige Grenze:
`A:.scratch/auth-tests-kotlin-spec.md:103–140,192–258,310–342,370–389`.
Die frühere WireMock-Lösung ist historisches Material auf
`archive/WEBVP-36688-wiremock-auth` bei `63bbe0e01` und
`archive/WEBVP-36688-wiremock-security-problems` bei `0c4029460`.
Die aktuelle Betriebsdokumentation nennt beide Archive in `A:tests/README.md:139–144`.

## 3. Implementierter Operationspfad: Einwilligung ändern

Dieser Pfad ist ein zusammenhängender Kandidat, keine bereits getroffene didaktische Auswahl.
Er verbindet Aufrufen/Tätigen, Objektzugriff, fachlichen Zustand und nachlesbare Mutation.

### 3.1 Policy-Regeln und Anwendungskonfiguration

1. `DPL:21–46` definiert `abschluss.aufrufen` und `abschluss.taetigen` getrennt.
   `temporaere-idvb-vertretung` erhält Aufrufen, aber nicht Tätigen.
   Die repräsentativen Rollen VB, Standardvertretung, Innendienst und Standardassistenz erhalten beide.
2. `K/auth/AuthLibConfiguration.kt:34–77` konfiguriert nur ZOB mit `PolicyProcessor`.
   Kunden- und SMS-Konfigurationen haben diesen Processor nicht.
   Das gemeinsame Auth-Kontextprofil `abschluss` erlaubt die drei vorgesehenen Identitätswege.
3. `K/auth/SecurityConfiguration.kt:144–161,278–284` bindet den von auth-lib erzeugten
   Authentifizierungsfilter für `/rest/v2/abschluesse/**` ein und verlangt Authentifizierung.
   Die Methodenabsicherung ist in derselben Datei bei `secure=true` aktiviert (`30–35`).
4. `K/auth/rollen/BerechtigungRolleService.kt:11–15` enthält die verwendeten Policy-Authorities.
   DPL-Namen haben kein `POLICY_`; die Anwendungskonstanten enthalten dieses Präfix.
   Das aktuelle eigene SpEL-`hasPolicy` prüft den übergebenen Authority-String unverändert
   (`K/auth/permissions/MethodSecurityConfig.kt:45`).

Damit gilt für den heutigen Anwendungscode ausdrücklich:
`hasPolicy('$POLICY_ABSCHLUSS_TAETIGEN')` erhält eine Authority mit `POLICY_`.
Das ist nicht automatisch dieselbe Aufrufkonvention wie eine gleichnamige Kotlin-Methode der Library.

### 3.2 HTTP-Einstieg und konkrete Zugehörigkeit

Der Vertrag steht in `A:backend/api/service-2.0.yaml:1419–1439`:

```text
PATCH /rest/v2/abschluesse/{abschlussId}/antragspartner/{antragspartnerId}/rollen/{rollenId}/einwilligungen
→ EinwilligungenController.patchRollenEinwilligungen
```

`K/antragspartner/controller/EinwilligungenController.kt:24–41` zeigt die Trennung unmittelbar:

```kotlin
@PreAuthorize("(hasPolicy('$POLICY_ABSCHLUSS_TAETIGEN') or isKundenOderSmsZugang()) and hasAccessToAbschluss(#abschlussId)")
```

- Der GET verwendet stattdessen die Aufrufpolicy (`24–28`).
- Der PATCH delegiert nach bestandener Absicherung an `updateEinwilligungenForRolle` (`31–35`).
- Kunden und SMS benötigen an diesem gemischten Endpunkt keine VB-Policy.
  Ihre konfigurierte Zugangsart allein reicht ebenfalls nicht: Der Objektabgleich bleibt durch `and` verpflichtend.

Die Anwendung registriert ihre Ausdrucks-Root in
`K/auth/permissions/MethodSecurityConfig.kt:22–28,33–56`.
`hasAccessToAbschluss` akzeptiert eine `Long`-ID und delegiert an
`AccessAuthorizationServiceV2.checkAccessByAbschlussId`.
Dieser Service wertet keine Policy aus (`K/auth/permissions/AccessAuthorizationServiceV2.kt:26–80`):

| Identitätsweg | Konkrete Objektprüfung |
| --- | --- |
| ZOB/VB | `contextUsername` als VB-Nummer; bei Vertreterkontext zusätzlich `username` als Vertreterkennung; DB-Abgleich über `existsByAbschlussIdAndVbKontext` (`56–64`). |
| Kunde | Beteiligter mit passender Kundennummer am Abschluss (`48–54`). |
| SMS | Passende gespeicherte SMS-Authentifizierungs-ID am Abschluss (`40–46`). |
| Unbekannter Issuer | `false` (`29–34`). |

`K/domain/AbschlussRepository.kt:16–29` verlangt bei fehlender Vertreterkennung auch einen
gespeicherten Vertreterwert `null`; gleicher VB-Kontext allein ist nicht immer hinreichend.
Die normale Abfrage ist ein `EXISTS` auf einem passenden Produkt, keine Behauptung über sämtliche
denkbaren Aggregatbeziehungen.
Der besondere leere `NICHT_BEARBEITBAR`-Abschluss verlangt dagegen vorhandene Referenzen und
passenden Kontext für **alle** referenzierten Produkte
(`AccessAuthorizationServiceV2.kt:74–80`, `AbschlussRepository.kt:31–42`).

Die Erkennung von Vertreterkontext bleibt lokale Objektlogik:
`K/auth/permissions/VertreterKontext.kt:7–13` liest die Realmrollen des Principals,
unterscheidet Eigen-/Fremdkontext und schließt Innendienst von dieser Vertreterableitung aus.
Die Policy-Authorities werden dafür gerade nicht als Sicherheitsrollen interpretiert.

### 3.3 Fachliche Guards und Persistenz

`K/util/EntityValidationHandlerInterceptor.kt:112–198,316–395` prüft vorhandene/gelöschte/ungültige
IDs und einen speziellen Abschlusszustand vor der Controllerausführung.
Registrierung: `K/rest/configuration/WebConfiguration.kt:16–18`.
Diese Stellen sind keine vollständige Prüfung, dass alle beliebig kombinierten Pfad- und Payload-IDs
zueinander gehören; die gelesenen Tests liefern dafür auch keine vollständige Kombinatorik.

Nach der Methodenabsicherung führt
`K/antragspartner/service/EinwilligungUseCaseService.kt:82–119` die Mutation aus:

1. Fachliche Rolle laden und `ProduktFlowEvent.EinwilligungenGeaendert` ausführen (`83–84`).
2. Einwilligungen anhand der übergebenen IDs laden und `checked`/optionale E-Mail setzen (`85–101`).
3. Speichern über `EinwilligungCoreService.saveEinwilligungen` → `einwilligungRepository.saveAll`
   (`K/antragspartner/service/EinwilligungCoreService.kt:43`).
4. Rollenstatus und angebotene Operationen für die Antwort berechnen (`112–117`).

`K/produkt/service/ProduktCoreService.kt:222–266` führt den Block transaktional aus und validiert
bei aktiviertem Status-Guard die Produkttransition vor der Mutation.
Beispielsweise erlaubt `ProduktStatusTransition` im Status `ABGESCHLOSSEN` nur
`KommunikationsdatenAngepasst`, nicht `EinwilligungenGeaendert`
(`K/produkt/service/ProduktStatusTransition.kt:132–135`).
Eine vorhandene Policy ist deshalb keine Freigabe für jeden fachlichen Zustand.

Auch `allowedOperations` ersetzt den serverseitigen Guard nicht:
`K/antragspartner/service/rolle/RolleEinwilligungAllowedOperations.kt:12–31` berücksichtigt
Rollen-/Produkt-/Identzustände, prüft aber keine Tätigenpolicy.
Der Negativtest unten belegt ausdrücklich, dass die Operation angeboten sein kann, obwohl der
konkrete Änderungsrequest mit seinen Policies abgelehnt wird.

### 3.4 Derselbe Pfad in den tatsächlichen Tests

`I/auth/AbschlussBerechtigungenIntegrationTest.kt:133–175` enthält die geeigneten Kontrollpaare:

- Vier repräsentative Identitäten: frischen Abschlussgraphen anlegen, Einwilligung lesen,
  booleschen Wert umkehren, PATCH mit Aufrufen/Tätigen, HTTP 200 und Wert über frischen GET nachlesen (`133–150`).
- Temporäre IDVB-Vertretung: Lesen mit Aufrufpolicy gelingt und zeigt `UPDATE_EINWILLIGUNGEN` (`153–158`).
- Derselbe gültige PATCH ohne Tätigenpolicy liefert 403 (`159–164`).
- Der komplette gelesene `EinwilligungDetailResponse` wird anschließend im gleichen berechtigten
  Kontrollkontext mit dem vorherigen DTO verglichen (`166–167`).
- Erst danach gelingt derselbe PATCH im berechtigten Kontext; ID und geänderter Wert werden
  erneut gelesen (`169–174`).

Die Vorbereitung passt den gespeicherten Vertreterkontext zur Identität an (`321–336`).
`mitIdentitaet` trennt Nutzerkennung, VB-Kontext, Issuer, vorgegebene Authorities und Realmrolle;
der SecurityContext wird nach jedem Aufruf bereinigt (`348–362`).
Der Test beweist dadurch Mutation beziehungsweise beobachtete Unverändertheit aus dem produktiven
Endpunkt, nicht lediglich eine gemockte Exception.
Er beweist nicht die Herleitung dieser Policies aus einem real ausgestellten Token.

## 4. Testverantwortungen und tatsächliche Grenzen

| Prüffläche | Konkreter Beleg | Tatsächliche Aussage | Grenze |
| --- | --- | --- | --- |
| Eigene DPL-Regelmatrix | `U/auth/AbschlussPoliciesTest.kt:11–56` | Echte Classpath-DPL und `PolicyEngine`; 15 Kombinationen aus fünf Rollen × fehlendem/`qes`/`vb-qes`-Attribut. Jede Kombination prüft Aufrufen, QES, Tätigen, VB-Unterschrift. | Direkte Attribute statt JWT-Gruppen; keine vollständige Rollenmatrix und keine vollständige Katalogvalidierung. |
| Fehlende Rolle/Provider-Konfiguration | `U/auth/AuthLibConfigurationTest.kt:32–100,103–133` | Providerwahl, Auth-Kontexte, lokaler DPL-Start, fehlende DPL schlägt fehl; leere Rollenmenge liefert keine Policies. | Kein Beleg für erreichbare/deployte ConfigMap oder produktive Issuer. |
| Außendienst-Kontext | `U/auth/AussendienstKontextPolicyTest.kt:18–66` | Positive/negative Rollenfälle; numerische Kennung allein reicht nicht. Validator prüft ausschließlich den ausgeschnittenen `kontext.aussendienst`-Block. | Der grüne Validator-Test wäre kein Nachweis der gesamten DPL. VIP-/ABSL-Rollen und STD-OS sind im Kontexttest negativ. |
| SpEL-/Methodensicherheitsanbindung | `U/auth/permissions/MethodSecurityConfigTest.kt:86–131,201–255,266–294,392–435` | Echte Spring-Proxys, Policy/Objekt-Trennung, ausgewählte produktive Controller, Kunden-/SMS-Ausnahme, Verweigerung vor dem Fachaufruf. | Repository-/Fachservice-Mocks; teils eigene Testcontroller. Kein Nachweis gespeicherter Fachwirkungen oder HTTP-Filter. |
| Reale Objektzuordnung | `I/service/AccessAuthorizationServiceV2RealIntegrationTest.kt:99–107,155–182,300–398,400–491` | Gespeicherte VB-/Vertreterkontexte, fremde Objekte, Referenzfälle, isolierte Kunden-/SMS-Zuordnung; Eigentumsprüfung kann ohne Policies positiv sein. | Direkter Serviceaufruf; beweist allein weder die Controller-Annotation noch Policyherleitung. |
| Fachliche Endpunktmatrix | `I/auth/AbschlussBerechtigungenIntegrationTest.kt:56–65,97–107,109–267,294–362` | `secure=true`, ID-/Produktstatus-/Unterschriftenvalidierung aktiv; vollständiger MVC-Kontext, echte Controller, Fachlogik und DB, Policies vorgegeben. | MockMvc wird ohne Servletfilter gebaut; Fremdsysteme/Storage verwenden Test-Mocks. Keine echte Anmeldung, Browserdarstellung oder vollständige Endpunktmatrix. |
| Tokenloser echter Request | Dieselbe Klasse `269–286` | Erst fachlicher Positivaufruf, dann HTTP an Random-Port ohne vorbereiteten Context: 403. | Dieser Test prüft nur den Status, nicht den ProblemDetail-Inhalt. |
| Filter-/HTTP-Security | `I/rest/SecurityFilterIntegrationTest.kt:79–82,170–225,227–304,306–374,625–680` | Synthetische RSA-signierte Tokens, JWKS über prozesslokales WireMock, echte auth-lib-Anbindung; ausgewählte echte HTTP-Aufrufe für ERROR-Redispatch und ProblemDetails. | Kein echter ZOB-Login; viele Endpunkte sind `SecurityTestController`. `AccessAuthorizationServiceV2` ist gemockt (`211–212`). |
| Mutationsschutz in HTTP-Suite | Dieselbe Klasse `410–470` | Bestimmte mutierende produktive Endpunkte mit reiner Lesepolicy liefern 403. | Objektzugriff wird ausdrücklich auf `true` gestubbt (`427–428`); keine erfolgreiche Mutation oder persistierte Unverändertheit in diesem Test. |

### Präzisierungen für mögliche Aussagen im Talk

- Die neue fachliche Matrix umfasst 13 parameterisierte/gewöhnliche Fälle im Quelltext,
  nicht 29 neue Testmethoden.
  Die 29 historischen Prüfaussagen verteilen sich über DPL, Fachmatrix und HTTP-Security
  (`A:.scratch/auth-tests-kotlin-spec.md:209–218`).
- Der Abruf-Test prüft dasselbe vorhandene Objekt mit QES-Policy, ohne QES-Policy und ohne
  Aufrufpolicy: 200/Flag true, 200/Flag false, 403 (`I/auth/AbschlussBerechtigungenIntegrationTest.kt:109–130`).
  Produktiv: `AbschlussControllerV2.getNewAbschluss` (`K/abschluss/controller/AbschlussControllerV2.kt:24–27`)
  und `AbschlussUseCaseService.createVermoegensberaterDTO` (`K/abschluss/service/AbschlussUseCaseService.kt:136`).
- Die QES-Fälle führen die produktive Rollenanlage bereits im gewählten Context aus und prüfen
  Initialverfahren, Authentifizierungsmethoden und Auswahloperationen nach Wechsel auf MAIL (`225–266`).
  Sie führen keinen vollständigen ESAW-/QES-Signaturprozess durch.
- Die Signaturfälle prüfen PNG und öffentlichen Status `SIGNIERT`; bei Assistenz wird die
  VB-Signatur abgewiesen, ihr Payload bleibt gleich, ein berechtigter Kontrollaufruf gelingt und
  eine Nicht-VB-Rolle darf mit denselben Assistenzpolicies unterschrieben werden (`177–222`).
  Vorbereitete Einwilligungen, FES/ELEKTRONISCH und Signaturbereitschaft sind echte Vorbedingungen (`294–313`).
- Der spezielle fachliche Guard sitzt in
  `K/antragspartner/service/SignaturUseCaseService.kt:56–76,151–157`:
  Nur wenn die **fachliche** Zielrolle `VERMOEGENSBERATER` ist, wird die VB-Unterschriftpolicy verlangt.
  `canVbEditSignatur()` ist nicht gleichbedeutend mit dieser Policy
  (`K/auth/permissions/AccessAuthorizationService.kt:104–113`).
- Der Testname „erlaubt VB Unterschrift nur VB und Vollvertretung“ ist enger als der aktuelle
  DPL-Inhalt: Der Test prüft tatsächlich diese zwei positiven Rollen und Assistenz-voll negativ
  (`I/rest/SecurityFilterIntegrationTest.kt:530–540`).
  Daraus folgt keine Ausschließlichkeit; die DPL erlaubt auch Standard-/Plus-/VIP-Vertretung und Innendienst.
- Die HTTP-Suite erwartet für `assistenz-voll` derzeit sowohl mit `derl-qes` als auch
  `derl-vb-qes` eine Ablehnung (`494–512`).
  Das ist eine dokumentierte Katalog-/Mappingabweichung des verwendeten Teststacks,
  kein positiver Nachweis für die fachlich gewünschte vererbte QES-Freigabe.

## 5. Voraussetzungen für einen späteren IntelliJ-Lauf

Es wurden keine Tests, Builds, Generatoren oder Container gestartet.
Die folgenden Voraussetzungen sind aus Dateien abgeleitet; eine live geprüfte Run-Konfiguration
oder aktuelle Laufzeitfreigabe liegt damit nicht vor.

| Voraussetzung | Dateibeleg und Konsequenz |
| --- | --- |
| Maven-Projekt und JDK | Root-POM verwendet Spring Boot `4.1.0` (`A:pom.xml:5–9`); Backend deklariert Java-Ziel `17`, Kotlin `2.3.10` (`A:backend/pom.xml:64–65`). Die CI verwendet JDK `21` (`A:.github/workflows/feature-branch.yaml:28,40`). Für die Vorbereitungsprobe SDK/Runner an diese Projekt-/CI-Konfiguration angleichen; Java-Ziel und tatsächlich verwendetes JDK auseinanderhalten. |
| Abhängigkeiten | `auth-lib-spring-mvc:2.0.1`, `auth-configmap-provider:2.1.0`, `auth-policies-integration:1.30.0` (`A:backend/pom.xml:73–75,297–311`). Internes Nexus muss erreichbar und entsprechend eingerichtet sein (`A:pom.xml:28–44`, `A:README.md:65–74`). Keine Credentials in Vortragsartefakte übernehmen. |
| Generierte APIs/Modelle | `dev` überspringt OpenAPI-Generierung (`A:backend/pom.xml:1459–1465`). README verlangt für frische Worktrees einmal `-Dskip.openapi.generation=false` (`A:tests/README.md:113–116`). Das generierte `EinwilligungenApi.kt` existiert im untersuchten A unter `backend/target/generated-sources/src/gen/kotlin/src/main/kotlin/com/dvag/abschluss/api/`; seine Aktualität wurde nicht durch einen Build bestätigt. |
| IDE-Quellwurzeln | Maven bindet `src/itest/kotlin` und `src/itest/resources` über build-helper ein (`A:backend/pom.xml:1263–1297`). IntelliJ muss nach Maven-Import diese Testquellen und die generierten Quellwurzeln kennen. |
| Arbeitsverzeichnis | Für Backend-Läufe `A/backend` verwenden (`A:tests/README.md:106`). `BaseIntegrationTest` lädt WireMock-Mappings relativ aus `../docker/wiremock/` (`I/BaseIntegrationTest.kt:41–47`); ein Root-Verzeichnis als Run-Working-Directory passt dazu nicht. |
| JUnit/Spring-Profil | Die Integrationsbasis aktiviert `itest` und einen Server auf Random-Port (`I/BaseIntegrationTest.kt:26–30`). Nicht versehentlich das normale `local`-Profil für einen Testlauf setzen. |
| Docker für Integrationstests | `TestWithDatabaseContainer` startet MSSQL über Testcontainers aus `dvagcr.azurecr.io/platform/extern/mssql:2022-latest` (`I/TestWithDatabaseContainer.kt:21–31`). Docker-Daemon und Imagezugriff sind erforderlich; die Basis richtet DB/Schema dynamisch ein (`I/DvagMssqlContainer.kt:39–44,46–93,98–112`). |
| Testressourcen | Die Rollenfixtures lesen `src/itest/resources/tarifrechner/get-tarifrechner-current-response.json`; Signaturfälle verwenden `testdata/signature.png` (`I/auth/AbschlussBerechtigungenIntegrationTest.kt:183,201,321–335`). Beide Ressourcen sind vorhanden. OpenCV wird im produktiven Validator geladen (`K/handler/validator/UnterschriftValidator.kt:42–55`). |
| Testprofil und Overrides | `application-itest.yml` hat allgemein `secure:false` (`127`) und Classpath-DPL (`367`). Die Fachmatrix überschreibt Security, Produktstatus-, ID- und Unterschriftenvalidierung explizit und stoppt Quartz-Autostart (`I/auth/AbschlussBerechtigungenIntegrationTest.kt:56–63`). Das globale Testprofil allein beweist daher keine aktive Security. |
| IntelliJ-Speicherhinweis | Repository-README nennt eine IDE-Heap-Einstellung von `-Xmx6144m` (`A:README.md:76–84`). Das ist ein vorhandener Projekthinweis, keine in dieser Recherche neu gemessene Mindestanforderung. |

Vorhandene dokumentierte Maven-Einstiege, **hier nicht ausgeführt**:

```sh
# Arbeitsverzeichnis: A/backend
mvnd -Pdev -Dtest=AbschlussPoliciesTest test
mvnd -Pdev,integration-test -Dtest=AbschlussBerechtigungenIntegrationTest test
```

Für die IntelliJ-Klassen-/Methodenwahl sind diese konkreten JUnit-Klassen die entsprechenden Ziele.
`integration-test` ist ein Maven-Profil; `itest` ist ein Spring-Profil.
Beide Maven-Testgruppen laufen über Surefire, nicht über einen aus dem Namen abgeleiteten
Failsafe-Lauf (`A:backend/pom.xml:1300–1338,1467–1474`).
Die genaue Gruppenauswahl zählt bei einem späteren Abnahmelauf; ein einzelner expliziter Testlauf
belegt keine vollständige Suite.

**Wichtige Betriebsgrenze:** Kotlin-Integrationstests benötigen Docker für die Datenbank,
aber keinen gestarteten Abschluss-/Tarifrechner-/Playwright-Gesamtstack und keinen zusätzlichen
Docker-JWT-Aussteller (`A:tests/README.md:95–116`, `I/BaseIntegrationTest.kt:37–62`).
Der gewöhnliche Docker-Browserbetrieb nutzt `secure:false`
(`A:backend/src/main/resources/application-docker.yml:11`), der native Anwendungsstart `local`
hingegen `secure:true` (`application-local.yml:4`).
Der normale App-Start verlangt laut `A:backend/README.md:20–24` Profil und Credentials;
das ist ein anderer Einstieg als die hier beschriebenen JUnit-Tests.

## 6. Ziel, Implementierung, Portierung und bekannte Quellenkonflikte

### Implementierte Teile

- Policies und Objektzugriff sind getrennt; der alte generische Permission-Evaluator ist in
  der gelesenen aktuellen Auth-Implementierung durch eigene SpEL-Ausdrücke ersetzt.
- Die Klassifikation `kontext.aussendienst` ist eine sechste, von Aktionsrechten unabhängige Policy
  (`DPL:1–19`, `K/auth/VbKontext.kt:9–17`).
  Beispielsweise ist Innendienst in den aktuellen Aktionspolicies enthalten, aber nicht in dieser
  Kontextpolicy; eine generelle Aussage „Innendienst kann alles als VB“ wäre falsch.
- Die Anwendung kann DPL-Provider beim Start wählen; keine automatische Fehler-Fallback-Logik
  ist in `AuthLibConfiguration` vorhanden (`65–77`).
  Ohne Property wäre der Parameterstandard `true`; die tatsächlich eingecheckte
  `application.yml:449` setzt jedoch `use-configmap-dpl:false`.
  Der untersuchte Anwendungsstand wählt damit ohne externen Override Classpath-DPL.

### Aktuelle Portierung, noch kein Rolloutnachweis

A:DPL und `P:policies/app-api-vp-digital-vertragsabschluss.dpl` sind bytegleich.
Beide haben SHA-256 `9cb1c76ea2816a1f80aa028d59f7850b53928ae899bcdbc5b4b81ea8e07129da`.
Im Portierungs-Checkout fehlen im gelesenen `roles-attributes.json` die tatsächlich verwendeten
Rollen `assistenz-vip`, `assistenz-absl` und `vertretung-vip`.
Die Portierungssession meldet dafür zehn `UNKNOWN_ROLE`-Validatorbefunde;
die Zahl stammt aus dem damaligen Lauf (`seq 433`), hier wurde kein Validator ausgeführt.

Die später vollständig angelegten Draft-PRs lauten laut Session `seq 653`:

| Bestandteil | PR | Lokaler Branchstand | Descriptornachweis |
| --- | --- | --- | --- |
| DPL | [544](https://github.com/dvag/auth-policies/pull/544) | P, `b9dda75a2e5ed82f7fe6140812fd250ef2ed43c8` | Im DPL-Branch stehen INT/ABN/PROD noch auf `1.0.0`. |
| INT | [545](https://github.com/dvag/auth-policies/pull/545) | `feat/WEBVP-40184-vertragsabschluss-int`, `13500657900e533015839e36d11af70a38ad5f40` | `/Users/Noah.Ruben/dev/dvag/wt-auth-policies/WEBVP-40184-int/environments/integration.desc:18` → `1.1.0`. |
| ABN | [546](https://github.com/dvag/auth-policies/pull/546) | `feat/WEBVP-40184-vertragsabschluss-abn`, `d91ef4822b58a13179cafc96351778ac0cfcacc6` | `/Users/Noah.Ruben/dev/dvag/wt-auth-policies/WEBVP-40184-abn/environments/abnahme.desc:23` → `1.1.0`. |
| PROD | [547](https://github.com/dvag/auth-policies/pull/547) | `feat/WEBVP-40184-vertragsabschluss-prod`, `628bec122375456892327b1d71d8a5b55c6e4df5` | `/Users/Noah.Ruben/dev/dvag/wt-auth-policies/WEBVP-40184-prod/environments/produktion.desc:11` → `1.1.0`. |

In diesen drei Environment-Worktrees wurden keine Änderungen an versionierten Dateien gemeldet.
PR-Zustand, Tag-Verfügbarkeit, tatsächliche ConfigMaps und Deployments wurden nicht live abgefragt.
Eine Descriptoränderung in einem Branch ist kein Beleg für aktivierte Policies in der Umgebung.

### Konflikte, die im Talk nicht ungeprüft übernommen werden sollten

1. **Fünf Policies/kein Innendienst:** `A:.scratch/WEBVP-36688-auth-lib/map.md:17–18,26`
   beschreibt einen älteren Stand.
   Aktuell stehen sechs Policies in der DPL; Innendienst ist in Aufrufen, Tätigen, QES-Regel und
   VB-Unterschrift enthalten (`DPL:33,46,60,68`).
2. **`hasPolicy` ohne Präfix:** `A:.scratch/WEBVP-36688-auth-ausdruecke/implementation.md:17`
   ist gegenüber der aktuellen Funktion veraltet.
   Der Code prüft unverändert die Authority mit `POLICY_` und die Konstanten liefern dieses Präfix.
3. **Grundberechtigung innerhalb des Objektzugriffs:** Die frühere Sessionaussage `seq 39`
   ist durch spätere Korrektur und Implementierung überholt.
   Aktuell ist `hasAccessToAbschluss` policyfrei; die gemischte Annotation enthält den
   expliziten Policy-/Kunden-/SMS-Ausdruck.
4. **Verhaltensgleichheit:** Die Vereinheitlichung der alten 16 VB-Objektprüfungen auf den
   strengeren Vertreterkontext war ausdrücklich als Änderung bestätigt, nicht als reine Umbenennung
   (`A:.scratch/WEBVP-36688-auth-ausdruecke/issues/01-pruefungen-zuordnen.md:46–58`).
   Der lokale Umsetzungsbericht nennt die fachliche Abnahme dieser Stellen weiter offen (`implementation.md:74–78`).
5. **`vb-qes` „fehlt zentral“:** Der aktuelle Portierungs-Katalog enthält `vb-qes` bereits
   (`P:policies/roles-attributes.json:448–472`).
   Die alte Aussage darf nicht pauschal auf diesen Katalog übertragen werden.
   Gleichzeitig pinnt der Abschluss `auth-policies-integration:1.30.0`, und der HTTP-Test erwartet
   weiterhin die dokumentierte Assistenz-Ablehnung.
   Die ausgelieferte Ressource dieses Artefakts wurde nicht per JAR untersucht;
   ein erfolgreicher echter Mapping-/Tokenpfad ist daher weiterhin nicht belegt.
6. **Katalogprüfung vollständig grün:** Der Außendienst-Test validiert nur seinen Teilblock.
   Er widerlegt die drei unbekannten Rollen in den übrigen Aktionspolicies nicht.
7. **Aktuelle Gesamtabnahme:** Die Zahlen aus T und der lokale historische Umsetzungsbericht
   beziehen sich auf unterschiedliche Stände.
   Der Bericht nennt unter anderem einen damals fehlschlagenden Gesamt-Unit-Lauf und fehlende
   vollständige Systemabnahme (`implementation.md:39–78`).
   Ohne aktuellen Lauf wird weder behauptet, dass diese Fehler heute noch bestehen, noch dass A vollständig grün ist.
8. **Alter zentraler Checkout:** L enthält lokal noch einen anderen, älteren Policyzuschnitt:
   `assistenz-min` beim Aufrufen, kein Innendienst und nur die früheren fünf Policies.
   Dieser lokale Diff ist keine Alternative zur aktuellen bytegleichen Portierung P.

Die Wissensnotiz `knowledge/DVAG Wissen/integrations/dpl-auth-policy-engine.md` diente nur als Einstieg.
Ihre historischen Repositorynamen/Katalogzählungen wurden nicht als aktueller Implementierungsstand übernommen.

## 7. Kandidaten und Tradeoffs für das anschließende HITL-Ticket

| Kandidat | Konkret aufschlagbare Kette | Stärken | Erklärbedarf/Tradeoff |
| --- | --- | --- | --- |
| Einwilligung lesen/ändern | `DPL:21–46` → `EinwilligungenController:24–35` → `MethodSecurityConfig:45–51` → `AccessAuthorizationServiceV2:56–80` → `EinwilligungUseCaseService:82–119` → Fachtest `133–175` | Sichtbare Policy-/Objektgrenze, echte Mutation, eindeutiger Negativfall mit Readback und Kontrolländerung. | Gemischte Kunden-/SMS-Zugänge und angebotene `allowedOperations` müssen sauber erklärt werden; DB-Start nötig. |
| QES-Regel und Flag | `AbschlussPoliciesTest:16–56` → `DPL:48–60` → `BerechtigungRolleService:64–71` → Abruf-Test `109–130`; optional Rollenanlage-Test `225–266` | Kompakte direkte Regelmatrix; fehlendes Schulungsrecht führt bei erlaubtem Abruf zu false statt pauschal 403. | Nicht als echte Tokenvererbung darstellen; Rollenanlage erhöht fachlichen Kontextbedarf deutlich. |
| Eigentumsgrenze | `AccessAuthorizationServiceV2:56–80` → `AbschlussRepository:16–42` → Objekt-IT `99–107,155–182` | Gleiche Policies reichen für fremde Objekte nicht; policyfreie Objektprüfung nachvollziehbar. | Direkter Service-IT ersetzt nicht den HTTP-/Controller-Nachweis; Spezialfall Referenzabschluss kann vom Einstieg ablenken. |
| VB-Unterschrift/Assistenz | `AntragspartnerController:92–102` → `SignaturUseCaseService:56–76,151–157` → Fachtest `177–222,294–313` | Sicherheitsrolle versus fachliche Rolle; Policy als Input eines objektabhängigen Guards; gespeichertes PNG/Status. | Mehrere Voraussetzungen und Signaturbegriffe, OpenCV und zusätzliche Vorbereitung; kein vollständiger ESAW-Prozess. |
| HTTP-Fehlergrenze | `SecurityConfiguration:144–161,227–252` → `SecurityFilterIntegrationTest:227–269,625–645` | Zeigt tatsächlichen HTTP-/ProblemDetail-Vertrag und weshalb MockMvc allein ERROR-Redispatch nicht abdeckt. | Viele Testcontroller und gemockter Objektzugriff; Gefahr, Library-/Filterdetails statt eigener Fachlogik in den Mittelpunkt zu stellen. |
| Kontext ist kein Aktionsrecht | `DPL:1–19` → `VbKontext:9–17` → `AussendienstKontextPolicyTest:18–66` | Aktueller zusätzlicher Anwendungsfall einer Policy; numerische Kennung ist kein Rollenbeweis. | Zweite Policy-Kategorie und zentrale Kataloglücken erhöhen den Begriffsumfang für Einsteiger. |

Die Auswahl, Reihenfolge, Tiefe und der Anteil live ausgeführter Tests bleiben beim HITL-Ticket.
Als Vorbereitungskandidaten eignen sich Breakpoints an Annotation/SpEL, Objektservice und dem
jeweiligen Test-Readback; als Rückfallebene der Quelltext derselben Assertions.
Ein konkreter getesteter Demo-Lauf oder ein frischer Fallback-Testreport muss später erst erzeugt werden.

## Answer

Die Abschluss-Integration liefert einen belegten Pfad von der DPL-Aktionsregel über eigene
SpEL-Ausdrücke, gespeicherte Objektzuordnung und fachliche Guards bis zu nachlesbaren Änderungen.
Die stärksten vorhandenen Kontrollpaare stehen in der fachlichen Einwilligungs- und Signaturmatrix;
die DPL- und HTTP-Suiten ergänzen jeweils andere Nachweise.
Die Recherchefrage ist ausreichend beantwortet, um den IntelliJ-Rundgang im HITL-Ticket auszuwählen.

Offen bleiben die didaktische Auswahl, eine aktuelle Laufprobe in IntelliJ, der reale
Token-/Katalogpfad für vererbtes QES, die fachliche Abnahme der vereinheitlichten Vertreterzugriffe
und der tatsächliche zentrale Rollout.
Diese Lücken sind ausdrücklich keine durch Testnamen oder ältere grüne Sessionberichte ersetzten Nachweise.
