---
title: Auth-Lib und Policies
sub_title: Von Berechtigungen zu nachvollziehbaren Regeln
author: Noah Ruben
options:
  implicit_slide_ends: false
theme:
  override:
    default:
      colors:
        background: "080b16"
        foreground: "eef2ff"
    slide_title:
      colors:
        foreground: "ffba83"
        background: "080b16"
---

Vom Modell zur Anwendung
=======================

<!-- new_lines: 3 -->
<!-- column_layout: [1, 2, 2, 1] -->
<!-- font_size: 3 -->
<!-- column: 1 -->

**Teil 1: Das Modell**

- Permissions vs. Policies
- Rollen, Attribute, DPL
- Auth-Lib nutzen

<!-- column: 2 -->

**Teil 2: Im Abschluss**

- Autorisierung
- Einwilligung und QES
- Eventfeed und Migration
- Implementierung, Tests

<!-- speaker_note: "Rahmen: 40 Minuten Teil 1, 20 Minuten konkrete Anwendung und Tests im Abschluss, danach 20 Minuten Fragen. Weitere zehn Minuten bleiben flexibler Puffer, kein zusätzlicher Inhaltsblock. Zielgruppe sind Entwicklerinnen und Entwickler mit Projektwissen, ohne vorausgesetztes DPL-/Auth-Lib-Wissen. Wir beginnen bewusst nicht bei einer Library-Konfiguration, sondern bei der Frage, wie eine Berechtigung zustande kommt. Nach dem Talk sollen die Zuhörenden Regeln erklären und die getrennten Prüfungen sowie Testverantwortungen im Abschluss nachvollziehen können. Der Quellenstand ist 19.10.2026; Quellcode, Testvertrag und produktiver Rollout werden nicht gleichgesetzt. Einstieg bis einschließlich des Kontextmodells: insgesamt etwa zehn Minuten. Quellen: quellen.md, Abschnitte Entscheidungen und Quellenstand." -->

<!-- end_slide -->

Permissions: Hast du das Bändchen?
================================

![image:width:100%](export/graphics/permissions.png)

<!-- speaker_note: "Stellt euch vor, wir wollen sicherstellen, dass nur die richtigen Leute in einen Club hineinkommen. Im ersten Modell arbeiten wir mit Bändchen: Rot erlaubt Club A, Grün Club B und Blau Club C. Das Bändchen steht für eine bereits erteilte Permission. Vor Club A fragt der Türsteher nur: Hast du ein rotes Bändchen? Wenn ja, hinein; sonst nicht. Wer die Person ist, welche Eigenschaften sie hat oder warum sie das Bändchen bekommen hat, ist für diese konkrete Prüfung erst einmal egal. Vielleicht wurden die Voraussetzungen bei der Ausgabe sorgfältig geprüft, vielleicht wurde das Bändchen individuell vergeben. An der Tür zählt nur, ob es vorhanden ist. Mit Rot und Grün kommt die Person in A und B, aber nicht in C. Alle drei Bändchen würden alle drei Clubs erlauben. Dies ist eine Metapher für direkt zugewiesene Berechtigungen, keine allgemeine Behauptung über jede Permission-Implementierung. Auch der frühere Abschluss-PermissionEvaluator enthielt eigene fachliche Logik. Die Frage nach der Vergabe bleibt im Bild bewusst außerhalb der Türprüfung. Grundlage: bestätigter Club-Sprechtext und historische PermissionEvaluator-Session, siehe quellen.md." -->

<!-- end_slide -->

Policies: Derselbe Ausweis, andere Regeln
=======================================

![image:width:100%](export/graphics/policies.png)

