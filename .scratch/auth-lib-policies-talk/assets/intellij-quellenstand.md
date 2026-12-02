# IntelliJ-Einstiegspunkte: Einwilligung und QES

Lesender Quellenabgleich vom 13.10.2026 für
[IntelliJ-Rundgang: einen Abschluss-Pfad samt Tests auswählen](../issues/05-intellij-rundgang.md).
Diese Fundstellen ergänzen die Recherche vom 12.10.; Reihenfolge und Live-Ausführung
werden im Entscheidungsticket festgelegt.

## Aktualisierung vom 19.10.2026

Der erneute lesende Abgleich erfolgte in `wt-abschluss/develop` auf Commit
`0866420acfc08de2b761cbc14236b77c78a3f7d0`.
Keine versionierten lokalen Änderungen wurden gemeldet.
Der Eventfeed-Worktree existiert nicht mehr; seine finale Policy und Tests sind inzwischen
ebenfalls in `develop` vorhanden.
Ein Checkoutwechsel für die drei Beispiele ist nicht mehr erforderlich.

Die folgenden aktuellen Fundstellen ersetzen die abweichenden Angaben des historischen
Abgleichs vom 13.10. weiter unten:

- DPL: `backend/src/main/resources/dpl-resources/app-api-vp-digital-vertragsabschluss-local.dpl`; Aufrufen 21–32, Tätigen 34–44, QES 79–90, Eventfeed 103–106.
- `backend/pom.xml:75`: `auth-policies-integration:1.87.0`.
- `AbschlussPoliciesTest.kt`: 21 Kombinationen einschließlich STD-OS. Direkte Engine-Eingaben 48–50, Assertions 53–59; VB ohne/mit `qes` weiterhin 18–19, Assistenz mit `qes`/`vb-qes` nun 31–32.
- Die ausgewählten Einwilligungs- und QES-Flag-Integrationstests in `AbschlussBerechtigungenIntegrationTest.kt:109–175` sind unverändert. Vorgegebene Authorities 348–355, MockMvc ohne Servletfilter 97–100.
- `SecurityFilterIntegrationTest.kt:559–575`: Dispatcher mit und ohne alte Client-Permission erhält Zugriff auf ein publiziertes ungesperrtes Event.
- `SecurityFilterIntegrationTest.kt:577–590`: Andere Service Accounts werden mit und ohne alte Client-Permission abgewiesen.
- `SecurityFilterIntegrationTest.kt:592–605`: Dispatcher-Kennung ohne Service-Account-Rolle genügt ebenfalls nicht. Synthetische signierte Tokens mit getrennten Rollen-/Kennungs-/Client-Permission-Eingaben stehen in 708–736.
- Die Assistenz-QES-Erwartung ist inzwischen korrigiert: `derl-qes` → 403, `derl-vb-qes` → 200 (`SecurityFilterIntegrationTest.kt:500–518`). Die frühere gegenteilige Erwartung ist historisch.

Die direkte DPL-Matrix benötigt selbst keine Spring-/Docker-/Token-Infrastruktur.
Die Integrationstests laufen als JUnit-Tests aus IntelliJ mit Spring, prozesslokalem WireMock
und MSSQL über Testcontainers, nicht gegen einen separat gestarteten Docker-Anwendungsstack.
Der Docker-Daemon und Imagezugriff bleiben technische Voraussetzungen für Testcontainers.
Aktuelle Laufzeitmessungen oder erfolgreiche Ausführungsnachweise der gewählten Fälle
liegen aus dieser Recherche nicht vor.
Es wurden keine Tests, Builds oder Container gestartet.

## Historischer Checkoutstand vom 13.10.2026

- Root: `/Users/Noah.Ruben/dev/dvag/wt-abschluss/develop`.
- Branch: `develop`; Commit: `af66caa4bd00a2dd54339cdf88730c563aac6777`.
- Der bisher referenzierte Worktree `WEBVP-36688-use-auth-lib` existiert nicht mehr.
- Die hier relevanten versionierten Implementierungs- und Testdateien sind gegenüber `d78b01b3f` unverändert; die angegebenen Zeilen wurden erneut geprüft.
- Die lokale DPL enthält zusätzlich `abschluss.dvag-event-zugreifen` für `service-account` in Zeilen 73–74. Aufrufen, Tätigen und QES sind unverändert.
- Der frühere Branchref besteht bei `d0f0ae9d257f260cf6288295e32283340386dcb6` weiter, hat aber keinen eigenen Checkout.

Alle folgenden Pfade sind relativ zu diesem Root.
`K/` steht für `backend/src/main/kotlin/com/dvag/abschluss/`,
`U/` für `backend/src/test/kotlin/com/dvag/abschluss/`,
`I/` für `backend/src/itest/kotlin/com/dvag/abschluss/`.

## Implementierungsstationen

