# Auth-Lib aus Anwendungssicht

Recherche für [Auth-Lib aus Anwendungssicht: den Weg zur Autorisierungsentscheidung erklären](../issues/02-auth-lib-nutzung.md), Stand 2026-10-12.
Dieses Asset liefert Erklärungsmaterial für Teil 1 und Einstiege für die spätere IntelliJ-Navigation.
Es ist eine Quellenauswertung, kein Nachweis eines Deployments oder erfolgreich ausgeführter Tests.

## Ergebnis in sechs Sätzen

1. Im untersuchten JVM-Pfad nimmt die Auth-Lib ein vorhandenes Bearer-Token entgegen, validiert es und baut daraus einen Authentifizierungskontext. [L2, L3]
2. Mit konfiguriertem `PolicyProcessor` bereitet sie Rollen und Attribute auf und ruft bereits dabei `PolicyAuthorizationService.getAllowedPolicies(roles, attributes)` auf. [L4]
3. Die erlaubten Policy-Namen werden zu `POLICY_*`-Authorities; eine spätere Policy-Abfrage prüft deren Vorhandensein, statt die Engine erneut aufzurufen. [L4, L8]
4. Die Anwendung entscheidet, welche Policy für einen Endpunkt erforderlich ist, und prüft zusätzlich den Zugriff auf das konkrete Objekt. [A4, A5]
5. `contextUsername`, `isSameContext()` und das Attribut `vb-kennung` sind für sich allein kein Nachweis eines VB-Kontexts. [L9, L10]
6. Debug-Metadaten erklären, welche Konfiguration und Policy-Artefakte geladen sind; die Auth-Lib liefert in diesem Pfad keine nutzerbezogenen Gründe für eine fehlende Policy. [L4, L11]

## 1. Quellenstand und Reichweite

Die Kürzel in den Belegen beziehen sich auf diese lokalen Wurzeln:

| Kürzel | Lokaler Pfad | Git-Stand bei der Recherche |
| --- | --- | --- |
| L | `/Users/Noah.Ruben/dev/dvag/auth-lib` | `develop`, HEAD und lokale `origin/develop`: `4ebda6b49a9566d33fb2b08d015c23a830536f57`, Commit vom 2026-08-26; Arbeitsbaum sauber. |
| A | `/Users/Noah.Ruben/dev/dvag/wt-abschluss/WEBVP-36688-use-auth-lib` | Tatsächlicher Branch `stack/WEBVP-36688-03-security-problems`, HEAD `d78b01b3fce844635b610f99ae1982ccf8f68b94`, Commit vom 2026-10-12; Arbeitsbaum sauber. |
| P | `/Users/Noah.Ruben/dev/dvag/auth-policies` | `feat/WEBVP-36688-vertragsabschluss-policies`, HEAD `9b6f81a9a332eec8b55cc4e2b35d960fe902a5e9`, Commit vom 2026-09-04; Anwendungs-DPL lokal verändert, zusätzliche unversionierte IDE-Dateien. |

Es wurde kein Fetch ausgeführt; Remote-Tracking-Namen beschreiben den lokalen Git-Stand.
Der Auth-Lib-HEAD trägt lokal keinen Tag.
Seine Core-POM referenziert `com.dvag.auth:dpl-engine:2.0.1`. [L12]
Die Abschluss-POM deklariert `auth-lib-spring-mvc:2.0.1`, `auth-configmap-provider:2.1.0`
und `auth-policies-integration:1.30.0`. [A6]
Die exakte Übereinstimmung des gelesenen Auth-Lib-HEADs mit dem veröffentlichten 2.0.1-Artefakt
wurde nicht nachgewiesen.

Primärbelege sind README und Quellcode sowie die unten zitierten tatsächlichen Session-Aussagen.
Die Wissensnotizen `dpl-auth-policy-engine.md` und `oauth-oidc-zub-begriffe.md` dienten als Einstieg.
Ihre historischen Katalognamen, Zählungen und Ablaufskizzen wurden nicht als aktueller Codebeleg übernommen.
Die Engine selbst liegt hier nur als deklarierte Abhängigkeit und benutzte API vor.
JAR-Inhalte, externe Engine-Interna und Laufzeitumgebungen wurden nicht untersucht.

### Abgleich mit der parallelen Modellrecherche

Die [Recherche zum Berechtigungsmodell](berechtigungsmodell.md) ergänzt diese lokale
Consumer-Recherche um fixierte Release-Quellen der Auth-Lib und der Policy Engine.
Ihre Quellen `[A1]`, `[A2]` und `[A4]` belegen das hier verwendete Policy-Mapping,
die Core-Authority-Konvention und Kennungsauflösung auch am Auth-Lib-Release `2.0.1`.
Das ist kein pauschaler Identitätsnachweis aller hier gelesenen Consumer-Dateien oder
der tatsächlich installierten Binärartefakte.
Für Engine-Auswertung, deklarierte Katalogversion und Classpath-Ressourcenpriorität
ergänzen dort `[E1]`, `[E6]` und `[P1]` die unten als lokal nicht untersucht markierten Bereiche.
Tatsächlich gebundene Laufzeitressourcen und Deployment bleiben weiterhin unbelegt.