<!-- speaker_note: "Jetzt ändern wir die Grundlage der Entscheidung. Jeder Club legt eine Regel fest. Club A lässt Menschen ab 18 hinein. Club B verlangt mindestens 21 Jahre und die deutsche Staatsangehörigkeit. Die Person zeigt an beiden Türen denselben Ausweis: 20 Jahre, Staatsangehörigkeit DE. Die Informationen bleiben unverändert; die Regeln unterscheiden sich. Deshalb ist A erlaubt und B nicht. Der Türsteher handelt nicht nach persönlichem Ermessen, sondern wendet eine festgelegte Policy an. Der Unterschied lautet: Im Bändchen-Modell prüfen wir eine bereits zugewiesene Berechtigung; im Policy-Modell leiten wir sie aus relevanten Eigenschaften und einer gemeinsamen Regel ab. Am Ende bleibt es eine Ja-Nein-Entscheidung. Die konkrete Auth-Lib berechnet später die erlaubten Policies beim Aufbau des Authentifizierungskontexts und stellt diese als Authorities bereit. Deshalb ist das Bild noch keine wörtliche Architektur eines Engine-Aufrufs an jeder Controller-Annotation. Es erklärt zuerst das fachliche Prinzip." -->

<!-- end_slide -->

Gemeinsame Regeln statt Sonderbändchen
=====================================

![image:width:100%](export/graphics/gemeinsame-regeln.png)

<!-- speaker_note: "Übertragen wir das auf Vermögensberater, Assistenzen und Vertretungen. Eine Assistenz könnte im individuell zugewiesenen Modell alle möglichen zusätzlichen Permissions bekommen, etwa weil sie der Neffe des VBs ist. Sie hätte einen Arm voller besonderer Bändchen und dürfte mehr als andere Assistenzen, ohne dass ihre fachliche Funktion den Unterschied erklärt: eine Berechtigungs-Schneeflocke. Unser Ziel mit Policies ist, solche Sonderkombinationen durch gemeinsame, nachvollziehbare Regeln zu ersetzen. Der Neffe erfüllt dieselben Bedingungen wie jede vergleichbare Assistenz. Mehr Rechte müssen sich aus fachlichen Voraussetzungen erklären lassen, etwa einer anderen Berechtigungsrolle oder einer nötigen Qualifikation. Gleiche Rolle allein bedeutet nicht automatisch gleiches Ergebnis: relevante Attribute und Handlungskontext gehören dazu. Gleiche fachliche Voraussetzungen führen bei denselben Regeln zu denselben Grundberechtigungen. Policies machen Ausnahmen technisch nicht unmöglich; wir müssen sie weiterhin bewusst modellieren. Eine Grundberechtigung erlaubt auch nicht automatisch Zugriff auf jeden konkreten Abschluss. Übergang: Was steht bei uns auf dem sinnbildlichen Ausweis? Rollen, Kontext und Attribute. Nicht länger über die Metapher diskutieren, sondern das tatsächliche Modell aufbauen." -->

<!-- end_slide -->

Rolle, Attribut, Policy und Ergebnis
==================================

<!-- new_lines: 3 -->
<!-- column_layout: [1, 2, 2, 1] -->
<!-- font_size: 2 -->
<!-- column: 1 -->

**Berechtigungsrolle**

In welcher Funktion?

`vb`, `assistenz-std`,\
`service-account`

<!-- new_lines: 2 -->

**Policy**

Regel für die Aktion:\
Rolle + Bedingungen.

<!-- column: 2 -->

**Attribut**

Welche Merkmale?

`dvag-erlaubnisse`,\
z. B. `qes`

<!-- new_lines: 2 -->

**Ergebnis**

Erlaubte Policies als\
`POLICY_*-Authorities`.

<!-- speaker_note: "Vier Begriffe sauber trennen. Die Berechtigungsrolle beschreibt die Funktion einer Anmeldung: beispielsweise vb, assistenz-std oder service-account. Ein Attribut ist eine Eigenschaft mit Werten, etwa dvag-erlaubnisse mit qes. Die Policy ist eine benannte Regel für einen Prüfanlass. Ihr positives Ergebnis ist eine erlaubte Policy, technisch als POLICY_-Authority bereitgestellt. Das Attribut ist also nicht selbst das fertige Aktionsrecht. Auch Rolle und Authority sind keine Synonyme. Besonders im Abschluss ist die Präzisierung Berechtigungsrolle wichtig: Eine fachliche Antragspartnerrolle, etwa der zu unterschreibende Vermögensberater, ist ein anderer Begriff. Permissions ist ebenfalls überladen: allgemeine Berechtigung, alter Permission-Enum und alte Client-Rollen dürfen nicht ungekennzeichnet ineinander übersetzt werden. Quellen: Auth-Lib AuthenticationContext/PolicyProcessor und Abschluss-Fachsprache, quellen.md." -->