| Station | Datei / Symbol / Zeilen | Aussage |
| --- | --- | --- |
| Library einbinden | `K/auth/AuthLibConfiguration.kt`, `dvagAuthConfigurationProperties`, 34–48 und 65–76 | ZOB verwendet `PolicyProcessor`; hier werden Auth-Kontexte und Provider konfiguriert. |
| Regeln | `backend/src/main/resources/dpl-resources/app-api-vp-digital-vertragsabschluss.dpl`, Aufrufen 21–33, Tätigen 35–46, QES 48–60 | Rollenbasierte Aktionspolicies gegenüber Rolle plus `dvag-erlaubnisse = qes`. |
| Einwilligung | `K/antragspartner/controller/EinwilligungenController.kt`, `getRollenEinwilligungen` 24–28, `patchRollenEinwilligungen` 31–35 | Aufrufen beziehungsweise Tätigen plus Objektzugriff; Kunden-/SMS-Zugang ausdrücklich berücksichtigt. |
| Ausdrücke | `K/auth/permissions/MethodSecurityConfig.kt`, `AbschlussSecurityExpressions.hasPolicy` 45, `isKundenOderSmsZugang` 47, `hasAccessToAbschluss` 51 | Getrennte Policy- und Objektprüfung. Das eigene `hasPolicy` erwartet die vollständige `POLICY_`-Authority. |
| Objektzuordnung | `K/auth/permissions/AccessAuthorizationServiceV2.kt`, `checkAccessByAbschlussId` 26–34, `vbAuth` 56–64 | Issuer, VB-Kontext und gegebenenfalls Vertreterkennung gegen gespeicherte Zuordnung prüfen. |
| Abschlussabruf | `K/abschluss/controller/AbschlussControllerV2.kt`, `getNewAbschluss` 24–27 | Aufrufpolicy plus Objektzugriff; QES ist keine Voraussetzung für den Abruf. |
| QES-Ergebnis verwenden | `K/abschluss/service/AbschlussUseCaseService.kt`, `getAbschluss` 65–82, `createVermoegensberaterDTO` 136; `K/auth/rollen/BerechtigungRolleService.kt`, `hasQesKundenidentifikationVorOrtPermission` 64–71 | Die vorhandene QES-Authority bestimmt das Schulungsflag. |
| DTO-Feld | `K/vermoegensberater/mapper/VermittlerMapper.kt`, `toVermoegensberaterMitarbeiterDTO` 7–12 | Übernahme in `gueltigeQesSchulungVorhanden`. |

Die Konstanten mit vollständigen Policy-Authorities stehen in
`K/auth/rollen/BerechtigungRolleService.kt:12–14`.
`backend/src/main/resources/application.yml:449` setzt `use-configmap-dpl:false`.

## Teststationen

### Herleitung der Policies

`U/auth/AbschlussPoliciesTest.kt`:
**„vergibt Abschlussberechtigungen nach Sicherheitsrolle und QES-Erlaubnis“**.

- Echte Classpath-DPL: 11–14.
- VB ohne Erlaubnis beziehungsweise mit `qes`: 18–19.
- Direkte Rollen-/Attribut-Eingaben: 42–45.
- Assertions zu Aufrufen, QES und Tätigen: 47–53.
- Beide VB-Fälle behalten Aufrufen und Tätigen; die QES-Policy unterscheidet sich.

Optionale Assistenznachfrage: `assistenz-std` ohne Erlaubnis, mit `qes` und mit `vb-qes`
steht in 27–29; nur `vb-qes` erfüllt hier die QES-Regel.
Das sind direkte DPL-Eingaben, kein Nachweis tatsächlicher Tokenvererbung.

### Verwendung der Policy-Ergebnisse

Alle folgenden Tests stehen in `I/auth/AbschlussBerechtigungenIntegrationTest.kt`.

| Tatsächlicher Testname | Kontrollpaar und Assertions |
| --- | --- |
| `Tätigenpolicy erlaubt das Speichern einer Einwilligung` | 133–150: Policies 137, erfolgreicher PATCH 143–144, gespeicherter geänderter Wert im frischen GET 146–149. |
| `Temporäre IDVB-Vertretung darf lesen aber keine Einwilligung ändern` | 152–175: Lesen 155–158, PATCH ohne Tätigen → 403 in 163–164, unveränderter Readback 166–167, berechtigter Kontroll-PATCH und geänderter Wert 169–174. |
| `Abschlussabruf prüft Aufrufpolicy und liefert das QES-Schulungsrecht` | 109–130: dasselbe Objekt mit Aufrufen plus QES → 200/Flag `true` in 121–124; mit Aufrufen ohne QES → 200/Flag `false` in 126–128; ohne Aufrufpolicy → 403 in 130. |

Der QES-Abruf verwendet standardmäßig VB (`aufrufen:344`, `mitIdentitaet:348`).
Die Authorities werden direkt gesetzt (350–355).
Die DPL-Matrix belegt die Herleitung, diese Integrationstests die Verwendung der Ergebnisse.
MockMvc läuft ohne Servletfilter (97–100), die Fachmatrix aktiviert Methodenabsicherung
und fachliche Guards ausdrücklich (56–63).

## Dateibelegte Laufvoraussetzungen

- Arbeitsverzeichnis `develop/backend`: `tests/README.md:106`; WireMock lädt relativ aus `../docker/wiremock/` (`I/BaseIntegrationTest.kt:41–45`).
- Maven-Import muss `src/itest/kotlin` und `src/itest/resources` einbinden (`backend/pom.xml:1275,1289`).
- `dev` überspringt OpenAPI-Generierung; die README nennt für frisch zu erzeugende Quellen `-Dskip.openapi.generation=false` (`tests/README.md:113–116`).
- Integrationstests verwenden Spring-Profil `itest`, Random-Port und Testcontainers (`I/BaseIntegrationTest.kt:26–30`).
- MSSQL-Testcontainer: `I/TestWithDatabaseContainer.kt:21–30`; Docker-Daemon und Zugriff auf das private Image sind erforderlich.
- Java-Ziel 17: `backend/pom.xml:64`; CI-JDK 21: `.github/workflows/feature-branch.yaml:28,40`.
- `integration-test` ist ein Maven-Profil, `itest` ein Spring-Profil; dokumentierte Einstiege stehen in `tests/README.md:109–114`.

Es wurden keine Tests, Builds oder Container gestartet und keine Quellen verändert.
Die Quellenprüfung ersetzt keine aktuelle Laufprobe.
