# Migrationsgrenzen: Client-Permission und Eventfeed-Policy sind nicht gleichwertig

Recherche: 13. Oktober 2026, rein lesend an Sessions und Quellenrepositories.
Grundlage ist die vom Nutzer ausdrücklich genannte Diskussion, nicht eine Ableitung aus den
bisherigen Einwilligungs-/QES-Beispielen.

**Ergebnis:** Gemeint ist der Abschluss-Eventfeed.
Die alte Client-Permission `permission.ki.abschluss.lesen` und eine DPL-Freigabe anhand von
Realm-Rolle und Nutzerkennung entscheiden nach unterschiedlichen Merkmalen.
Im vorhandenen Standard-PolicyProcessor fehlt die Client-Permission als DPL-Eingabemerkmal.
Deshalb ist ihre unveränderte Ablösung durch die diskutierte DPL-Regel keine reine Umbenennung.
Die spätere Einschränkung auf den Dokument-Dispatcher reduziert die pauschale Service-Account-Freigabe,
stellt aber ebenfalls keine allgemeine Äquivalenz zur alten Permission her.

## 1. Genau zugeordnete Session und Quellenstand

Die Titelsuche in der read-only geöffneten `~/.local/share/opencode/opencode.db` findet genau
einen passenden aktuellen Eintrag:

- Titel: **Fixing branch PR after previous attempt**.
- Session: `ses_ecb571840ffelMKK2laBHQS1FI`, Gespräch vom 13.10.2026.
- Verzeichnis: `/Users/Noah.Ruben/dev/dvag/wt-abschluss/WEBVP-36688-eventfeed-auth`.
- `parent_id` und `fork_session_id` sind leer.
- Die gleichnamige Legacy-Suche in `session` liefert keinen weiteren Treffer.
- Ein zugehöriger Recherche-Unteragent heißt „Find eventfeed auth adopters“,
  `ses_ecb0dfcc7ffeUbrvfjZV05wQgf`; die hier ausgewerteten Nutzerentscheidungen stammen aus der Hauptsession.

Die Session verweist in `seq 154` auf den früheren Reviewversuch
`ses_ecc3939ffffe2e6crI4pX02wid` („Reviewing WEBVP-36688-eventfeed-auth PR“).
Der konkrete Migrationsdialog beginnt jedoch in der gesuchten Hauptsession bei `seq 408` und
führt dort bis zur abschließenden Kennungsliste und Commitfreigabe.
Damit ist die Zuordnung durch Verzeichnis, konkrete Eventfeed-Konfiguration und Gesprächsinhalt belegt.

Nachfolgende Pfadkürzel:

| Kürzel | Repository/Checkout | Branch und geprüfter Commit | Arbeitskopie |
| --- | --- | --- | --- |
| A | `/Users/Noah.Ruben/dev/dvag/wt-abschluss/develop` | `develop`, `af66caa4bd00a2dd54339cdf88730c563aac6777` | DPL lokal verändert; `target/resume.properties` unversioniert. |
| E | `/Users/Noah.Ruben/dev/dvag/wt-abschluss/WEBVP-36688-eventfeed-auth` | `fix/WEBVP-36688-eventfeed-auth`, `b47373996337687ab999d13a633fcf8265124101` | Sauber. Dieser zusätzliche vorhandene Checkout gehört unmittelbar zur gesuchten Session. |
| P | `/Users/Noah.Ruben/dev/dvag/wt-auth-policies/WEBVP-40184-policies` | `feat/WEBVP-40184-vertragsabschluss-policies`, `f0b179f6b44cc90f78da81499fb31a578d57d6e3` | Sauber. |
| L | `/Users/Noah.Ruben/dev/dvag/auth-lib` | `develop`, `1a7ccb73f05e6e50a0b4b8e764d9699f6efb7863` | Sauber. Die unten verwendeten vier Kotlin-Dateien sind identisch zum Tag `2.0.1`, Commit `96a41ae1d3aadf8f40a6a52e57925484eabc4f95`. |

`DPL` meint jeweils `backend/src/main/resources/dpl-resources/app-api-vp-digital-vertragsabschluss.dpl`.
`IT` meint `backend/src/itest/kotlin/com/dvag/abschluss/rest/SecurityFilterIntegrationTest.kt`.
`LIB/` meint unter L `jvm/core/src/main/kotlin/com/dvag/auth/lib/core/`.
Die lokalen `.scratch/research`-Notizen sind zeitgebundene Rechercheberichte, keine versionierten
Bestandteile des jeweiligen HEAD.