<!-- end_slide -->

Wer handelt – und in welchem Kontext?
====================================

<!-- new_lines: 3 -->
<!-- column_layout: [1, 2, 2, 1] -->
<!-- font_size: 3 -->
<!-- column: 1 -->

**Identität**

Wer handelt?

`nutzer-kennung`

<!-- column: 2 -->

**Handlungskontext**

Für welchen VB?

`vb-kennung`

<!-- speaker_note: "Identität und Handlungskontext sind getrennte Fragen. Eine Person kann angemeldet sein und für einen anderen VB handeln. nutzer-kennung bleibt die Anmeldekennung, vb-kennung bezeichnet den VB-Kontext. Im Eigenkontext können die Kennungen übereinstimmen. Die technische Kontextauflösung kennt Fallbacks; eine vorhandene oder numerische Kontextkennung ist allein kein Nachweis einer VB-Rolle. Der spätere konkrete Objektzugriff berücksichtigt unter anderem VB-Kontext und gegebenenfalls Vertreterkennung. Die Fachdefinition verwendet Haupt-/Kontextnutzer in einzelnen Abschnitten uneinheitlich; bei Qualifikationswerten deshalb lieber ausdrücklich vom vertretenen VB sprechen. Die konkrete vbKontext-Funktion und die Unterschiede der Legacy-Claims sind vorbereitete Vertiefung, nicht Hauptpfad. Ab hier beginnt der 20-Minuten-Block Rollen und Attribute. Quellen: Fachdefinition Version 20 und JWTClaimsReader." -->

<!-- end_slide -->


Sperrvermerke sind Einschränkungen
=================================

<!-- new_lines: 3 -->
<!-- column_layout: [1, 2, 2, 1] -->
<!-- font_size: 2 -->
<!-- column: 1 -->

**sperrvermerke**

- `inv`: Investment
- `bank`: Bank
- `vers`: Versicherung

Gruppenpräfix `sperr`.

<!-- column: 2 -->

**Quellunabhängig**

Eine betroffene Seite\
genügt für die Übernahme.

**Aktueller Abschluss**

Sperrpolicy vorhanden\
und Gesellschaft betroffen:\
Aktion ablehnen.

<!-- speaker_note: "sperrvermerke ist ein eigenes Attribut mit den drei Werten inv für Investment, bank für Bank und vers für Versicherung. Es existieren keine generischen vb-inv-, vb-bank- oder vb-vers-Werte. Fachlich ist die Übernahme quellunabhängig: Ein Sperrmerkmal bei einer der beteiligten Seiten muss im effektiven Kontext erhalten bleiben. Die Auth-Lib verarbeitet aber eine einzige gelieferte Gruppenmenge; sie vereinigt nicht selbst die Gruppen zweier Nutzer. Das ist ein vorgelagerter Bereitstellungsvertrag. Aktueller Abschluss-Code verwendet positive Sperrpolicies: Passender Marker und passende Rolle liefern eine erlaubte Sperrpolicy. Die Anwendung lehnt dann eine betroffene Gesellschaft ab. Eine erlaubte Policy heißt also nicht automatisch mehr Handlungsfreiheit; der Name und ihre Verwendung sind entscheidend. Innendienst und temporäre IDVB sind in den drei aktuellen Sperrpolicies nicht enthalten. Ob diese Rollen fachlich anders behandelt werden sollen, entscheiden wir nicht im Talk. Quellen: aktuelle lokale DPL 46–77 und WarenkorbAbschlussValidator." -->

<!-- end_slide -->

Kontextübernahme: nicht einfach alles addieren
============================================

![image:width:100%](export/graphics/uebernahme.png)