## 2. Begriffe und Verantwortungsgrenzen

| Begriff oder Baustein | Für diesen Talk belastbare Bedeutung | Beleg |
| --- | --- | --- |
| Authentifizierung | Vorhandenes Token prüfen und Identität/Kontext daraus bilden; der gezeigte Servlet-Filter implementiert keinen Browser-Login. | L2, L3, L9 |
| Autorisierung | Prüfen, ob die gewünschte Operation und der konkrete Zugriff erlaubt sind. Die Policy-Auswertung liefert dafür einen Teil der Informationen. | L4, A4, A5 |
| Policy | Benannte DPL-Regel, deren positives Ergebnis als `POLICY_<Name>` ankommt. Die Anwendung kennt ihren fachlichen Namen. | L4, L8, A7 |
| Permission | Im Gespräch ein überladener Begriff: allgemeine Berechtigung, frühere anwendungseigene `Permission`-Werte oder Springs `hasPermission`. Kein Synonym für ein DPL-Attribut oder jede Policy. Die gewünschte Unterscheidung wurde ausdrücklich besprochen. | S3, insbesondere Nutzer `seq=29,53` |
| `erlaubnisse` / `dvag-erlaubnisse` | Namen von Attributen im DPL-Rollenmodell, beispielsweise gesetzliche Erlaubnisse beziehungsweise Schulungen/Qualifikationen. Sie sind Eingaben einer Regel, keine fertigen Policy-Ergebnisse. | P1, L4 |
| Authority | Technische Zeichenkette im Authentifizierungskontext: `POLICY_*`, `ROLE_*` oder `SCOPE_*`. | L8 |
| Anmelde- und Kontextnutzer | `user`/`username` stammt aus `preferred_username`; `contextUser`/`contextUsername` aus dem verschachtelten `context` oder dem Eigenkontext-Fallback. | L9, L10 |
| Auth-Lib | Tokenprüfung, Kontextaufbau, Claim-Aufbereitung, Engine-Anbindung und Bereitstellung der Authorities für die Anwendung. | L2–L5, L10 |
| Policy-Provider | Liefert das Rollen-/Attributmodell und die ausgewählten DPL-Ressourcen. Die Auswahl des Providers und der Dateinamen ist in der Auth-Lib sichtbar. | L5 |
| Policy Engine | Die benutzte API kennt Rollen, Attribute und erlaubte Policy-Namen. Die Auth-Lib übergibt keine Abschluss-ID oder geladenes Abschlussobjekt an diese Auswertung. | L4, L5 |
| Anwendung | Wählt Issuer, Client-ID, Processor, Policy-Quelle und Schutzstellen; kombiniert Policy-Ergebnis mit eigener Objekt- und Fachlogik. | A1–A5 |

**Merksatz:** „Policy erlaubt die Operation; Anwendung prüft den konkreten Zugriff.“
Er beschreibt die belegte Grenze dieses Integrationspfads, keine Behauptung über sämtliche
möglichen Fähigkeiten einer externen Engine. [L4, A4, A5]

### Zwei unterschiedliche APIs mit demselben Namen

- **Auth-Lib Core:** `AuthenticationContext.hasPolicy("package.gruppe.policy")` ergänzt selbst `POLICY_`. [L8]
- **Abschluss-SpEL:** `AbschlussSecurityExpressions.hasPolicy(authority)` erwartet bereits die vollständige Authority einschließlich `POLICY_` und prüft zusätzlich den Authentication-Typ. [A4]

Das zweite `hasPolicy` ist Anwendungscode, keine von der Auth-Lib bereitgestellte SpEL-Funktion.
Die realen Abschluss-Konstanten enthalten deshalb schon das Präfix. [A4, A8]
Eine Folie darf die beiden Aufrufformen nicht ungekennzeichnet austauschen.

## 3. Nachvollziehbarer Ablauf

### A. Vor dem Request: Consumer konfigurieren und Policy-Quelle auswählen

1. Die Anwendung konfiguriert `OIDCClientConfig` mit insbesondere `clientId` und `issuer` und wählt `PolicyProcessor::class.java`. Ohne diesen Processor entstehen in diesem Pfad keine aus DPL berechneten Policies. [L1, L6]
2. Für MVC gruppiert `DvagAuthConfigurationProperties` mehrere `AuthConfig` unter einem benannten `AuthContextConfig`. Die Factory wählt diesen Namen und baut je Authentifizierung eine `SecurityAuthentication`. [L1, L7]
3. `PolicyProviderConfig` bestimmt den Provider sowie `loadCommonsDpl` und `loadApplicationDpl`. `null` bedeutet ConfigMap-Provider beziehungsweise bei den Ladeoptionen jeweils `true`; beide explizit `false` werden abgelehnt. [L1]
4. Der Resolver sucht die Provider-Factory per `ServiceLoader`. Er wählt `roles-attributes.json` und optional `commons.dpl` sowie `<clientId>.dpl` über `PolicySelection.Only`. Fehlt die angeforderte Factory, ist das ein Initialisierungsfehler. [L5]
5. Die Auth-Lib erstellt `PolicyAuthorizationService` mit dem Provider und `refreshIntervalMinutes = null`. Die Bedeutung dieses Werts für Refresh/Cache ist ohne Engine-Implementierung offen. [L5]
6. Die Anwendung registriert den Filter in der passenden Security-Filterkette und schützt ihre Endpunkte beziehungsweise Methoden. [L7, A2]

