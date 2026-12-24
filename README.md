# StudyPilot

StudyPilot ist eine Anwendung zur Organisation und Priorisierung
von Lernthemen. Ein selbst entwickelter mathematischer Algorithmus
empfiehlt, welche Themen zuerst gelernt werden sollten.

Die Anwendung richtet sich an Schülerinnen und Schüler,
Auszubildende, Studierende und selbstständig Lernende.

## Motivation

Ziel des Projekts ist es, Lernende bei einer effizienten Nutzung
ihrer Lernzeit zu unterstützen. Dabei werden nicht nur
Prüfungstermine, sondern auch der individuelle Wissensstand
und der Schwierigkeitsgrad berücksichtigt.

Gleichzeitig entwickle ich durch dieses Projekt meine Kenntnisse
in der Softwareentwicklung praktisch weiter.

## Funktionen

- Verwaltung von Fächern und Lernthemen
- Bewertung von Schwierigkeitsgrad und Wissensstand
- Dynamische Berechnung der verbleibenden Tage bis zur Prüfung
- Berechnung und Sortierung der Lernprioritäten
- Aktualisierung des Wissensstandes
- Ausschluss vergangener Prüfungen aus den Empfehlungen
- Persistente Datenspeicherung mit JSON
- Eingabevalidierung und automatisierte Basistests

## Empfehlungsalgorithmus

Die Lernpriorität basiert auf drei gleich gewichteten Faktoren:

- **Schwierigkeitsgrad (D)**
- **Lernbedarf (L)**
- **Dringlichkeit (U)**

Der Lernbedarf ergibt sich aus dem Wissensstand (M):

$$
L = 6 - M
$$

Die Dringlichkeit hängt von den verbleibenden Tagen bis zur
Prüfung (t) ab:

$$
U(t) = 1 + \frac{28}{7+t}
$$

Die Funktion basiert auf einer gebrochenrationalen Funktion,
die an folgende Anforderungen angepasst wurde:

| Tage bis zur Prüfung | Dringlichkeit |
|---:|---:|
| 0 | 5,00 |
| 7 | 3,00 |
| 14 | 2,33 |
| 21 | 2,00 |

Mit zunehmendem zeitlichen Abstand zur Prüfung nähert sich
die Dringlichkeit dem Grenzwert 1.

Die endgültige Lernpriorität wird folgendermaßen berechnet:

$$
P = \frac{D + L + U}{3}
$$

Je höher die Priorität, desto eher sollte das entsprechende
Thema gelernt werden.

## Projektstruktur

| Datei | Aufgabe |
|---|---|
| `main.py` | Benutzerinteraktion und Programmsteuerung |
| `recommender.py` | Berechnungslogik und Lernempfehlungen |
| `storage.py` | Persistente Datenspeicherung mit JSON |
| `test_recommender.py` | Tests der Berechnungslogik |
| `test_storage.py` | Tests der Datenspeicherung |

Die modulare Struktur trennt Benutzerinteraktion,
Berechnungslogik und Datenspeicherung voneinander.
Dadurch werden Wartung, Erweiterung und Tests erleichtert.

## Technologien

- Python 3
- JSON
- Git und GitHub

Die aktuelle Version benötigt keine externen Bibliotheken.

## Installation und Ausführung

```bash
git clone https://github.com/AndreTarqui/-StudyPilot.git StudyPilot
cd StudyPilot
python main.py
```

## Tests

```bash
python test_recommender.py
python test_storage.py
```

Die Speichertests verwenden temporäre Verzeichnisse,
um vorhandene Benutzerdaten nicht zu verändern.

## Roadmap

- [x] Mathematischer Empfehlungsalgorithmus
- [x] Interaktive Konsolenanwendung
- [x] Dynamische Prüfungstermine
- [x] JSON-Datenspeicherung
- [x] Automatisierte Basistests
- [ ] Relationale Datenbank mit SQLite
- [ ] Flask-Backend
- [ ] Weboberfläche mit HTML, CSS und JavaScript
- [ ] Bereitstellung der Webanwendung

## Entwickler

André Javier Tarqui Guevara