<!-- speaker_note: "Die Fachdefinition unterscheidet ja, eingeschränkt und quellunabhängig sowie ausdrücklich nein für die Nutzerkennung. Immer übernehmen gilt beispielsweise für Lizenz und offene Pilotgruppen. Eingeschränkt heißt, dass beide Nutzer denselben Wert besitzen müssen, etwa bei Qualifikationen und geschlossenen Piloten. Sperrvermerke sind quellunabhängig: Eine betroffene Seite genügt. Die Anmeldung behält ihre nutzer-kennung. Das boolesche Katalogfeld unconditional-inheritance bildet diese fachlichen Fälle nicht vollständig ab. Es ist insbesondere kein Beleg, dass der PolicyProcessor selbst die zwei Nutzergruppen vereinigt oder schneidet. Der gezeigte Library-Pfad erhält bereits eine effektive Gruppenmenge. Deshalb muss für echte Tokenpfade die vorgelagerte Bereitstellung untersucht werden; unsere lokalen DPL-Regeltests belegen sie nicht. Die Begriffe Hauptnutzer/Kontextnutzer werden in der Fachdefinition teilweise uneinheitlich eingesetzt; an konkreten Beispielen lieber handelnde Person und vertretener VB sagen. Quellen: Fachdefinition, Loader und PolicyProcessor." -->

<!-- end_slide -->

qes ist nicht vb-qes
===================

<!-- new_lines: 3 -->
<!-- column_layout: [1, 2, 2, 1] -->
<!-- font_size: 2 -->
<!-- column: 1 -->

**qes**

Regulärer\
Qualifikationswert.

VB-Zweig prüft `qes`.

<!-- column: 2 -->

**vb-qes**

Nur der vertretene VB\
hat die Qualifikation.

Assistenzzweig prüft\
`vb-qes`.

<!-- speaker_note: "qes und vb-qes sind zwei ausdrücklich im Modell definierte Werte von dvag-erlaubnisse. vb-qes bedeutet laut Katalog: Nur der vertretene VB hat QES. Das Präfix vb- ist kein Operator, den die Engine auf beliebige Attribute anwenden würde. Die Auth-Lib wandelt qes auch nicht automatisch in vb-qes um. Im Fremdkontext beschreibt der fachliche Grundvertrag eingeschränkte Übernahme; der konkrete Zusatzwert kennzeichnet den Fall nur des vertretenen VBs. In der aktuellen Abschluss-DPL prüft der VB-/Vertretungszweig qes, der Assistenzzweig vb-qes. Gleiche Rolle mit anderem Attributwert kann deshalb anders entscheiden. Der Fall, in dem beide Seiten eine Qualifikation haben, lässt sich nicht allein aus unserer Formulierung zu einer allgemeinen gewünschten Freigabe ableiten: Die wirkliche Gruppenbereitstellung und die konkrete Fachregel müssen zusammenpassen. Heute ist vb-qes katalogisiert, und die HTTP-Testverträge erwarten Assistenz mit derl-vb-qes positiv; die ältere Kataloglücke nicht mehr als aktuell darstellen. Quelle: Quellenstand 19.10.2026." -->

<!-- end_slide -->

Vom Token-Claim zum Modellattribut
=================================

![image:width:100%](export/graphics/mapping.png)

<!-- speaker_note: "realm_access.roles wird mit den bekannten Modellrollen geschnitten. groups werden am ersten Bindestrich getrennt: derl-qes ergibt über group-prefix derl das Attribut dvag-erlaubnisse mit dem Wert qes. Weitere Bindestriche bleiben Teil des Werts, also ist derl-vb-qes technisch ein Wert vb-qes und kein zweiter Mapping-Schritt. Der Mapper akzeptiert nur passende Optionen oder Regex-Werte. Unbekannte Rollen oder Werte können vor der Engine-Auswertung verschwinden; alles im Token ist daher nicht automatisch ein DPL-Attribut. Kennungen ergänzt der Processor ausdrücklich aus Claims. Zur Auswertung gehen eine Rollenmenge und eine gemeinsame Attributmap, keine separate Map pro Rolle oder Person. allowed-attributes ist eine Regelvalidierungsgrenze; nicht mit dem Besitz einer Rolle automatisch alle zulässigen Attribute behaupten. Damit endet der ungefähr 20-minütige Rollen-/Attributblock. Quelle: Auth-Lib PolicyProcessorImpl im Release 2.0.1." -->

<!-- end_slide -->

Eine DPL-Regel lesen
===================

