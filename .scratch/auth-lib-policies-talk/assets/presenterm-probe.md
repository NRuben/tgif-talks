---
options:
  implicit_slide_ends: false
---

<!--
Wegwerfbare Presenterm-Probe, keine vollständige Präsentation.
Sieben visuelle Stationen für die gemeinsame Beurteilung von Diagrammen und Erklärdichte.
Alle sieben Folien verwenden vorab gerenderte SVG-Illustrationen für Ghostty.
Ohne Titelmetadaten, damit keine sechste, automatische Titelfolie entsteht.
-->

Permissions: Hast du das Bändchen?
================================

![image:width:100%](graphics/export/permissions.png)

<!-- speaker_note: "Beginn des bestätigten Club-Sprechtexts. Die Bändchen sind direkt zugewiesene Permissions. An der Tür zählt nur ihr Vorhandensein; wie sie vergeben wurden, ist eine vorgelagerte Frage. Mehrere Bändchen erlauben mehrere Clubs." -->

<!-- end_slide -->

Policies: Derselbe Ausweis, andere Regeln
=======================================

![image:width:100%](graphics/export/policies.png)

<!-- speaker_note: "Fortsetzung des Club-Sprechtexts. Die Informationen bleiben gleich; jeder Club legt seine Regel fest, der Türsteher wendet sie an. Ab 18 beziehungsweise ab 21, nicht über 18. Die abstrakte Metapher ist noch keine Darstellung der konkreten Auth-Lib-Architektur." -->

<!-- end_slide -->

Gemeinsame Regeln statt Sonderbändchen
=====================================

![image:width:100%](graphics/export/gemeinsame-regeln.png)

<!-- speaker_note: "Hier das Neffen-Beispiel erzählen. Gemeinsame Regeln sind das Ziel, nicht die technische Unmöglichkeit von Ausnahmen. Gleiche relevante Rollen und Attribute im Handlungskontext ergeben bei denselben Regeln dieselben Grundberechtigungen. Dieselbe Assistenzrolle allein genügt nicht für gleiche Ergebnisse. Unterschiede müssen fachlich erklärbar sein. Überleitung: Was steht auf unserem Ausweis? Berechtigungsrollen, Kontext, Erlaubnisse, Qualifikationen, Sperrvermerke." -->

<!-- end_slide -->

Von den Angaben zur Policy
=========================

![image:width:100%](graphics/export/auth-lib.png)

<!-- speaker_note: "Diese Probe springt vom Einstieg zum späteren Ablaufkapitel; dazwischen liegen in der vollständigen Präsentation Rollen, Attribute und DPL. Rollen und Gruppen werden gefiltert beziehungsweise gemappt; nicht jeder rohe Claim wird ein Policy-Attribut. Der PolicyProcessor ruft die separat gepflegte Engine während des Authentifizierungskontext-Aufbaus auf. Eine spätere Policy-Abfrage prüft das Ergebnis, sie startet nicht je Annotation die Auswertung neu. Katalog und DPL kommen aus einer konfigurierten Quelle, nicht aus dem Token. Keine Abschluss-ID ist Eingabe dieser Auswertung." -->

<!-- end_slide -->

Eine Policy reicht nicht für jeden Abschluss
===========================================

![image:width:100%](graphics/export/einwilligung.png)

<!-- speaker_note: "Schematischer Vergleich normaler VB-Zugänge, keine pauschale Regel für Kunden-/SMS-/Sonderzugänge. Beide Anmeldungen besitzen die Tätigen-Policy; derselbe Abschluss ist nur Kontext A zugeordnet. Sonstige fachliche Voraussetzungen sind in diesem Vergleich erfüllt und unverändert. Die Anwendung prüft zusätzlich den konkreten Objektzugriff. Die einfache A-/B-Darstellung ersetzt nicht die genauere Vertreter- und Referenzobjektlogik. Vorhandene Quellen: EinwilligungenController, MethodSecurityConfig und AccessAuthorizationServiceV2; die Modellgrenze ist in der Abschluss-Recherche und deren Objektzuordnungstests belegt. Die Folie behauptet nicht, dass genau dieser schematische Vergleich der ausgewählte Einwilligungs-Integrationstest ist. Der konkrete Test zeigt zusätzlich das Fehlen der Tätigen-Policy und den unveränderten Readback. Den Wechsel zum Code mündlich ankündigen, nicht im Bild beschriften." -->

<!-- end_slide -->

Dieselbe Rolle, eine zusätzliche Erlaubnis
========================================

![image:width:100%](graphics/export/qes.png)

<!-- speaker_note: "Die Darstellung isoliert den VB-Zweig der vorhandenen QES-Schulungs-Policy, sie ist weder vollständige DPL noch eine Regel für alle Rollen. qes ist ein Wert von dvag-erlaubnisse. Mit Rolle vb ohne qes bleiben Aufrufen und Tätigen erlaubt, die QES-Schulungs-Policy fehlt. Mit qes wird sie zusätzlich erlaubt. Im erlaubten Abschlussabruf wird das Policy-Ergebnis als Schulungsflag verwendet; Objektzugriff und weitere Voraussetzungen werden hier konstant gehalten. Der DPL-Unit-Test belegt die Herleitung, der fachliche Integrationstest prüft die Verwendung vorgegebener Authorities. Ein positives Schulungsflag ist kein Nachweis eines vollständig durchgeführten QES-Prozesses. Assistenz verwendet einen eigenen Zweig mit vb-qes; bei Bedarf gesondert erklären." -->

<!-- end_slide -->

Eine Migration kann Berechtigungen verändern
==========================================

![image:width:100%](graphics/export/migration.png)

<!-- speaker_note: "Zwei voneinander unabhängige Vergleichsfälle, keine Abfolge von drei Sicherheitsprüfungen. Die Pfeile zwischen Alt und Neu bedeuten den Wechsel der Entscheidungsregel. Gemeint ist die frühere Client-Permission permission.ki.abschluss.lesen gegenüber der neuen Eventfeed-Policy aus service-account plus freigegebener Dispatcher-Kennung. Der Standard-PolicyProcessor erhält die alte Client-Permission nicht als DPL-Eingabe. Dispatcher ohne alte Permission gewinnt Zugriff; anderer Service Account mit alter Permission verliert ihn. Synthetische Testfälle und historische Konfiguration belegen den Unterschied, nicht eine vollständige IAM- oder Consumerinventur. Der Eventfeed ist keine Operation an einer konkreten Abschluss-ID. Für den Vergleich den historischen Kompatibilitätsstand 305547744 und die finale Kennungsregel verwenden, nicht die zwischenzeitliche pauschale Freigabe aller Service Accounts. Die Eventfeed-Integrationstests durchlaufen signierte synthetische Tokens. Der Wechsel nach IntelliJ bleibt mündlich. Das vereinbarte Zeitbudget des Eventfeed-Blocks bleibt vier Minuten." -->