Die README beschreibt für den Datei-Provider Ressourcen unter `dpl-resources/` oder aus einer
`auth-policies`-Abhängigkeit. [L13]
Die Provider-Namen `FileDplResourceProviderFactory`, `RestDplResourceProviderFactory` und
`ConfigMapDplResourceProviderFactory` beschreiben Ressourcenquellen.
Daraus folgt kein belegter HTTP-Aufruf an einen zentralen Entscheidungsservice pro Controller-Aufruf:
Die hier sichtbare Auswertung ist ein Methodenaufruf auf den angelegten `PolicyAuthorizationService`. [L4, L5]

### B. Beim API-Request: vom Token zur nutzbaren Entscheidung

```text
Vorhandenes Token aus der Anmeldung
        ↓ Authorization-Header
AuthenticationTokenFilter
        ↓ Token validieren
SecurityAuthentication.authenticate(...)
        ↓ Identität und Kontext aus verifizierten Claims
AuthenticationContextBuilder
        ↓ Default-Processor + konfigurierter PolicyProcessor
Rollenmodell + gemappte Attribute + geladene DPL-Regeln
        ↓ getAllowedPolicies(roles, attributes)
AuthenticationContext mit POLICY_*-Authorities
        ↓ MVC-Mapper
SecurityContextHolder mit DvagOIDCAuthentication
        ↓ Prüfung im Anwendungscode
Policy vorhanden? UND Zugriff auf diesen Abschluss erlaubt?
        ↓
Anwendungsfall mit seinen weiteren fachlichen Prüfungen
```

Die Pfeile von Filter bis SecurityContext sind direkt im Code nachvollziehbar. [L2–L4, L10]
Die letzte Kombination ist beispielsweise im `EinreichenController` implementiert. [A5]
Die eigentliche interaktive Anmeldung und eine eventuelle Kontexterzeugung im Identity Provider
liegen vor dem hier geprüften Request-Pfad; deren interne Regeln sind nicht aus ihm ableitbar.

**Details, die für Consumer wichtig sind:**

- Der Filter liest zuerst `Authorization`; nur bei fehlendem/leerem Header probiert er konfigurierte Legacy-Handler. Danach wird das gefundene Token gegen die konfigurierten Authentifizierungen geprüft. [L2]
- Beim Legacy-Pfad kann eine ZOB-Session-ID gegen ein Token getauscht werden; auch dieses Token durchläuft anschließend die Authentifizierung. [L14, L2]
- `JWTClaimsExtractor.getClaimsSet` führt Algorithmusprüfung, Signaturprüfung und anschließend Claim-Prüfung aus; dafür konfiguriert der Code den erwarteten Issuer und die Client-ID. [L3]
- Erst danach entstehen Nutzerkontext und Authorities. Fehlende Token beziehungsweise das Scheitern aller konfigurierten Authentifizierungen beantwortet der Filter mit 401. [L2, L3]
- Die Policies werden während `authenticate(...)` berechnet. `hasPolicy(...)` greift später auf dieses Ergebnis zu. Es ist in diesem Pfad weder eine dauerhafte Policy-Zuweisung an ein Benutzerkonto noch eine erneute Engine-Abfrage je Annotation. [L3, L4, L8]

### C. Wie aus Claims Engine-Eingaben werden

`PolicyProcessorImpl.process` ist der beste einzelne Code-Einstieg für diese Erklärung. [L4]

| Eingang | Verarbeitung in der Auth-Lib | Ergebnis für die Auswertung |
| --- | --- | --- |
| `realm_access.roles` | Schnittmenge mit `getAllRoles()` aus dem geladenen Modell | Menge bekannter Rollennamen |
| `groups` | Trennung am ersten `-`; Präfixabgleich mit `groupPrefix`; Abgleich des Werts mit `valueOptions` oder `valueRegex` | `Map<String, Set<String>>` aus Attributnamen und Werten |
| `preferred_username` | Zusätzlich als `nutzer-kennung` einsetzen | Nutzerkennung als einzelner Attributwert |
| `context.preferred_username`, sonst `context_preferred_username`, sonst `preferred_username` | Zusätzlich als `vb-kennung` einsetzen | Kontextorientierte Kennung als einzelner Attributwert |

Belege: Mapping und Rollenfilter [L4], genaue Claim-Auflösung [L9].
Unbekannte Rollen, nicht passende Gruppenpräfixe oder nicht passende Werte kommen nicht als
solche bei `getAllowedPolicies` an. [L4]
Bei Gruppenattributen ohne `valueOptions` und ohne `valueRegex` nimmt dieser Mapper keine Werte auf;
die beiden Kennungsattribute werden davon unabhängig ergänzt. [L4]
Eine allgemeine Aussage „alles im Token ist automatisch ein Policy-Attribut“ wäre daher falsch.