<!-- new_lines: 3 -->
<!-- column_layout: [1, 8, 1] -->
<!-- column: 1 -->
<!-- font_size: 1 -->

**Zwei Zweige derselben QES-Schulungs-Policy**

```text
vb (dvag-erlaubnisse = qes)
assistenz-std (dvag-erlaubnisse = vb-qes)
```

<!-- new_lines: 2 -->
<!-- font_size: 2 -->

`vb` + `qes`: VB-Zweig erfüllt.

`assistenz-std` + `qes`: Assistenzzweig nicht erfüllt.

Regelausschnitt, keine vollständige DPL-Datei.

<!-- speaker_note: "Fünf Minuten DPL-Leseverständnis, kein vollständiger Sprachkurs. Das Bild zeigt zwei echte Regelausschnitte der QES-Schulungs-Policy, keine eigenständig vollständige Datei. Links steht die Berechtigungsrolle, in Klammern die Attributbedingung. vb verlangt dvag-erlaubnisse gleich qes; assistenz-std verlangt vb-qes. Der Gleichheitsvergleich arbeitet auf der Wertemenge, nicht auf einer freien Beschreibung des Nutzers. Zeilen verschiedener Rollen sind alternative Wege zur gleichen Policy. Eine VB-Anmeldung mit qes erfüllt den ersten Zweig; assistenz-std mit ausschließlich qes erfüllt den gezeigten Assistenzzweig nicht. Die vollständige aktuelle DPL enthält weitere Rollen, unter anderem die STD-OS-Ausprägungen. Die positive Policy wird später als Ergebnis in der Anmeldung sichtbar. Quelle: aktuelle lokale DPL 79–90; die Regelausschnitte isolieren den jeweiligen Zweig." -->

<!-- end_slide -->


Welche Regeln sind tatsächlich geladen?
======================================

<!-- new_lines: 3 -->
<!-- column_layout: [1, 2, 2, 1] -->
<!-- font_size: 2 -->
<!-- column: 1 -->

**Fachlicher Vertrag**

Was soll gelten?

<!-- new_lines: 2 -->

**Katalog und DPL**

Was ist in dieser\
Version definiert?

<!-- column: 2 -->

**Laufzeitressourcen**

Was ist wirklich geladen?

<!-- new_lines: 2 -->

**Testbeleg**

Welche Grenze wurde\
tatsächlich geprüft?

<!-- speaker_note: "Wir unterscheiden fachlichen Vertrag, versionierte Dateien, geladene Ressourcen und den jeweiligen Testbeleg. Aktuell deklariert der Abschluss Auth-Lib 2.0.1 und auth-policies-integration 1.87.0, dessen Quellen auf Katalog 1.11.0 verweisen. Die lokale Anwendung verwendet eine explizite -local.dpl über LocalAbschlussDplResourceProviderFactory; use-configmap-dpl ist eingecheckt false. Die aktuelle lokale Datei enthält zehn Policies, während die geprüfte zentrale Abschluss-DPL auf main weiterhin den alten Dreierzuschnitt besitzt. Deshalb nicht annehmen, dass eine zentrale Datei und der lokal demonstrierte Stand identisch sind. Auch ein Branch oder Environment-Deskriptor belegt keinen produktiven Rollout. Eine grüne direkte DPL-Matrix belegt weder Tokenmapping noch jede erlaubte Katalogrolle; ein Validator prüft eine andere Frage als ein fachlicher Laufzeittest. Diese Folie ist die Versionsdisziplin, kein Betriebskapitel. Quellenstand und Links stehen in quellen.md." -->

<!-- end_slide -->

Was prüfen wir auf welcher Ebene?
================================

<!-- new_lines: 3 -->
<!-- column_layout: [1, 4, 1] -->
<!-- font_size: 2 -->
<!-- column: 1 -->

**DPL-Regeltest**

Rolle + Attribute ergeben Policy-Ergebnisse.

**Fachlicher Integrationstest**

Vorgegebene Authorities schützen die Fachwirkung.

**HTTP-/Token-Integrationstest**

Signierter Testtoken durchläuft die Auth-Lib.

