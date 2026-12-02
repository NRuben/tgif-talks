# Sprechtext zum Einstieg: Permissions und Policies

Vom Vortragenden am 13.10.2026 bestätigt.
Die sichtbaren Folien dazu verwenden ASCII-Schaubilder mit knappen Beschriftungen.

Stellt euch vor, wir wollen sicherstellen, dass nur die richtigen Leute in einen Club hineinkommen.
Dafür gibt es unterschiedliche Möglichkeiten.
In unserem ersten Modell arbeiten wir mit Bändchen: Mit einem roten Bändchen kommt man in
Club A, mit einem grünen in Club B und mit einem blauen in Club C.
So können wir uns direkt zugewiesene Permissions vorstellen.
Das Bändchen steht für eine bereits erteilte Berechtigung.
Wenn jemand vor Club A steht, prüft der Türsteher nur: „Hast du ein rotes Bändchen?“
Wenn ja, darf die Person hinein.
Wenn nicht, bleibt sie draußen.
Wer diese Person ist, welche Eigenschaften sie hat oder warum sie das Bändchen bekommen hat,
ist für diese Prüfung erst einmal egal.
Vielleicht wurden bei der Ausgabe des Bändchens bestimmte Voraussetzungen geprüft,
vielleicht wurde es auch individuell vergeben.
An der Tür zählt nur noch, ob es vorhanden ist.
Natürlich kann eine Person mehrere Bändchen besitzen.
Mit einem roten und einem grünen kommt sie in Club A und Club B, aber nicht in Club C.
Hat sie alle drei Bändchen, kommt sie in alle drei Clubs.
Jetzt wechseln wir zum Policy-Modell.
Jeder Club hat weiterhin einen Türsteher, aber die Grundlage seiner Entscheidung verändert sich:
Der Club formuliert eine Regel, welche Voraussetzungen eine Person erfüllen muss.
Club A sagt beispielsweise: „Bei uns darf hinein, wer mindestens 18 Jahre alt ist.“
Club B sagt: „Bei uns darf hinein, wer mindestens 21 Jahre alt ist und die deutsche
Staatsangehörigkeit besitzt.“
Die Person zeigt an beiden Türen denselben Ausweis vor.
Die Informationen über sie ändern sich nicht.
Was sich unterscheidet, ist die Regel, die der jeweilige Türsteher darauf anwendet.
Eine 20-jährige Person mit deutscher Staatsangehörigkeit darf deshalb in Club A hinein,
erfüllt aber die Voraussetzungen von Club B noch nicht.
Der Türsteher entscheidet dabei nicht nach persönlichem Ermessen,
sondern wendet die festgelegte Policy seines Clubs an.
Der wichtige Unterschied ist also: Im Bändchen-Modell prüfen wir eine bereits zugewiesene Berechtigung.
Im Policy-Modell leiten wir die Berechtigung anhand einer Regel aus den relevanten
Eigenschaften der Person ab.
Übertragen wir das jetzt auf Vermögensberater, Assistenzen und Vertretungen.
Auf unserem sinnbildlichen Ausweis stehen dann beispielsweise die Berechtigungsrolle,
der Kontext, in dem jemand handelt, vorhandene Erlaubnisse und Qualifikationen
oder auch Sperrvermerke.
Eine Policy beschreibt, welche dieser Voraussetzungen für eine bestimmte Aktion relevant sind
und wie sie zusammenwirken.
Genau hier liegt ein wichtiger Vorteil gegenüber individuell zusammengestellten Permissions.
Stellen wir uns eine Assistenz vor, die gleichzeitig der Neffe eines Vermögensberaters ist.
Im Modell der individuellen Berechtigungsvergabe könnte diese Person alle möglichen
zusätzlichen Permissions erhalten.
Sie hätte dann gewissermaßen einen ganzen Arm voller besonderer Bändchen und dürfte mehr
als andere Assistenzen, obwohl sich das aus ihrer eigentlichen fachlichen Funktion
gar nicht erklären lässt.
Sie wäre eine Berechtigungs-Schneeflocke: ein individuell zusammengestellter Sonderfall.
Unser Ziel mit Policies ist, solche persönlichen Sonderkombinationen durch gemeinsame,
nachvollziehbare Regeln zu ersetzen.
Der Neffe soll dieselben Bedingungen erfüllen müssen wie jede andere vergleichbare Assistenz.
Wenn er mehr darf, soll es dafür einen fachlichen Grund geben, etwa eine andere
Berechtigungsrolle oder eine erforderliche Qualifikation.
Das bedeutet allerdings nicht, dass jede Assistenz automatisch genau dasselbe darf.
Die Rolle allein ist nicht die ganze Entscheidung.
Auch die relevanten Attribute und der Handlungskontext gehören dazu.
Der Grundsatz lautet vielmehr: Gleiche fachliche Voraussetzungen führen bei denselben Regeln
zu denselben Grundberechtigungen.
Policies machen Sonderfälle auch nicht technisch unmöglich.
Man kann weiterhin Ausnahmen modellieren.
Im angestrebten Modell sollen diese aber ausdrücklich und nachvollziehbar in den Regeln
beschrieben sein, statt als unerklärliche Sammlung zusätzlicher Berechtigungen
an einzelnen Personen zu hängen.
Am Ende kommt auch bei einer Policy eine eindeutige Antwort heraus: erlaubt oder nicht erlaubt.
In unserer technischen Umsetzung berechnet die Auth-Lib diese Policy-Ergebnisse
und stellt sie der Anwendung zur Prüfung bereit.
Der entscheidende Unterschied liegt deshalb nicht darin, dass wir plötzlich keine
Ja-Nein-Prüfung mehr hätten, sondern darin, wie dieses Ergebnis zustande kommt.
Und eine letzte Unterscheidung bleibt wichtig: Dass eine Assistenz grundsätzlich eine
bestimmte Aktion ausführen darf, bedeutet noch nicht, dass sie diese Aktion an jedem
beliebigen Abschluss ausführen darf.
Die Policy beantwortet die Frage nach der grundsätzlichen Berechtigung.
Ob der konkrete Abschluss zum zulässigen Kontext dieser Person gehört,
prüft die Anwendung zusätzlich.