Kleines belegtes Mapping-Beispiel, ohne echtes Token:

```text
Gruppe der Anmeldung: derl-qes
Katalog:             dvag-erlaubnisse, group-prefix = derl, value-option = qes
Engine-Eingabe:       dvag-erlaubnisse → {qes}
```

Das Präfix und der Wert stehen in `P/policies/roles-attributes.json:430–443`; die Transformation
steht in `PolicyProcessorImpl.mapGroupsToAttributes` und `getAttribute`. [P1, L4]
Dies ist eine nachvollziehbare Codeableitung, kein ausgeführter Engine-Test.

### D. Rollenmodus, Policy-Modus und übrige Authorities

Standardmäßig laufen `ClientRolesProcessorImpl` und `ScopeProcessorImpl`.
Sie erzeugen Client-Rollen der Form `ROLE_<clientId>:<role>` beziehungsweise Scopes. [L6]
Der zusätzlich konfigurierbare `RolesProcessor` erzeugt `ROLE_<realm-role>`;
der `PolicyProcessor` erzeugt stattdessen aus den Realm-Rollen `POLICY_*`. [L4, L6]
Ein Check auf `ROLE_vb` funktioniert deshalb nicht allein dadurch, dass im Policy-Modus die
Realm-Rolle `vb` im Token steht.
Policies, Realm-Rollen, Client-Rollen und Scopes sollten im Talk getrennt beschriftet werden.

## 4. Kleine Consumer-Beispiele

### 4.1 Realer MVC-Einstieg im Abschluss

Aus `SecurityConfiguration.kt:278–284`, unveränderter Codeauszug: [A2]

```kotlin
fun HttpSecurity.addAuthLibFilter(
    properties: DvagAuthConfigurationProperties,
    authContext: String,
): HttpSecurity = addFilterBefore(
    SpringMvcSecurityFactory.createAuthenticationTokenFilter(properties, authContext),
    UsernamePasswordAuthenticationFilter::class.java,
)
```

Die zugehörige Anwendungskonfiguration setzt beim ZOB-Zugang `PolicyProcessor::class.java`.
Kunden- und SMS-Zugänge erhalten dort keinen PolicyProcessor. [A1]
Der Name `authContext` wählt hier eine Filterkonfiguration aus; er ist nicht der fachliche
Kontextnutzer einer Anmeldung. [L7, A1]

### 4.2 Core-API ohne Spring

Das folgende kurze Beispiel ist aus den realen öffentlichen Signaturen zusammengesetzt,
kein zusätzlicher Fund einer produktiven Consumer-Aufrufstelle. [L1, L8]
`oidcClientConfig`, `policyProviderConfig` und `authorizationHeader` sind vorausgesetzte Eingaben.

```kotlin
val authentication = SecurityAuthenticationFactory.createSecurityAuthentication(
    oidcClientConfig = oidcClientConfig,
    userAuthorizationProcessorType = PolicyProcessor::class.java,
    policyProviderConfig = policyProviderConfig,
)
val context = authentication.authenticate(authorizationHeader)
val darfAufrufen = context.hasPolicy(
    "app-api-vp-digital-vertragsabschluss.abschluss.aufrufen",
)
```

Für dieses Beispiel enthält `authorizationHeader` das Präfix `Bearer `.
Obwohl API-Kommentare teilweise „with or without“ schreiben, verlangt die aktuelle Implementierung
`BearerUtil.isBearerToken(token)` vor dem Entfernen des Präfixes. [L3, L15]
Das Ergebnis `darfAufrufen` allein beantwortet keine Frage nach einer Abschluss-ID. [L4, A4]

### 4.3 Reale Policy- und Objektprüfung im Abschluss

Aus `EinreichenController.postProdukteEinreichenSynchron`, Annotation bei Zeile 36: [A5]

```kotlin
@PreAuthorize("hasPolicy('$POLICY_ABSCHLUSS_TAETIGEN') and hasAccessToAbschluss(#abschlussId)")
```

`POLICY_ABSCHLUSS_TAETIGEN` ist die vollständige Authority
`POLICY_app-api-vp-digital-vertragsabschluss.abschluss.taetigen`. [A8]
`hasPolicy` und `hasAccessToAbschluss` sind die anwendungseigenen Ausdrücke aus
`MethodSecurityConfig.kt`; die zweite Funktion delegiert an die objektbezogene Zugriffslogik. [A4]
Diese prüft je Issuer unter anderem VB-/Vertreterzuordnung, Kundenbeteiligung oder SMS-ID-Zuordnung
in den Anwendungsrepositories. [A4]

Bei gemeinsamem Außendienst-/Kunden-/SMS-Zugang steht im selben Controller dagegen: [A5]

```kotlin
@PreAuthorize("(hasPolicy('$POLICY_ABSCHLUSS_TAETIGEN') or isKundenOderSmsZugang()) and hasAccessToAbschluss(#abschlussId)")
```

Damit ist konkret sichtbar, warum nicht jede authentifizierte Person eine VB-Policy braucht,
die Objektzuordnung aber weiterhin geprüft wird. [A1, A4, A5]
Die vollständige Analyse der Abschluss-Endpunkte und Tests gehört zum separaten Research-Ticket.