<!-- speaker_note: "Beginn Teil 2, insgesamt 20 Minuten. Den Wechsel in die IDE mündlich ankündigen; die nächsten drei Vergleichsfolien dienen als fachliche Anker und können vor dem jeweiligen Codebeispiel gezeigt werden. Der QES-Unit-Test liest echte lokale DPL und übergibt Rollen und Attribute direkt. Er belegt die Herleitung der Policy-Ergebnisse. Die fachlichen Integrationstests starten den Anwendungskontext, verwenden vorgegebene Authorities und prüfen reale Fachwirkungen mit Datenbank. MockMvc ist dort ohne Servletfilter aufgebaut, also kein Beleg für Tokenverarbeitung. Der HTTP-/Token-Test beim Eventfeed verwendet synthetische signierte Tokens und durchläuft die Auth-Lib. Auch das ist kein echter ZOB-Login und kein Produktions-IAM-Nachweis. Unit- und ausgewählte Integrationstests direkt in IntelliJ ausführen. MSSQL-Testcontainers und prozesslokales WireMock sind Testinfrastruktur, kein separat vorzuführender Docker-Anwendungsstack. Vor dem Talk einmal ausführen und Laufzeit prüfen; in dieser Deck-Erstellung wurde kein aktueller grüner Lauf behauptet. Quelle: quellen.md, Demo-Stationen." -->

<!-- end_slide -->

Eine Policy reicht nicht für jeden Abschluss
===========================================

![image:width:100%](export/graphics/einwilligung.png)

<!-- speaker_note: "Schematischer Vergleich normaler VB-Zugänge. Beide Anmeldungen haben Tätigen; derselbe Abschluss gehört nur zu Kontext A. Weitere fachliche Voraussetzungen bleiben erfüllt und konstant. Die Anwendung prüft also zusätzlich die konkrete Zuordnung. Das einfache A-/B-Bild ersetzt nicht die genauere Vertreter-/Referenzobjektlogik. Im Code zuerst AuthLibConfiguration nur kurz einordnen, dann -local.dpl Aufrufen/Tätigen, EinwilligungenController GET/PATCH, eigene SpEL-Ausdrücke und AccessAuthorizationServiceV2.vbAuth zeigen. Die eigenen hasPolicy-Ausdrücke erwarten die vollständige POLICY_-Authority. Der gewählte Fachtest hat noch ein anderes klares Kontrollpaar: Temporäre IDVB darf lesen, ihr PATCH ohne Tätigen-Policy wird abgelehnt, Readback bleibt unverändert; derselbe PATCH gelingt anschließend mit passender Berechtigung. Positivtest Tätigenpolicy erlaubt das Speichern einer Einwilligung und Negativtest Temporäre IDVB-Vertretung darf lesen aber keine Einwilligung ändern in AbschlussBerechtigungenIntegrationTest 133–175 ausführen. Die konkrete Objektgrenze ist zusätzlich durch AccessAuthorizationServiceV2RealIntegrationTest belegt, nicht fälschlich dem fehlende-Policy-Test zuschreiben. Code und Tests von Einwilligung und QES teilen sich die ersten 16 Minuten. Vollständige Pfade stehen in quellen.md." -->

<!-- end_slide -->

Dieselbe Rolle, eine zusätzliche Erlaubnis
========================================

![image:width:100%](export/graphics/qes.png)

<!-- speaker_note: "Der fortgeschrittene Fall ergänzt ein Erlaubnisattribut. Nur der VB-Zweig der QES-Schulungs-Policy ist hier isoliert: vb ohne und mit qes. In beiden Fällen bleiben Aufrufen und Tätigen erlaubt; die zusätzliche QES-Policy und das Schulungsflag unterscheiden sich. qes ist ein Wert von dvag-erlaubnisse. In der IDE lokale DPL 79–90 zeigen; AbschlussPoliciesTest.vergibt Abschlussberechtigungen nach Sicherheitsrolle und QES-Erlaubnis ausführen, die VB-Fälle und die Aussagen zu Aufrufen/QES/Tätigen erklären. Dann AbschlussControllerV2.getNewAbschluss, AbschlussUseCaseService.createVermoegensberaterDTO, BerechtigungRolleService.hasQesKundenidentifikationVorOrtPermission und den Mapper zu gueltigeQesSchulungVorhanden verfolgen. Der Integrationstest Abschlussabruf prüft Aufrufpolicy und liefert das QES-Schulungsrecht verwendet dasselbe Objekt: mit Aufrufen+QES 200/true, mit Aufrufen ohne QES 200/false, ohne Aufrufen 403. Dieser Test gibt Authorities vor, belegt also Verwendung, nicht Herleitung. Den Unterschied ausdrücklich sagen. Ein positives Flag ist kein vollständig ausgeführter QES-Prozess. Assistenz und vb-qes sind auf Nachfrage eigener Zweig. Die ersten 16 Minuten von Teil 2 nicht überschreiten; die letzten vier sind für Migration reserviert." -->