## 2. Tatsächlicher Entscheidungsverlauf mit späteren Korrekturen

Alle `seq`-Angaben beziehen sich auf `ses_ecb571840ffelMKK2laBHQS1FI`.
Es wurden Nutzer-/Assistenztexte ausgewertet, keine vollständigen Tool-Payloads oder Tokens exportiert.

| Stellen | Inhalt und Status |
| --- | --- |
| `408, 656, 700` | Nutzer fragt nach der konfigurierten `ROLE_<client>:permission...`-Authority. Ergebnis: auth-lib erzeugt dieses Format aus `resource_access`; die Eventfeed-Lib kann bereits `POLICY_…`-Authorities prüfen. Das Problem ist nicht fehlende Policy-Unterstützung der Eventfeed-Lib. |
| `711, 791` | Nutzer hinterfragt die hart verdrahtete Permission. Assistent korrigiert die Einordnung: Die Formatkorrektur ist ein Kompatibilitätsfix und lässt die alte Berechtigungsentscheidung bestehen. |
| `802, 837` | Eine fachliche Policy mit `service-account` und `nutzer-kennung` wird erklärt. Ausdrückliche Grenze: Client-Rollen werden separat als Authorities bereitgestellt; der Standard-PolicyProcessor erhält sie nicht als DPL-Bedingung. |
| `848, 901` | Nutzer verweist auf andere Anwendungen ohne Consumerliste. Assistent nimmt die pauschale Bewertung „zu breit“ zurück: `service-account ()` kann ein bewusst gewähltes Zielmodell sein, ist aber nicht nachweislich derselbe Berechtigtenkreis wie die alte Permission. |
| `1140–1153, 1250–1251` | Nutzer wählt zunächst eine eigene fachliche Eventfeed-Policy; ihr bestätigter Name wird `app-api-vp-digital-vertragsabschluss.abschluss-dvag-event-feed.ereignisse-lesen`. Erste Regel: `service-account ()`. |
| `1500, 1536–1624` | Dieser Zwischenstand wird implementiert und freigegeben committet/gepusht: Abschluss `a61b21994`, zentrale Policies `1826867`. Tests erlauben Service Accounts mit und ohne alte Permission und sperren andere Rollen trotz Permission. |
| `1635, 1652, 1663` | Nutzer fragt ausdrücklich, wie die Zulässigkeit des Wechsels zu prüfen ist. Die Antwort enthält die Vergleichsmatrix mit neu erlaubten und neu ausgeschlossenen Aufrufern; auf Nutzerwunsch wird sie in die PR-Beschreibung aufgenommen. Vollständige IAM-Zuweisungen bleiben ungeprüft. |
| `1707, 1730` | Frage nach einem Kataloggegenstück zu `ki.lesen`. Ergebnis: kein entsprechendes Merkmal; für `service-account` ist nur `nutzer-kennung` zugelassen. Gesetzliche Erlaubnisse, DVAG-Schulungen und Sondererlaubnisse sind keine gleichbedeutenden Ersatzwerte. |
| `1758–1759` | **Spätere entscheidende Einschränkung:** Nutzer verlangt die Policy nur für die beobachtete Dispatcher-Nutzerkennung. Die pauschale Service-Account-Freigabe ist ab hier überholt. |
| `1838, 1931` | Zusätzlich INT/ABN prüfen. Ergebnis: nur ein identifiziertes Konto, aber drei INT-Requests ohne aufgezeichnete Kennung; zwei davon bleiben unzugeordnet. |
| `1942, 1970` | Nutzer verlangt vorbeugend `ANY-OF` mit Liste statt Einzelvergleich. |
| `1992, 2037–2038, 2069, 2151` | Commit-/Push-/PR-Freigabe, ausdrücklicher Wunsch nach korrekt beschriebenem Consumerbefund und lokaler DPL-Kopie. Final gemeldet: E `b47373996`, P `f0b179f`, sieben Eventfeed-Testfälle bestanden. Das ist ein historischer Laufbericht, kein hier wiederholter Test oder Deploymentnachweis. |

Die Session enthält somit eine **abgelöste Zwischenentscheidung** und eine später implementierte
Einschränkung.
Ein Talk, der nur `service-account ()` als Endergebnis dieser Diskussion zeigt, wäre veraltet.

## 3. Technische Grenze des aktuellen Modells

### Client-Rolle und Policy-Eingaben sind unterschiedliche Datenwege