## 5. Anmeldung im VB-Kontext erkennen

### Was die Library tatsächlich weiß

- `contextUsername` ist immer gesetzt: Ohne nichtleeren verschachtelten `context` wird der angemeldete Nutzer übernommen. [L9]
- `principal.isSameContext()` ist genau `username == contextUsername`, ohne Rollenprüfung. [L10]
- `getVbKennung()` kann bis auf `preferred_username` zurückfallen, ohne den Nutzertyp zu prüfen. [L9]
- Die Kontextnutzer-Auflösung berücksichtigt den Legacy-Claim `context_preferred_username` nicht; die DPL-Kennung `vb-kennung` berücksichtigt ihn dagegen. Beide Auflösungen sind nicht vollständig gleich. [L9]

Eine vorhandene oder gleiche Kennung beantwortet somit „welche Kennung?“ beziehungsweise
„gleich oder verschieden?“, nicht „ist dies ein VB-Kontext?“.
Genau diese Unterscheidung war das Ergebnis der Session vom 2026-10-09. [S2]

### Späterer, vorhandener Anwendungscode

Im heute gelesenen Abschluss-Branch existiert bereits eine eigene
`app-api-vp-digital-vertragsabschluss.kontext.aussendienst`-Policy. [A7]
Sie ist nicht der in der älteren Session vorgeschlagene Name `commons.kontext.vb`.
Die Anwendung setzt zusätzlich Issuerprüfung und numerische Kontextkennung voraus:

```kotlin
internal fun Authentication?.vbKontext(zobIssuer: String): DvagOIDCPrincipal? {
    val authentication = this as? DvagOIDCAuthentication ?: return null
    if (authentication.authorities.none { it.authority == POLICY_AUSSENDIENST_KONTEXT }) return null
    val principal = authentication.principal
    if (principal.issuer != zobIssuer || principal.contextUsername.toLongOrNull() == null) return null

    return principal
}
```

Unveränderter Auszug aus `VbKontext.kt:11–18`. [A3]
Die Policy listet unter anderem `vm`, `vb`, Assistenz- und Vertretungsrollen;
die Datei enthält noch ein TODO zu `vertretung-std-os` und `assistenz-std-os`. [A7]
Das ist belegter Branch-Code mit offen markierter Rollenabdeckung, kein Nachweis einer zentral
bereitgestellten oder ausgerollten allgemeinen VB-Kontext-Funktion.
Eine Grundberechtigung für eine Aktion wird weiter über deren eigene Policy geprüft. [A5]

## 6. Warum fehlt einem Nutzer eine Policy?

### Belegbare Diagnosekette

1. **Welche Konfiguration?** Richtiger Issuer, Client-ID und PolicyProcessor für den gewählten Filterkontext? [L7, L11]
2. **Welche Policy-Quelle?** Tatsächlicher Provider und geladene Dateinamen/Versionen? Eine Policy in einem Git-Checkout beweist nicht, dass sie geladen wurde. [L5, L11]
3. **Welcher Nutzerkontext?** Validierte Identität und Kontextauflösung prüfen, einschließlich der Unterschiede bei Legacy-Claims. [L9, L10]
4. **Welche Engine-Eingaben?** Im Debugger direkt vor `getAllowedPolicies` die aufbereiteten `roles` und `attributes` mit der beabsichtigten DPL-Regel vergleichen. Nicht beim Roh-Claim stehen bleiben. [L4]
5. **Welches Ergebnis?** Ist die erwartete `POLICY_*`-Authority vorhanden? Die Prüf-API prüft nur die Ergebnismenge. [L4, L8]
6. **Welche Anwendungsprüfung?** War die Policy vorhanden, kann dennoch der Objektzugriff scheitern. Dies ist ein anderer Ablehnungsgrund. [A4, A5]

`AuthenticationTokenFilter.getDebugInfo()` liefert Versionen, Issuer, Client-ID, Processor,
Providerkonfiguration und Metadaten der geladenen Artefakte.
Die Methode löst weder Re-Authentifizierung noch Policy-Refresh aus und enthält keine
Regelauswertung für einen bestimmten Nutzer. [L11]
Der Authentifizierungskontext enthält auch keine aufbereitete Rollen-/Attributmap zur Erklärung,
sondern Identitäten, Issuer, Subject, Authorities und Token. [L8]

**Fachliche Folgerung:** „Policy fehlt“ bedeutet nicht automatisch „Sperrvermerk vorhanden“.
Die gleiche fehlende Ergebnisauthority erklärt nicht, welche Rollen-/Attributbedingung ausschlaggebend war.
Der Nutzer schlug deshalb in S1 einen ausdrücklich benannten positiven Nachweis einer Sperre vor.
Das ist ein historischer Konzeptvorschlag, kein hier nachgewiesenes Sperrvermerk-Feature.
Ob die externe Engine zusätzlich eine Explain-API besitzt, bleibt offen. [S1, L4, L11]

## 7. Tatsächliche Session-Aussagen und ihr heutiger Status

