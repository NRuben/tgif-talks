# Migrationsgrenzen: warum Permissions nicht immer 1:1 zu Policies werden

Type: research
Label: wayfinder:research
Mode: AFK
Status: resolved
Assignee: Noah Ruben
Parent: [Auth-Lib und Policies: vom Berechtigungsmodell zum Abschluss](../map.md)
Blocked by: 03

## Question

Welche konkreten Grenzen einer verhaltensgleichen Migration wurden in der Session
**„Fixing branch PR after previous attempt“** diskutiert, und wie lassen sich diese
mit damaligem und aktuellem Abschluss-Code sowie vorhandenen Tests belegen?

Die tatsächlichen Gesprächsnachrichten einschließlich späterer Korrekturen auswerten.
Die Session über ihren Titel in der lokalen Session-Datenbank finden; bei mehreren Treffern
anhand des Abschluss-/Auth-Kontexts zuordnen und die ausgewerteten Sessions eindeutig benennen.
Session-Zugriff und vorhandene Quellen sind in [Quellen für Auth-Lib, Policies und Abschluss](../sources.md) beschrieben.

Für jeden belegten Fall die alte Prüfung, die neue Prüfung, einen konkreten unterscheidenden
Eingabefall und die Auswirkungen auf erlaubte Aktionen gegenüberstellen.
Beabsichtigte fachliche Änderungen, technische Modellgrenzen, Fehler und noch offene
Entscheidungen anhand der Quellen auseinanderhalten; keine Produktentscheidung selbst treffen.
Prüfen, ob die ausgewählten Beispiele Einwilligung und QES diese Migrationsgrenze bereits zeigen
oder ob ein anderes kurzes Beispiel nötig ist.

Aktueller geprüfter Checkout ist `/Users/Noah.Ruben/dev/dvag/wt-abschluss/develop`;
der frühere `WEBVP-36688-use-auth-lib`-Worktree existiert nicht mehr.
Historische Git-Stände beziehungsweise Sessionstellen als solche kennzeichnen.
Keine Tests, Builds oder Container starten, keine JARs inspizieren und keine Quellen ändern.

Das Ergebnis liefert belegte Aussagen und Beispielkandidaten für den Talk.
Ihre Auswahl und zeitliche Einordnung bleiben im IntelliJ-Entscheidungsticket.

Asset: [Recherche zu den Grenzen der 1:1-Migration](../assets/migrationsgrenzen.md).

## Answer

Die gesuchte Diskussion ist eindeutig zugeordnet:
`ses_ecb571840ffelMKK2laBHQS1FI`, „Fixing branch PR after previous attempt“,
am 13.10.2026 im Eventfeed-Worktree.
Sie betrifft die alte Client-Permission `permission.ki.abschluss.lesen`, nicht die bereits
bekannte Vertreterzugriffsvereinheitlichung oder den QES-Schulungswert.

Der Standard-PolicyProcessor bildet Client-Rollen aus `resource_access` nicht als DPL-Eingaben ab.
Die alte Permission-Prüfung und eine Regel aus `service-account` plus `nutzer-kennung`
sind daher nicht allgemein gleichwertig.
Ein freigegebener Dispatcher ohne alte Permission erhält nach der neuen Regel Zugriff;
ein anderer Service Account mit alter Permission wird nun abgewiesen.
Die aktuelle Kennungsliste ist die ausdrücklich gewählte spätere Einschränkung
(`seq 1758,1942,2037`); die zuvor diskutierte pauschale Service-Account-Regel ist überholt.
Der vorherige falsche Authority-String war dagegen ein technischer Fehler, der zunächst
mit einem Kompatibilitätsfix behoben wurde.

Das [Recherche-Asset](../assets/migrationsgrenzen.md) enthält den Entscheidungsverlauf mit
Sessionstellen, konkrete alte/neue Bedingungen, Vergleichsmatrix, Commitstände und Testassertions.
Der finale Code liegt im Eventfeed-Branch bei `b47373996`, nicht im geprüften `develop`-HEAD
`af66caa4b`; dort besteht zusätzlich eine abweichende lokale DPL-Änderung.

Die bestätigten Einwilligungs-/QES-Kontrollpaare zeigen diese konkrete Vorher-/Nachher-Grenze noch nicht.
Kleinster Zusatzkandidat ist der Eventfeed-Vergleich aus Konfiguration, finaler DPL-Regel und
vorhandenem parameterisiertem Positiv-/Negativtest.
Die Auswahl innerhalb der unveränderten 20 IntelliJ-Minuten bleibt beim HITL-Ticket.

Offen sind vollständige IAM-Zuweisungen, echte Tokenclaims und Deploymentnachweise.
„Genau ein identifiziertes Aufruferkonto im untersuchten 24-Stunden-Fenster“ ist belegt;
die Existenz nur eines möglichen oder berechtigten Consumers ist damit nicht bewiesen.
Keine Tests, Builds, Containerstarts, JAR-Inspektion oder Änderungen an Quellenrepositories ausgeführt.