`L:LIB/processor/ClientRolesProcessorImpl.kt:39–48` liest `resource_access` und erzeugt:

```text
ROLE_app-api-vp-digital-vertragsabschluss:permission.ki.abschluss.lesen
```

Der Namensbestandteil `permission.*` wird dabei nicht besonders interpretiert.
Dieser Prozessor gehört zu den Standardprozessoren
(`L:LIB/processor/ProcessorFactory.kt:60–70`).

`L:LIB/processor/policy/PolicyProcessorImpl.kt:53–67` arbeitet dagegen mit:

1. Gruppen → modellierte Attribute (`125–131`).
2. VB-/Nutzerkennung → zusätzliche Attribute (`82–90`).
3. `realm_access` → bekannte Sicherheitsrollen (`61`, `103–105`).
4. Auswertung dieser Rollen und Attribute → `POLICY_…`-Authorities (`62–66`).

Die vorhandenen `grantedAuthorities` oder Client-Rollen gehen nicht als Argument in
`getAllowedPolicies(roles, attributes)` ein.
`JWTClaimsReader` trennt `getRealmAccess` und `getResourceAccess` ausdrücklich
(`L:LIB/jwt/JWTClaimsReader.kt:47–49,82–91`).
`nutzer-kennung` stammt aus `preferred_username` (`158–166`).

Der gelesene zentrale Katalog bestätigt für `service-account` ausschließlich
`allowed-attributes: ["nutzer-kennung"]`
(`P:policies/roles-attributes.json:336–343`); die Attributdefinition steht in `514–518`.

**Konkreter Ununterscheidbarkeitsfall:** Zwei ansonsten gleiche gültige Dispatcher-Tokens
haben dieselbe Realm-Rolle, Nutzerkennung und Gruppen, aber nur eines hat die alte Client-Permission.
Die alte Permission-Prüfung unterscheidet sie.
Der Standard-PolicyProcessor erzeugt aus beiden dieselben Rollen-/Attribut-Eingaben.
Eine DPL-Regel allein kann diesen Unterschied damit nicht erhalten.

Das ist eine Grenze der vorhandenen Claim-Abbildung und des Katalogmodells, keine grundsätzliche
Aussage, dass Autorisierung niemals verhaltensgleich migrierbar wäre.
Der tatsächlich implementierte Kompatibilitätsstand unten konnte die alte Permission weiterhin
als Client-Role-Authority prüfen; er beseitigte diese Permission aber gerade nicht.

## 4. Drei getrennte Befunde: Fehler, Zwischenregel und finale Änderung

### A. Authority-Formatbruch: technischer Fehler, keine gewollte Rechteänderung

Vor der Migration, bei `a43184d921f629d3cef39c56cbf48bba8b08b5d0`
(`575bc5f3a^`), verwendete das Backend `rest-security-utils` und konfigurierte:

```yaml
endpoint-access-authority: permission.ki.abschluss.lesen
access-all-role: permission.ki.abschluss.lesen
```

Historische Belege: `backend/pom.xml:296`, `backend/src/main/resources/application.yml:290–291`.
Nach Einbau von auth-lib blieb der rohe Authority-String stehen; auch A hat ihn noch in
`backend/src/main/resources/application.yml:294–295`.
auth-lib liefert für die Client-Rolle jedoch den oben gezeigten qualifizierten String.
Die Konfiguration passt daher trotz vorhandener alter Client-Permission nicht mehr zur
ausgegebenen Authority.

Der Commit `305547744b920b3e474fb6064ba8c1373395ec08` korrigiert genau dieses Format in
Produktiv- und Testkonfiguration, bei weiterhin erforderlicher alter Client-Permission.
Sein Test `eventfeed akzeptiert die Client-Berechtigung zum Lesen` prüft ein gespeichertes
ungesperrtes Event mit HTTP 200 (`IT:559–574` an diesem Commit).
`eventfeed verweigert Service Account ohne Client-Leseberechtigung` erwartet HTTP 403 (`577–582`).

**Status:** Verifizierter historischer Kompatibilitätsfix; später im selben Branch durch die
fachliche Policy-Regel ersetzt.
Die in gespeicherten INT-Traces berichtete 200→403-Abfolge passt zeitlich zur Migration,
ersetzt aber keinen eigenständigen Beweis sämtlicher Ursachen oder eines erfolgten Fix-Rollouts.

### B. `service-account ()`: bewusst anderer Berechtigtenkreis, später eingegrenzt