Gelesen wurde ausschließlich die SQLite-Datenbank unter
`/Users/Noah.Ruben/.local/share/opencode/opencode.db` im Read-only-Modus.
Das geprüfte Schema ist `session_message(session_id, type, seq, data, ...)`.
Zitiert werden Nutzertext aus `$.text` beziehungsweise Assistenz-Textteile aus `$.content[]`,
keine Tool-Payloads oder Tokens.
Session-ID und `seq` sind die reproduzierbaren Fundstellen.

### S1 – Policy-Zuweisung für Nutzer nachvollziehen

Session `ses_f1370ce17ffe2S1H6vJqnD7A3D`, 2026-09-29.

- Nutzer `seq=0`: „Kann man herrausfinden warum ein Nutzer eine bestimmte Policy nicht hat?“
- Assistenz `seq=4`: Keine Explain-Funktion in der Auth-Lib gefunden; `getAllowedPolicies` liefert erlaubte Policies, Debug-Info keine nutzerbezogene Auswertung. Diese Aussage ist durch L4/L11 erneut belegt.
- Nutzer `seq=12` und Korrektur `seq=14`: Vorschlag einer Policy `abschluss.sperrvermerk-vorhanden`, danach Sperrvermerke und Produktsparten vergleichen. In der korrigierten Fassung entfällt die voraussetzungslose Zeile `innendienst ()`.
- Assistenz `seq=15,26,33`: Konzept und Handout, zusätzliche offene Fachfragen und Reichweitengrenzen; keine Implementierung behauptet.

Für den Talk nutzbar: Aus dem Fehlen einer Erlaubnis lässt sich deren Ursache nicht eindeutig ableiten.
Die konkrete Sperr-Policy und damalige Rollen-/Spartenliste werden hier nicht als aktuelle Lösung übernommen.
Die spätere Korrektur zu bereichsspezifischen `NONE-OF`-Erlaubnis-Policies ist in der
[Modellrecherche](berechtigungsmodell.md) anhand der Sperrvermerk-Session belegt.

### S2 – VB-Kontext bei Anmeldung mit Auth-Lib erkennen

Session `ses_edf751488ffegDBoOnnVMVRIUV`, 2026-10-09.

- Nutzer `seq=4`: „Wir brauchen eine verlässliche Erkennung, ob die aktuelle Anmeldung im Kontext eines VBs handelt.“
- Assistenz `seq=159,236`: Kein fertiges `isVbContext()`; Kontextnutzer und `isSameContext()` reichen nicht; Empfehlung einer fachlichen Policy.
- Assistenz `seq=236`: `commons.kontext.vb` ausdrücklich als neue, noch nicht vorhandene Policy vorgeschlagen; Einschluss von `uvb` und `vm` fachlich offengelassen.

Heutige Einordnung: Die Library-Grenze bleibt belegt; der Abschluss-Branch hat inzwischen die
eigene Außendienst-Policy und `vbKontext` implementiert. [L9, L10, A3, A7]
Die damalige offene `vm`-Frage darf nicht ungeprüft als heutiger Stand dargestellt werden:
Das gelesene lokale Anwendungs-DPL enthält `vm ()`. [A7]

### S3 – PermissionEvaluator und lesbare Policy-/Zugriffsausdrücke

Session `ses_f7105af66ffecZoC8PpFz4DeBx`, ab 2026-09-11.

- Nutzer `seq=29`: „hasPolicy + eine zweite Funktion“; `hasPermission` könne mit vorigen Permissions verwechselt werden.
- Nutzer `seq=33,35`: Benennung mit `hasAccessToAbschluss` und `hasAccessToAntragskopie` vorgeschlagen und bestätigt.
- Nutzer `seq=53`: Zwei Funktionen ausdrücklich nochmals abgegrenzt: Policy und darüber hinaus konkrete Zugriffsberechtigung.
- Assistenz `seq=28,39,54`: Core-`hasPolicy` versus fehlende damalige SpEL-Anbindung; Policy-Ermittlung im Backend; Objektprüfung bleibt Anwendungscode.

Heutige Einordnung: Die anwendungseigene SpEL-Anbindung und diese Funktionsnamen existieren. [A4]
Historische Beispielaufrufe ohne `POLICY_` sind kein Beleg für die heutige Abschluss-Signatur:
Sie erwartet die vollständige Authority. [A4, A8]

## 8. Zielbild, vorhandener Stand und Lücken