<!-- end_slide -->

Eine Migration kann Berechtigungen verändern
==========================================

![image:width:100%](export/graphics/migration.png)

<!-- speaker_note: "Vier Minuten. Zwei unabhängige Vergleichsfälle zeigen den Wechsel der Entscheidungsregel, keine drei nacheinander ausgeführten Sicherheitsprüfungen. Früher entschied permission.ki.abschluss.lesen als Client-Permission. Der Standard-PolicyProcessor verarbeitet diese Client-Rolle nicht als DPL-Eingabe. Zwei sonst gleiche Tokens mit/ohne diese Permission sind für DPL daher ununterscheidbar. Die gewählte neue Regel verlangt service-account und eine freigegebene Dispatcher-Kennung. Dispatcher ohne alte Permission gewinnt Zugriff; anderer Service Account mit alter Permission verliert ihn. Das ist keine bewiesene Rekonstruktion aller IAM-Zuweisungen. Historischen korrigierten Kompatibilitätsstand 305547744 in application.yml und die finale lokale DPL 103–106 vergleichen. Der vorherige rohe Authority-String war zusätzlich ein technischer Formatfehler und ist nicht mit der bewussten Rechteänderung zu verwechseln. Die zwischenzeitliche pauschale service-account-Regel wurde verworfen. In SecurityFilterIntegrationTest die Gruppen eventfeed erlaubt Dokument Dispatcher mit und ohne bisherige Client-Leseberechtigung sowie eventfeed verweigert andere Service Accounts mit und ohne bisherige Client-Leseberechtigung ausführen und erklären. Sieben Parameterfälle einschließlich fehlender Service-Account-Rolle, 559–605. Die Tokens sind signiert und synthetisch; ein heutiger Lauf belegt nur die neue Regel, für vorher benötigen wir die historische Quelle. Kein produktiver Token-/Rolloutnachweis. Die alte Session belegt nur ein identifiziertes Aufruferkonto im untersuchten Zeitraum, keine vollständige Consumerinventur." -->

<!-- end_slide -->

Was bleibt hängen?
=================

<!-- new_lines: 3 -->
<!-- column_layout: [1, 4, 1] -->
<!-- font_size: 3 -->
<!-- column: 1 -->

- Gemeinsame Regeln statt Sonderbändchen.
- Policy ist nicht konkreter Objektzugriff.
- Migration ist nicht nur Umbenennen.

<!-- speaker_note: "Nach dem Rundgang kurz zurück in die Präsentation. Drei Aussagen: Erstens erklären gemeinsame Regeln, wie fachliche Voraussetzungen eine Grundberechtigung ergeben; wir ersetzen nicht einfach Sonderbändchen durch ein neues Wort. Zweitens ist eine erlaubte Policy nicht dasselbe wie Zugriff auf jedes konkrete Objekt; die Anwendung behält ihre eigenen Zustands- und Zuordnungsprüfungen. Drittens ist eine Migration nicht automatisch verhaltensgleich. Fehlende Modelleingaben, neue Freigaberegeln und echte technische Fehler unterscheiden und konkrete Gewinner-/Verliererfälle testen. Das ist die Brücke zurück zum Club-Einstieg: Derselbe Ausweis trifft auf bewusst definierte Regeln. Nicht jede fehlende Policy nennt ihren Ablehnungsgrund. Fragen zu Diagnose, Kontextklassifikation und Provider sind im folgenden Anhang vorbereitet." -->

<!-- end_slide -->