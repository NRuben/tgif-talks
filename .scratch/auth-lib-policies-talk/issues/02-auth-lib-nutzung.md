# Auth-Lib aus Anwendungssicht: den Weg zur Autorisierungsentscheidung erklären

Type: research
Label: wayfinder:research
Mode: AFK
Status: resolved
Assignee: Noah Ruben
Parent: [Auth-Lib und Policies: vom Berechtigungsmodell zum Abschluss](../map.md)
Blocked by:

## Question

Wie nutzt eine Anwendung die neue Auth-Lib und die Policy Engine entlang eines
nachvollziehbaren Ablaufs von Anmeldung und Kontext bis zur Autorisierungsentscheidung?
Welche Verantwortung trägt dabei die Anwendung, welche die Library und welche die Engine?

Ausgehend von [Quellen für Auth-Lib, Policies und Abschluss](../sources.md):
öffentliche Consumer-Dokumentation und Quellcode der lokalen Auth-Lib sowie die Sessions
zur Policy-Zuweisung und zum VB-Kontext prüfen.
Konkrete Einstiegs-APIs, Kontextaufbau, Policy-Bereitstellung und Auswertung so weit verfolgen,
wie sie aus zugänglichen Quellen belegt sind.
Insbesondere Permission vs. Policy, Authentifizierung vs. Autorisierung sowie allgemeine
Policy-Berechtigung vs. objektbezogene Freigabe unterscheiden.

Das Ergebnis soll eine belegte Ablaufbeschreibung und kleine, reale Consumer-Beispiele
für Teil 1 liefern; Zielbild, Implementierung und Quellenlücken getrennt ausweisen.
Versions-/Branch-Bezug nennen und keine internen Engine-Details erraten.
Keine JARs untersuchen, keine Tokens oder Zugangsdaten in die Ergebnisse übernehmen.

Asset: [Recherche zur Nutzung der Auth-Lib](../assets/auth-lib-nutzung.md).

## Answer

Recherchefrage am 2026-10-12 beantwortet.
Das [Recherche-Asset](../assets/auth-lib-nutzung.md) enthält den belegten Consumer-Ablauf,
reale Codeauszüge, Verantwortungsgrenzen, Git-Stände, Session-Fundstellen und IntelliJ-Kandidaten.

- Die Auth-Lib validiert das Token und wertet mit `PolicyProcessor` bereits beim Kontextaufbau Rollen und Attribute gegen die geladenen Policies aus.
- Die Anwendung erhält `POLICY_*`-Authorities und prüft weiterhin den konkreten Objektzugriff und ihre Fachregeln.
- Core-`hasPolicy` ergänzt `POLICY_`; das eigene Abschluss-SpEL-`hasPolicy` erwartet bereits die vollständige Authority.
- `isSameContext()` und vorhandene Kontextkennungen erkennen keinen VB-Kontext. Im untersuchten Abschluss-Branch existieren inzwischen eine Außendienst-Policy und der zusätzliche `vbKontext`-Guard.
- Die beiden priorisierten Sessions wurden als tatsächliche Gesprächsaussagen gelesen und mit dem Code abgeglichen; die zusätzliche PermissionEvaluator-Session belegt die ausdrücklich gewünschte Trennung von Policy und Objektzugriff.
- `getDebugInfo()` liefert Konfigurations-/Artefaktmetadaten, keine nutzerbezogenen Ablehnungsgründe. Eine fehlende Policy beweist insbesondere keinen Sperrvermerk.

Verbleibende Quellenlücken sind im Asset gekennzeichnet:
Engine-Explain-/Refresh-Verhalten, Zuordnung des lokalen Auth-Lib-HEADs zum Release-Artefakt,
Inhalte und Ressourcenpriorität des eingebundenen Policy-Artefakts sowie tatsächliches Deployment.
Der ConfigMap-Pfad ist im Code vorhanden, der eingecheckte Abschluss-Schalter steht auf `false`.
Diese Grenzen blockieren die belegte Erklärung der Consumer-Sicht nicht.
Tests, Builds und JAR-Inspektionen wurden nicht ausgeführt.

Abgleich der parallelen Ergebnisse: Die [Modellrecherche](../assets/berechtigungsmodell.md)
ergänzt Release-Belege für Policy-Mapping/Core-Authorities sowie Quellen zur Engine,
deklarierten Katalogversion und Classpath-Priorität.
Der Consumer-Bericht verlinkt diese Ergänzungen; tatsächliche Laufzeitbindung und Deployment
bleiben auch nach diesem Abgleich offen.
