# StudyPilot

Wenn mehrere Prüfungen anstehen, ist es manchmal schwer zu entscheiden,
womit man anfangen soll. Für diese Entscheidung habe ich StudyPilot entwickelt.

In der Konsole gibst du für jedes Thema das Fach und den Prüfungstermin
(TT.MM.JJJJ) ein. Dann schätzt du auf einer Skala von 1 bis 5 ein, wie
schwierig das Thema ist und wie gut du es schon beherrschst.
Nach dem Lernen kannst du deinen Wissensstand aktualisieren.

## Wie StudyPilot die Themen sortiert

Die Priorität $P$ ist der Durchschnitt aus Schwierigkeit $D$,
Lernbedarf $L$ und Dringlichkeit $U$.

$$
P = \frac{D + L + U}{3}
$$

Je höher du deinen Wissensstand $M$ einschätzt, desto geringer ist dein Lernbedarf.

$$
L = 6 - M
$$

Für die Dringlichkeit zählt, wie viele Tage $t$ bis zur Prüfung bleiben.

$$
U(t) = 1 + \frac{28}{7 + t}
$$

Ich habe die Formel so gewählt, dass die Dringlichkeit eine Woche vor der
Prüfung bei 3 liegt und am Prüfungstag bei 5. Nach der Prüfung bleibt das
Thema in der Übersicht, erscheint aber nicht mehr in den Empfehlungen.

## Start

Du brauchst Python 3 und keine zusätzlichen Pakete.
Starte StudyPilot im Projektordner mit `python main.py`.
Die Daten werden lokal in der SQLite-Datei `studypilot.db` gespeichert.

Die Tests kannst du einzeln ausführen.

```
python test_recommender.py
python test_database.py
```
