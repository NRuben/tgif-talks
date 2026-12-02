# Berechtigungsmodell: Begriffe, Rollen und Attribute belastbar erklären

Type: research
Label: wayfinder:research
Mode: AFK
Status: resolved
Assignee: Noah Ruben
Parent: [Auth-Lib und Policies: vom Berechtigungsmodell zum Abschluss](../map.md)
Blocked by:

## Question

Welches fachlich belegte Modell erklärt das Verhältnis von Permissions, Policies,
Rollen, DVAG-Erlaubnissen, Sperrvermerken und weiteren Rollenattributen für Teil 1?
Welche Aussagen beschreiben die Zielarchitektur, welche den vorhandenen Stand,
und welche bleiben in den Quellen offen oder widersprüchlich?

Ausgehend von [Quellen für Auth-Lib, Policies und Abschluss](../sources.md):
Rollen-/Attributkatalog, tatsächliche DPL-Dateien, Sperrvermerk-Planung und die Sessions
zu Rollen, Policy-Zuweisung, VB-QES und Sperrvermerken untersuchen.
Insbesondere Attributzuordnung, Kontextbezug, Gruppierung/Vererbung und die Grenzen
einer Policy gegenüber konkretem Objektzugriff nur so behaupten, wie Primärquellen sie tragen.

Das Ergebnis soll kanonische Begriffe, wenige reale Beispiele und didaktisch relevante
Abgrenzungen liefern, jeweils mit Beleg und Stand.
Sitzungsentscheidungen samt späteren Korrekturen berücksichtigen; keine Katalogzählungen
aus alten Notizen ungeprüft übernehmen.
Keine JARs untersuchen und keine Produktentscheidungen treffen.

Asset: [Recherche zum Berechtigungsmodell](../assets/berechtigungsmodell.md).

## Answer

Die [Recherche zum Berechtigungsmodell](../assets/berechtigungsmodell.md) belegt Begriffe,
Rollen-/Attributzuordnung, Kontext und Übernahme sowie reale Abschluss- und Sperrbeispiele.
Kernaussage: Rollen und Attribute sind Eingaben für DPL; erlaubte Policies ersetzen keinen
konkreten Objektzugriff (`PolicyProcessorImpl.process`, `PolicyEngineImpl.matches`,
`AbschlussSecurityExpressions`, jeweils mit fixierten Quellen im Asset).

Der zentrale Katalog `1.10.0` enthält `vb-qes` und Sperrvermerke; die deklarierte Abschluss-
Abhängigkeit `auth-policies-integration:1.30.0` referenziert noch Katalog `1.6.0` ohne beide.
Die später korrigierte Sperrplanung verwendet `NONE-OF` mit `inv`, `bank`, `vers`, ohne `vb-*`.
Offen bleiben tatsächliche Gruppen-/Ressourcen-Rollouts, die Innendienst-Ausnahme,
fehlende STD-OS-/VIP-/ABSL-Rollen sowie dokumentierte Unterschiede zwischen Fachdefinition
und Katalog; diese Faktenlücken und Folgefragen sind im Asset benannt.
