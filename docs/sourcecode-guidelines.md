# Sourcecode Guidelines

Stand: 2026-06-23

Diese Guideline beschreibt die wichtigsten Regeln für wartbaren Sourcecode.

Grundsätzlich gelten die Best Practices des jeweiligen Stacks, Frameworks und Projekts. Diese Datei ist bewusst sprachneutral formuliert und gilt für TypeScript, JavaScript, Python, C#, Java, SQL-nahe Projekte und andere eingesetzte Technologien.

Die Guideline ergänzt projektspezifische Standards um wenige verbindliche Regeln, die besonders bei KI-gestützter Entwicklung wichtig sind.

## 1. Oberstes Prinzip

Code muss von Menschen verstanden, geprüft, debuggt und verantwortet werden können.

KI darf Entwicklung beschleunigen, aber nicht dazu führen, dass Code nur noch durch erneute KI-Nutzung wartbar ist.

## 2. Zentrale KI-Regel

KI darf nicht durch neue Varianten Probleme lösen, die eigentlich durch Verstehen und Erweitern bestehender Strukturen gelöst werden müssen.

Vor jeder neuen Funktion, Klasse, Datei, Komponente, Abfrage, Schnittstelle oder Hilfslogik muss geprüft werden:

1. Gibt es bereits etwas Ähnliches?
2. Gibt es bereits ein passendes Pattern?
3. Kann bestehender Code erweitert werden?
4. Kann bestehender Code parametrisiert oder konfiguriert werden?
5. Ist eine neue Struktur wirklich fachlich notwendig?

Erst suchen, dann erweitern, erst zuletzt neu erstellen.

## 3. Keine fachlichen Duplikate

Zwei unterschiedliche Implementierungen für denselben fachlichen Zweck sind ein Architekturproblem.

Nicht erwünscht sind insbesondere:

- zwei Clients für dieselbe Schnittstelle,
- zwei Validatoren für dasselbe Datenmodell,
- zwei Mapper für dieselbe Datenstruktur,
- zwei Formatierungsfunktionen für dieselbe Ausgabe,
- zwei Services oder Module für dieselbe Fachlogik,
- zwei Fehlerbehandlungsmechanismen für denselben Fall,
- zwei Dialogkomponenten für denselben UI-Zweck,
- zwei Tabellenbasiskomponenten für dieselbe Aufgabe,
- mehrere SQL-/Query-Varianten für dieselbe fachliche Abfrage ohne klaren Grund.

Wenn bestehender Code nicht ausreicht, wird er verbessert, erweitert oder refactored. Es wird keine zweite Variante daneben gebaut.

## 4. Keine Copy-Paste-Varianten

Wenn bestehender Code fast passt, darf er nicht kopiert und leicht verändert werden.

Stattdessen ist zu prüfen:

- Kann ein Parameter ergänzt werden?
- Kann eine Option ergänzt werden?
- Kann gemeinsame Logik extrahiert werden?
- Kann Verhalten über Konfiguration abgebildet werden?
- Kann die bestehende Funktion, Klasse, Komponente oder Abfrage erweitert werden?

Copy-Paste ist nur als kurzfristiger Zwischenschritt erlaubt und muss vor Abschluss der Änderung bereinigt werden.

## 5. Keine übergroßen Dateien

Sehr große Dateien sind zu vermeiden.

Richtwerte:

```text
Bis 300 Zeilen:          unkritisch
300 bis 600 Zeilen:      prüfen
600 bis 1.000 Zeilen:    begründen oder aufteilen
Über 1.000 Zeilen:       nicht akzeptabel ohne klare Begründung
Über 2.000 Zeilen:       grundsätzlich zu refactoren
```

Dateien mit 10.000, 20.000 oder 60.000 Zeilen sind nicht zulässig.

Neue Logik darf nicht in bereits übergroße Dateien eingebaut werden, wenn sie sinnvoll ausgelagert werden kann.

## 6. Klare Verantwortung

Jede Datei, Funktion, Klasse, Komponente, Abfrage und jedes Modul braucht eine klare Verantwortung.

Gute Dateinamen beschreiben den fachlichen oder technischen Zweck. Beispiele sind bewusst ohne konkrete Dateiendung formuliert:

```text
document-analysis.service
document-analysis.repository
document-analysis.mapper
document-analysis.validator
document-analysis.types
document-analysis.controller
document-analysis.routes
```

Schlechte Namen:

```text
helpers2
new-utils
misc-functions
main-logic
ai-generated
better-version
```

Neue Dateien dürfen nur entstehen, wenn ihre Verantwortung klar ist.

## 7. Best Practices des Projekts beachten

Neue Änderungen müssen sich an vorhandene Architektur, Namenskonventionen, Framework-Regeln und Projektmuster halten.

KI-Assistenten müssen vor Änderungen relevante Dateien lesen und bestehende Patterns berücksichtigen.

Nicht erlaubt:

- bestehende Architektur ohne Grund ersetzen,
- neue Dependencies ohne Begründung einführen,
- Fehlerbehandlung lokal neu erfinden,
- Validierung mehrfach unterschiedlich implementieren,
- große Umstrukturierungen ohne klaren Auftrag durchführen,
- bestehende Namens- und Strukturkonventionen ignorieren.

## 8. Definition of Done

Eine Codeänderung gilt erst als sauber abgeschlossen, wenn geprüft wurde:

- Wurde bestehender Code gesucht?
- Wurde keine bestehende Funktion unnötig neu erfunden?
- Wurde bestehende Logik erweitert statt kopiert?
- Wurde kein neues fachliches Duplikat erzeugt?
- Sind neue Dateien klar begründet?
- Wurde keine God-File weiter vergrößert?
- Bleibt der Code menschlich debugbar?
- Folgen die Änderungen den Best Practices des Projekts?
- Wurden Tests, Build oder manuelle Prüfungen berücksichtigt?

## 9. Kurzregel

Erst suchen, dann erweitern, erst zuletzt neu erstellen.

Keine Duplikate. Keine God-Files. Kein Code, den nur KI noch versteht.
