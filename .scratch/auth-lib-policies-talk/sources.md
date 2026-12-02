# Quellen für Auth-Lib, Policies und Abschluss

Grundrecherche: 2026-10-12; IntelliJ-Quellenstand aktualisiert am 2026-10-19.
Dieser Index nennt Recherche-Einstiege; die belegten Ergebnisse stehen in den Antworten zu
[Berechtigungsmodell: Begriffe, Rollen und Attribute belastbar erklären](issues/01-berechtigungsmodell.md),
[Auth-Lib aus Anwendungssicht: den Weg zur Autorisierungsentscheidung erklären](issues/02-auth-lib-nutzung.md)
und [Abschluss als Beleg: Implementierung und Teststrategie nachvollziehen](issues/03-abschluss-implementierung-tests.md).
Die dort zitierten Session-Nachrichten wurden tatsächlich gelesen und spätere Korrekturen berücksichtigt.

## Repositories und lokale Planungen

- Auth-Lib: `/Users/Noah.Ruben/dev/dvag/auth-lib`, Einstieg `jvm/README.md`.
- Zentrale Policies und Rollenmodell: `/Users/Noah.Ruben/dev/dvag/auth-policies`, insbesondere `policies/roles-attributes.json` und `policies/app-api-vp-digital-vertragsabschluss.dpl`.
- Aktuelle Policy-Portierung: `/Users/Noah.Ruben/dev/dvag/wt-auth-policies/WEBVP-40184-policies`.
- Policy Engine: [Quellstand von Release 2.0.1](https://github.com/dvag/auth-policy-engine/tree/dc6425b2f988d492d49896e05d943da6ab3b8585); für die Modellrecherche lesend über GitHub geprüft.
- Aktueller Abschluss-Checkout für IntelliJ: `/Users/Noah.Ruben/dev/dvag/wt-abschluss/develop`; geprüfte Stationen und lokale Abweichungen im [IntelliJ-Quellenstand](assets/intellij-quellenstand.md).
- Historischer Eventfeed-Migrationsstand: Commit `b47373996337687ab999d13a633fcf8265124101`; Vergleich und Quellen in [Migrationsgrenzen](assets/migrationsgrenzen.md). Der damalige Eventfeed-Worktree existiert inzwischen nicht mehr; finale Regel und Tests sind am 19.10. im geprüften `develop`-Stand enthalten, siehe [IntelliJ-Quellenstand](assets/intellij-quellenstand.md).
- Historische Abschluss-Integration: `/Users/Noah.Ruben/dev/dvag/wt-abschluss/WEBVP-36688-use-auth-lib`; dieser Worktree existiert seit dem Abgleich am 13.10. nicht mehr. Die Grundrecherche hält ihren damaligen Commit und Quellenstand fest.
- Ergänzender Test-Worktree: `/Users/Noah.Ruben/dev/dvag/wt-abschluss/WEBVP-36688-auth-tests-integration`.
- Sperrvermerk-Planung: `/Users/Noah.Ruben/dev/dvag/wt-abschluss/WEBVP-39658-sperrvermerk-policies`.

### Quellen der Abschluss-Integration

Die Planungsdateien wurden im damaligen Integrations-Worktree gelesen.
Die für den Rundgang benötigten Code- und Testdateien sind inzwischen im oben genannten
`develop`-Checkout erneut geprüft; alte lokale Planungspfade sind dort nicht automatisch vorhanden.

- `.scratch/WEBVP-36688-auth-lib/map.md`: Integrationsentscheidungen.
- `.scratch/WEBVP-36688-auth-ausdruecke/map.md`: Policy-Prüfung und konkreter Objektzugriff.
- `.scratch/auth-tests-kotlin-spec.md`: Spezifikation der Kotlin-Autorisierungstests.
- `.scratch/wayfinder/auth-tests-kotlin/map.md`: Testentscheidungen; die Ablösung des zusätzlichen Playwright-/Docker-JWT-Ansatzes ist in der Abschluss-Recherche mit Sessionstellen belegt.
- `backend/src/main/kotlin/com/dvag/abschluss/auth`: Anwendungseinbindung.
- Aktuelle lokale DPL: `backend/src/main/resources/dpl-resources/app-api-vp-digital-vertragsabschluss-local.dpl`; historischer Dateiname und Zeilenstände stehen in den datierten Recherche-Assets.
- `backend/src/test/kotlin/com/dvag/abschluss/auth/AbschlussPoliciesTest.kt`.
- `backend/src/test/kotlin/com/dvag/abschluss/auth/AussendienstKontextPolicyTest.kt`.
- `backend/src/itest/kotlin/com/dvag/abschluss/auth/AbschlussBerechtigungenIntegrationTest.kt`.

### Innerhalb der Sperrvermerk-Planung

- `.scratch/wayfinder/WEBVP-39658-sperrvermerke/map.md`.
- `.scratch/wayfinder/WEBVP-39658-sperrvermerke/assets/fremdkontext-attributmodell.md`.
- Fachliche Primärdefinition: `/Users/Noah.Ruben/Downloads/Definition und Mapping der fachlichen Rollen & Attribute.md`, Version 20; in der Modellrecherche geprüft.

## Aktive Wissensnotizen

Unter `/Users/Noah.Ruben/dev/pers/tools/.agentfiles/knowledge/`:

- `DVAG Wissen/integrations/dpl-auth-policy-engine.md`.
- `DVAG Wissen/integrations/oauth-oidc-zub-begriffe.md`.
- `working-style/repositories/wt-abschluss.md` für anwendungsbezogene Arbeitsregeln.

Die Notizen sind Einstiegspunkte; korrigierte historische Katalogzählungen stehen mit
Primärbelegen in der Modellrecherche.

## Frühere Sessions

| Titel | Session-ID | Datum / Schwerpunkt |
| --- | --- | --- |
| Prüfung, ob PermissionEvaluator durch Policies ersetzt werden kann | `ses_f7105af66ffecZoC8PpFz4DeBx` | 2026-09-11; Modellgrenzen |
| Policy-Zuweisung für Nutzer nachvollziehen | `ses_f1370ce17ffe2S1H6vJqnD7A3D` | 2026-09-29; Nutzerperspektive |
| Check DPL role equivalences | `ses_f08a1a3afffe1NGb2xj14xPh3p` | 2026-10-01; Rollen |
| VB-QES im DVAG-Erlaubniskatalog ergänzen | `ses_eefb966dfffeWfftJoTa0twDo9` | 2026-10-06; Erlaubnisse |
| Architekturentscheidung: Token-Nutzung per Library oder WireBlock (fork #1) | `ses_eef158a2cffettMIFcy3ZV16z2` | ab 2026-10-06; Testentscheidungen |
| DPL-Regelmatrix implementieren | `ses_ee55c2e55ffe9R4S0Zm66mW5Ts` | 2026-10-08; Tests |
| VB-Kontext bei Anmeldung mit Auth-Lib erkennen | `ses_edf751488ffegDBoOnnVMVRIUV` | 2026-10-09; Anwendungskontext |
| WEBVP-39658 ticket and handout comparison | `ses_ed129a313ffeXPbAKnnPm9A4zZ` | 2026-10-12; Sperrvermerke |
| DPL-Policies nach auth-policies portieren – je Änderung eigener PR (fork #1) | `ses_ed1063f88ffed9rW6nYSBF6TKJ` | 2026-10-12; Policy-Portierung |
| Fixing branch PR after previous attempt | `ses_ecb571840ffelMKK2laBHQS1FI` | 2026-10-13; Eventfeed-Client-Permission, Modellgrenze und spätere Einschränkung auf Dispatcher-Kennung |

### Zugriff

SQLite-Datenbank: `/Users/Noah.Ruben/.local/share/opencode/opencode.db`.
Nur lesend öffnen, etwa mit `sqlite3 -readonly`.
Aktuelle Metadaten liegen in `session_v2`, Nachrichten in `session_message`,
verbunden über `session_id` und sortiert nach `seq`.
Nutzertext liegt unter JSON `$.text`, Assistenztext in Text-Einträgen von `$.content[]`.
Vor eigenen Abfragen das tatsächliche Schema prüfen.
Gezielt Gesprächsaussagen lesen; keine vollständigen Tool-Payloads, Zugangsdaten oder JWTs exportieren.
Historische Worktree-Pfade können inzwischen fehlen.

## Offene Quellenlücken

- Sperrvermerk-Planung und zentrale Katalogdefinition belegen nicht die tatsächliche Gruppenbereitstellung oder den Rollout.
- Geladene Policy-Ressourcen einer laufenden Abschluss-Umgebung und aktueller Deploymentstand sind nicht nachgewiesen.
- Historische Testberichte ersetzen keine aktuelle IntelliJ-Laufprobe; die Recherche hat keine Tests ausgeführt.
- Offene fachliche Ausnahmen und Unterschiede zwischen Zieldefinition und Katalog stehen im Modell-Asset; sie sind keine stillschweigend getroffenen Produktentscheidungen.