| Thema | Ziel oder Nutzen | Heute belegter Code | Verbleibende Grenze |
| --- | --- | --- | --- |
| Klare Consumer-Grenze | Anwendung fragt fachliche Policies ab; Library übernimmt Token-/Policy-Aufbereitung. | Filter, Core-API, PolicyProcessor und Abschluss-Ausdrücke vorhanden. | Keine Verifikation veröffentlichter Artefakte oder produktiver Nutzung. |
| Zentrale Policy-Quelle | Provider austauschbar; Anwendung und Policy-Auslieferung entkoppelbar. | ConfigMap als Library-Default; Abschluss schaltet zwischen ConfigMap und File. | Abschluss-`application.yml:449` setzt `use-configmap-dpl: false`; kein belegter ConfigMap-Rollout. |
| Vollständige geladene Ressourcen | Policy-Datei und passendes Rollenmodell gemeinsam auswerten. | Abschluss lädt nur Anwendungs-DPL, nicht `commons.dpl`; POM bindet Policy-Artefakt ein. | Inhalt des tatsächlich gebundenen 1.30.0-Artefakts und Ressourcenpriorität nicht untersucht. |
| Kontextklassifikation | Fachlich tragfähige Erkennung statt Namensvergleich. | Lokale Außendienst-Policy plus Typ-, Issuer- und Zahlenprüfung. | TODO-Rollen in der DPL-Datei; keine Aussage über allgemeinen zentralen Rollout. |
| Fehler nachvollziehen | Konfiguration, geladene Policies und Engine-Eingaben auseinanderhalten. | `getDebugInfo()` und sichtbare Aufbereitung vor Engine-Aufruf. | Keine Explain-Information im untersuchten Library-API-Pfad; Engine-Fähigkeiten selbst unbekannt. |
| Objektzugriff | Allgemeine Berechtigung reicht nicht für jedes konkrete Objekt. | `hasAccessToAbschluss` mit Anwendungsrepository-Abfragen. | Vollständige Endpoint-/Testabdeckung wird im anderen Research-Ticket geprüft. |

Belege zur Tabelle: [L1–L5, L11, A1–A8].
Insbesondere ist der Annotation-Default `use-configmap-dpl:true` in `AuthLibConfiguration` nicht
mit dem eingecheckten Anwendungswert `false` zu verwechseln. [A1, A6]
Der betrachtete zentrale Checkout P ist ein älterer Feature-Branch mit lokaler Änderung;
er ersetzt weder den Portierungs-Worktree noch das gebundene Policy-Artefakt als Standnachweis.

## 9. Didaktische Kandidaten, noch keine Ablaufentscheidung

1. **Einstiegsfrage:** „Angemeldet – also darf ich diesen Abschluss ändern?“ Danach Identität, Grundberechtigung und Objektzugriff als drei getrennte Antworten zeigen. [L3, A4, A5]
2. **Eine Ablaufgrafik:** Vorhandenes Token → Auth-Lib → Engine-Eingaben → `POLICY_*` → Anwendungsprüfung. Policy-Bereitstellung als eigener Zufluss, nicht als Bestandteil des Tokens. [L2–L5]
3. **Eine kleine Mapping-Karte:** `derl-qes` → `dvag-erlaubnisse={qes}`. Anschließend fragen: „Was passiert mit einem unbekannten Wert?“ [L4, P1]
4. **Eine API-Gegenüberstellung:** Core-`hasPolicy` ohne Präfix versus Abschluss-SpEL mit vollständiger Authority. So ist der eigene Anwendungscode später in IntelliJ wiedererkennbar. [L8, A4, A8]
5. **Kontext-Gegenbeispiel:** Gleicher Nutzer und Kontextnutzer beantwortet noch nicht die Rollenfrage; anschließend den realen `vbKontext`-Guard zeigen. [L9, L10, A3]
6. **Diagnosefrage:** „Welche Policy-Version ist geladen?“ zuerst mit Debug-Metadaten klären; danach „Welche Rollen/Attribute wurden tatsächlich ausgewertet?“. [L4, L11]

Mögliche IntelliJ-Reihenfolge für diesen Teil:

| Stopp | Symbol | Eine Leitfrage |
| --- | --- | --- |
| 1 | `AuthLibConfiguration.dvagAuthConfigurationProperties` | Welcher Zugang nutzt welche Authentifizierung und Policy-Quelle? |
| 2 | `SpringMvcSecurityFactory.createAuthenticationTokenFilter` / `SecurityAuthenticationService.authenticate` | Wo werden Tokenprüfung und Policy-Aufbereitung zusammengeführt? |
| 3 | `PolicyProcessorImpl.process` | Welche zwei Eingaben gehen an die Engine, was kommt zurück? |
| 4 | `AuthenticationContext.hasPolicy` / `AbschlussSecurityExpressions.hasPolicy` | Welche API gehört wem und welche Präfixkonvention gilt? |
| 5 | `VbKontext.kt` | Warum reicht `isSameContext()` nicht? |
| 6 | `EinreichenController` → `hasAccessToAbschluss` | Warum bleibt die konkrete Objektprüfung zusätzlich nötig? |

Diese Route ist ein Kandidat für die gemeinsame Lernpfadentscheidung innerhalb der gesamten
90 Minuten, keine Festlegung von Zeitbudget, Folienzahl oder vollständiger Testdemo.
Für das Erklären reichen die belegten Codeausschnitte ohne echte Anmeldedaten oder Tokens.

## 10. Belegverzeichnis für Quellcode und IntelliJ

Alle Pfade sind relativ zu L, A oder P aus Abschnitt 1; Zeilen beziehen sich auf den gelesenen Stand.
`C` steht innerhalb L für `jvm/core/src/main/kotlin/com/dvag/auth/lib/core/`.
`M` steht innerhalb L für `jvm/spring-mvc/src/main/kotlin/com/dvag/auth/lib/spring/mvc/`.
`K` steht innerhalb A für `backend/src/main/kotlin/com/dvag/abschluss/`.