`a61b219946e5d45fb98d0c7ccd2157ab763f804e` ersetzt beide Eventfeed-Einstellungen durch
die fachliche Policy-Authority und fügt zunächst diese Regel hinzu:

```dpl
app-api-vp-digital-vertragsabschluss.abschluss-dvag-event-feed.ereignisse-lesen:
  service-account ();
```

Derselbe gültige Service-Account-Aufrufer **ohne** alte Permission, der im Kompatibilitätsstand
403 erhält, darf nach dieser Regel lesen.
Umgekehrt genügt die alte Permission ohne Realm-Rolle `service-account` nicht mehr.
Die Tests dieses Commits ändern ihre Erwartungen ausdrücklich entsprechend.

**Status:** Damals gewählte und implementierte Rechteänderung; durch die spätere Kennungsliste
als Endzustand abgelöst.
Die Aussage „zu breit“ wurde nicht als universelle DPL-Regel festgeschrieben, sondern auf den
Vergleich mit der bisherigen Permission-Zuweisung eingegrenzt (`seq 901,1652`).

### C. Finale Kennungsliste: enger als B, weiterhin nicht gleichwertig zu A

E:DPL `73–76` und P:`policies/app-api-vp-digital-vertragsabschluss.dpl:73–76` enthalten aktuell:

```dpl
app-api-vp-digital-vertragsabschluss.abschluss-dvag-event-feed.ereignisse-lesen "Abschlussereignisse lesen":
  service-account (nutzer-kennung ANY-OF [
    service-account-app-api-document-dispatcher
  ]);
```

Beide DPL-Dateien sind bytegleich; SHA-256:
`7841fc67b7021e32d230fd9edb5e793c1da82c894d73ba7844620c1575ae3efe`.
E:`backend/src/main/resources/application.yml:294–295` und
E:`backend/src/itest/resources/application-itest.yml:239–240` verlangen dafür dieselbe
`POLICY_app-api-vp-digital-vertragsabschluss.abschluss-dvag-event-feed.ereignisse-lesen`.

Für die folgende Tabelle sei das Token ansonsten gültig und für den Abschluss bestimmt.
„Alt“ meint die erhaltene Client-Permission-Bedingung im korrigierten Kompatibilitätsstand
`305547744`, nicht den kaputten Authority-String im heutigen A.
Die Ergebnisse ergeben sich aus den genannten Regeln; es wurde hier kein Vorher-/Nachher-Lauf ausgeführt.

| Identität | Realm-Rolle `service-account` | Alte Client-Permission | Alt: Permission | Zwischenstand: nur Rolle | Final: Rolle + Kennung |
| --- | --- | --- | --- | --- | --- |
| Dispatcher | ja | ja | erlaubt | erlaubt | erlaubt |
| Dispatcher | ja | nein | **verweigert** | erlaubt | **erlaubt** |
| Anderer Consumer | ja | ja | **erlaubt** | erlaubt | **verweigert** |
| Anderer Consumer | ja | nein | verweigert | **erlaubt** | **verweigert** |
| Dispatcher-Kennung, z. B. Realm-Rolle `vb` | nein | ja | **erlaubt** | verweigert | **verweigert** |

Die letzte Zeile ist ein gezielt synthetischer Testfall; sie behauptet kein entsprechend
ausgestelltes produktives Token.
Die alte Bedingung prüft die Permission und nicht diese Realm-Rolle oder Kennung.

**Status:** Die Kennungsliste ist ausdrücklich vom Nutzer verlangt und im Branch umgesetzt
(`seq 1758,1942,2037`; Commit `b47373996`).
Das ist eine neue explizite Freigaberegel, nicht die bewiesene Rekonstruktion sämtlicher alter
Keycloak-Permission-Zuweisungen.
Welche realen Accounts Zugriff gewinnen oder verlieren, ist ohne deren effektive Zuweisungen
nicht vollständig bestimmt.

### Objektprüfung und Fachguards in diesem Beispiel

Der Eventfeed ist kein Aufruf auf eine konkrete `abschlussId`.
Er wird in `backend/src/main/kotlin/com/dvag/abschluss/eventfeed/EventFeedConfig.kt:21–23`
über `@EnableJpaEventFeedServer` eingebunden.
`hasAccessToAbschluss` ist hier nicht der Ersatz für die alte Permission.

Der historische Quellenbericht unterscheidet zwei Eventfeed-Prüfungen:
`endpoint-access-authority` schützt den Endpunkt, `access-all-role` steuert den Zugriff auf alle
nicht gesperrten Events; die Freigabe gesperrter Events wird separat geprüft.
Belege sind `E:.scratch/research/eventfeed-auth-lib.md:29–37` und Session `seq 656`, mit
festen Primärquellenlinks auf Eventfeed-Commit `d625a802907ef3cc6e1b4ea1aa5c1b963c4e0ac7`
(`PreAuthorizeEventAccess.java:10`, `DefaultSecurityValidator.java:40–47`,
`DefaultQueryCriteriaAssembler.java:17–62`).
Diese Library-Dateien wurden in diesem Faktenabgleich nicht erneut remote geladen;
die Testaussage wird hier auf das tatsächlich publizierte ungesperrte Event begrenzt.

## 5. Was die aktuellen Eventfeed-Tests tatsächlich belegen

Datei: E:`backend/src/itest/kotlin/com/dvag/abschluss/rest/SecurityFilterIntegrationTest.kt`.

| Navigierbarer Testname | Eingabe und Assertions | Aussage |
| --- | --- | --- |
| `eventfeed erlaubt Dokument Dispatcher mit und ohne bisherige Client-Leseberechtigung` (`559–575`) | Zwei Boolean-Fälle; `service-account`, Dispatcher-Kennung, alte Permission optional (`564–569`); publiziertes ungesperrtes Event (`562–563`); HTTP 200 und Eventname (`572–574`). | Die alte Permission ist für den freigegebenen Dispatcher nicht mehr erforderlich. |
| `eventfeed verweigert andere Service Accounts mit und ohne bisherige Client-Leseberechtigung` (`577–590`) | Andere Kennung, gleiche Service-Account-Rolle, Permission optional (`580–585`); HTTP 403 (`588–589`). | Weder Service-Account-Rolle allein noch alte Permission überwinden die Kennungsliste. |
| `eventfeed verweigert die Dokument Dispatcher Kennung ohne Service Account Rolle trotz bisheriger Client-Leseberechtigung` (`592–605`) | Drei Realm-Rollen `vb`, `innendienst`, `assistent`, Dispatcher-Kennung und alte Permission (`593–600`); HTTP 403 (`603–604`). | Kennung und Permission ersetzen die geforderte Sicherheitsrolle nicht. |

Die sieben Fälle ergeben sich aus `2 + 2 + 3` Parametervarianten.
Die Zahl und der historische Grünbericht ersetzen nicht das Lesen der Assertions.
`token` (`708–736`) schreibt Realmrollen, `preferred_username` und Client-Rollen bewusst getrennt
in synthetische RSA-signierte Tokens; Client-Rollen stehen unter `resource_access` (`727`).
Anders als die fachliche Einwilligungsmatrix werden hier keine fertigen Policy-Ergebnisse injiziert.
Der echte `/rest/v1/events`-Pfad wird mit Token durch die konfigurierte Security angesprochen.

Diese Tests beweisen keine produktiven Tokenclaims, vollständige Consumerinventur,
DSGVO-Sperrfallmatrix oder Portierung aller alten Berechtigten.
Der aktuelle `AbschlussPoliciesTest` der Einwilligungs-/QES-Demo enthält keine Eventfeed-Matrix.

## 6. Laufzeitbefunde und aktuelle Zustandsgrenzen

Die Session prüfte ein 24-Stunden-Fenster
`[2026-10-12T11:29:00Z, 2026-10-13T11:29:00Z)`.
Gespeicherte Befunde stehen in
`E:.scratch/research/eventfeed-prd-callers.md:9–38` und
`E:.scratch/research/eventfeed-int-abn-callers.md:10–45`.

- PRD: 720 erfasste Requests, alle Dispatcher-Kennung und HTTP 200.
- ABN: ebenfalls 720 mit Dispatcher-Kennung und HTTP 200.
- INT: Dispatcher-Kennung bei 289 HTTP-200- und 1.690 HTTP-403-Requests; zusätzlich drei HTTP-403-Requests ohne Kennung.
- Einer der drei unbekannten Requests konnte über einen Client-Span dem Dispatcher-Dienst
  zugeordnet werden, zwei blieben ungeklärt (`seq 1931`).
- Die Traces enthalten keine Realm-Rollenliste und beweisen nicht die Abwesenheit seltener
  oder nicht erfasster Consumer.