| Beleg | Datei, Symbol und Zeilen |
| --- | --- |
| L1 | `L/C/api/SecurityAuthenticationFactory.kt:29–42` – `createSecurityAuthentication`; `:61–87` – `OIDCClientConfig`; `:90–122` – `PolicyProviderConfig`. |
| L2 | `L/M/api/AuthenticationTokenFilter.kt:174–229` – `doFilterInternal`; `:243–265` – `extractToken`; `:286–294` – 401-Antwort. |
| L3 | `L/C/api/service/SecurityAuthenticationService.kt:60–71,106–122,155–160` – Processoraufbau und `authenticate`; `L/C/jwt/JWTClaimsExtractor.kt:131–137,149–204` – Algorithmus, Signatur, Claims. |
| L4 | `L/C/processor/policy/PolicyProcessorImpl.kt:53–68` – `process`; `:82–105` – Kennungen und Rollenfilter; `:125–184` – Gruppen-/Attributmapping. |
| L5 | `L/C/processor/policy/DplResourceProviderResolver.kt:39–112` – Providerauflösung und Dateiauswahl; `L/C/processor/policy/PolicyAuthorizationServiceFactory.kt:25–42` – Serviceerzeugung. |
| L6 | `L/C/processor/ProcessorFactory.kt:30–70` – konfigurierbare und Default-Processor; `L/C/processor/ClientRolesProcessorImpl.kt:39–49`; `L/C/processor/RolesProcessorImpl.kt:39–48`. |
| L7 | `L/M/api/properties/DvagAuthConfigurationProperties.kt:8–20`; `L/M/api/SpringMvcSecurityFactory.kt:69–79`; `L/M/api/AuthenticationTokenFilterConfigFactory.kt:38–76`. |
| L8 | `L/C/api/AuthenticationContext.kt:41–48,60–96,113–121` – Daten, Abfragen und Präfixe. |
| L9 | `L/C/jwt/JWTClaimsReader.kt:47–72,102–133,166–194` – Rollen, Gruppen, Nutzer, Kontext und Kennungen; `L/C/authentication/AuthenticationContextBuilder.kt:35–47`. |
| L10 | `L/M/mapper/DvagOIdcAuthenticationMapper.kt:34–40,52–55,67–74`; `L/M/api/authentication/DvagOIDCPrincipal.kt:28–39`; `L/M/api/authentication/DvagOIDCAuthentication.kt:28–44`. |
| L11 | `L/M/api/AuthenticationTokenFilter.kt:110–154,307–331`; `L/C/processor/policy/PolicyDebugSupport.kt:45–66` – reine Metadatensnapshots. |
| L12 | `L/jvm/core/pom.xml:19–21,36–41` – Engine-Version und Abhängigkeit. |
| L13 | `L/jvm/README.md:30–54,184–213,343–392` – Consumer-Konfiguration, Filter, Datei-Provider und Migration. |
| L14 | `L/M/handler/LegacyZobHeaderHandlerImpl.kt:80–94`; `L/C/api/AuthTokenService.kt:86–99` – Legacy-Session-Austausch. |
| L15 | `L/C/util/BearerUtil.kt:10–20` – Präfixerkennung; `L/C/api/SecurityAuthentication.kt:43` – abweichender API-Kommentar. |
| A1 | `A/K/auth/AuthLibConfiguration.kt:16–25,34–77` – Client-IDs, Kontexte, Processor und Providerwahl. |
| A2 | `A/K/auth/SecurityConfiguration.kt:144–161,278–284` – Filterkette und Factory-Registrierung. |
| A3 | `A/K/auth/VbKontext.kt:9–18` – `vbNummer`, `vbKontext`. |
| A4 | `A/K/auth/permissions/MethodSecurityConfig.kt:23–29,33–56` – eigene SpEL-Ausdrücke; `A/K/auth/permissions/AccessAuthorizationServiceV2.kt:26–80` – konkrete Zuordnungsprüfung. |
| A5 | `A/K/produkt/controller/EinreichenController.kt:22–39` – gemischter und synchroner Zugangsweg. |
| A6 | `A/backend/pom.xml:73–75,297–311` – Dependencies; `A/backend/src/main/resources/application.yml:448–449` – eingecheckter Provider-Schalter. |
| A7 | `A/backend/src/main/resources/dpl-resources/app-api-vp-digital-vertragsabschluss.dpl:1–19` – Außendienstkontext inklusive TODO; `:21–71` – Aktions- und Service-Account-Policies. |
| A8 | `A/K/auth/rollen/BerechtigungRolleService.kt:11–15` – vollständige Policy-Authorities. |
| P1 | `P/policies/roles-attributes.json:414–445` – Erlaubnisse, DVAG-Erlaubnisse und `derl-qes`; `:486–509` – Kennungsattribute. |

S1–S3 sind in Abschnitt 7 mit Session-ID, Sprecher und `seq` belegt.
Es wurden keine Tests oder Builds ausgeführt und keine Quellenrepositories verändert.