Damit lautet der belegte Satz **„genau ein identifiziertes Aufruferkonto im untersuchten Fenster“**,
nicht „es gibt garantiert nur einen berechtigten oder möglichen Consumer“.
Eine passende API-Audience beweist ebenfalls nicht die bisherige Client-Lesepermission
(`seq 1652`).

Der Endzustand ist in E/P implementiert; der hier geprüfte A-HEAD enthält ihn noch nicht.
A hat weiterhin die rohe Eventfeed-Permission-Konfiguration und nur einen lokalen DPL-Zusatz
`abschluss.dvag-event-zugreifen: service-account ()` (`DPL:73–74`).
Dieser andere Name und diese unbeschränkte Regel sind nicht der finale Stand aus der Session.
Der Nutzerwunsch „lokale DPL ebenfalls anpassen“ wurde laut Session für den Eventfeed-Worktree E
erfüllt; daraus folgt keine automatische Änderung aller vorhandenen Worktrees.

Die Session meldet die aktualisierten PRs 10020 und 544 sowie den weiter bestehenden zentralen
Katalogblocker für drei andere Rollen.
Ein Live-PR-Status, Merge, Tag oder tatsächlicher Rollout wurde hier nicht geprüft.
Historische Tests, Branchcode und Deployment bleiben getrennte Aussagen.

## 7. Bedeutung für die bestätigte Demo-Kombination

**Einwilligung ändern + QES/DVAG-Erlaubnis zeigt diese konkrete Migrationsgrenze noch nicht.**

- Einwilligung demonstriert die Trennung zwischen grundsätzlicher Aktionsberechtigung und
  konkretem Objektzugriff sowie die Wirkung einer fehlenden Policy.
- Die QES-Matrix demonstriert Rollen-/Attributauswertung; der Abruf demonstriert dasselbe
  Aufrufrecht mit QES-Flag true/false.
- Diese ausgewählten Kontrollpaare vergleichen unterschiedliche Berechtigungseingaben innerhalb
  des neuen Modells; sie belegen keinen Vorher-/Nachher-Unterschied bei derselben alten Client-Permission.
- Die spezielle Session betrifft das nicht abgebildete `resource_access`-Merkmal eines technischen
  Consumers, nicht den bereits modellierten QES-Erlaubniswert und nicht die Vertreterzuordnung.

**Kleinster belegter Zusatzkandidat für die HITL-Auswahl:** der Eventfeed-Vergleich
„Dispatcher ohne alte Client-Permission: vorher abgewiesen, nach finaler Regel erlaubt“.
Als zweites Kontrollbeispiel zeigt „anderer Service Account mit alter Permission: vorher erlaubt,
jetzt abgewiesen“, dass auch die finale Regel den alten Berechtigtenkreis nicht einfach reproduziert.

Dafür genügen als aufschlagbare Quellen:

1. Historische Konfiguration bei `305547744` versus E:`backend/src/main/resources/application.yml:294–295`.
2. Finale E:DPL-Regel `73–76`.
3. E:IT `559–589`, insbesondere Permission-Parameter `false` beim Dispatcher und `true` beim anderen Consumer.

Eine vollständige Consumer-/JWT-/Eventfeed-Demo oder ein zusätzlicher Testlauf ist für das
Verständnis des Gegenbeispiels nicht vorausgesetzt.
Ob und wie dieser Zusatz innerhalb der bestätigten 20 IntelliJ-Minuten gezeigt wird,
entscheidet das anschließende HITL-Ticket; diese Recherche ändert den Zeitplan nicht.

## Answer

Die explizit gemeinte Diskussion ist eindeutig gefunden und mit Git-Historie, aktuellem
Eventfeed-Branch, auth-lib-Quellcode, Katalog und vorhandenen Tests abgeglichen.
Sie liefert eine konkrete Modellgrenze und zwei unterscheidende Vorher-/Nachher-Fälle:
freigegebener Dispatcher ohne alte Permission gewinnt Zugriff;
anderer Consumer mit alter Permission verliert ihn.
Der vorherige Authority-Formatbruch ist dagegen ein technischer Migrationsfehler.
Die pauschale Service-Account-Regel war ein Zwischenstand und wurde ausdrücklich eingegrenzt.

Offen bleiben vollständige effektive IAM-Zuweisungen, produktive Tokenclaims und Deploymentnachweise.
Diese begrenzten Nachweislücken verhindern die Beantwortung der Faktenfrage nicht.
Es wurden keine Tests, Builds oder Container gestartet, keine JARs inspiziert und keine
Quellenrepositories geändert.
