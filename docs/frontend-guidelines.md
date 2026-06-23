# Frontend Guidelines

Stand: 2026-06-23

Diese Guideline beschreibt die grundlegenden Frontend-Regeln für Tools und Module, die eigenständig laufen oder in unsere Software eingebunden werden.

Ziel ist ein wiedererkennbares, professionelles und wartbares Frontend. Die Guideline ist bewusst kurz gehalten. Konkrete Farben, Abstände und visuelle Defaults werden nicht hier gepflegt, sondern in den zentralen Theme- und Styling-Dateien.

## 1. Grundsatz

Unsere Frontends sollen technisch, klar, ruhig und sachlich wirken.

Sie sollen:

- gut in bestehende Software eingebunden werden können,
- auch eigenständig mit einem Default-Theme sauber aussehen,
- kompakt und informationsdicht sein,
- zentrale Styles und Komponenten verwenden,
- nicht durch lokale Sonderlösungen unwartbar werden.

Nicht jedes Tool muss identisch aussehen. Es soll aber erkennbar zur gleichen Softwarewelt gehören.

## 2. Theme-Prinzip

Jedes Tool bringt ein vollständiges Default-Theme mit.

Wenn ein Tool in eine Host-Anwendung eingebunden wird, zum Beispiel per iframe, kann die Host-Anwendung ein User-, App- oder Runtime-Objekt mit Theme-Informationen übergeben.

Diese Host-Werte überschreiben die Defaults.

Priorität:

```text
1. Host-/User-Theme aus der einbindenden Anwendung
2. Projekt- oder Kunden-Theme des Tools
3. Default-Theme des Tools
```

Das Tool muss ohne Host-Theme sauber aussehen, darf aber nie so gebaut sein, dass Host-Farben später nur durch manuelles Umstyling einzelner Komponenten übernommen werden können.

## 3. Semantische Farbrollen

Komponenten verwenden keine zufälligen Farben, sondern semantische Theme-Rollen.

Pflichtrollen:

```text
primary
secondary
accent

background
surface
surface-muted
surface-elevated

text
text-muted
text-inverted

border
border-strong

success
warning
error
info
neutral
```

Die konkrete Farbe einer Rolle wird zentral im Theme definiert.

## 4. Zentrale Styles

Wiederkehrende Gestaltung wird zentral definiert.

Empfohlene Struktur:

```text
styles/
├── theme.css
├── base.css
├── layout.css
├── components.css
└── utilities.css
```

Die genaue Struktur darf je Projekt abweichen. Entscheidend ist, dass Standardfarben, Buttons, Dialoge, Tabellen, Formulare, Statusanzeigen und Fokuszustände nicht lokal in einzelnen Komponenten neu erfunden werden.

## 5. Komponenten statt Sonderlösungen

Wiederkehrende UI-Konzepte müssen als zentrale Komponenten oder zentrale Styles umgesetzt werden.

Dazu gehören insbesondere:

```text
Button
IconButton
Dialog
Table
List
FormField
Input
Select
Checkbox
StatusBadge
Message
Card
Panel
Toolbar
```

Eine Anwendung sollte nicht mehrere unabhängige Button-, Dialog-, Tabellen- oder Formularsysteme enthalten.

Wenn ein bestehendes UI-Konzept nicht ausreicht, wird es erweitert oder refactored. Es wird nicht stillschweigend eine zweite Variante daneben gebaut.

## 6. KI-Regel

KI darf nicht durch neue Varianten Probleme lösen, die eigentlich durch Verstehen und Erweitern bestehender Strukturen gelöst werden müssen.

Vor jeder neuen Komponente, CSS-Klasse oder UI-Variante ist zu prüfen:

1. Gibt es bereits eine passende Komponente?
2. Gibt es bereits einen passenden Style?
3. Gibt es bereits ein ähnliches Pattern?
4. Kann die bestehende Lösung erweitert werden?
5. Ist eine neue Lösung wirklich fachlich notwendig?

Nicht erwünscht sind:

- neue Dialogkomponenten für jeden Dialog,
- neue Buttonklassen für einzelne Buttons,
- neue Tabellenlayouts für jede Seite,
- lokale Farben pro Komponente,
- Copy-Paste-Styling mit kleinen Abweichungen.

## 7. Light Mode und Dark Mode

Tools sollen grundsätzlich für Light Mode und Dark Mode vorbereitet sein.

Das bedeutet:

- Farben kommen aus Theme-Tokens.
- Komponenten enthalten keine hart codierten Text-/Hintergrund-Kombinationen.
- Der aktive Modus wird zentral gesetzt.
- Host-Werte können die Theme-Tokens überschreiben.

## 8. Definition of Done

Eine Frontend-Änderung gilt erst als sauber abgeschlossen, wenn geprüft wurde:

- Nutzt die Änderung zentrale Theme-Werte?
- Funktioniert das Tool mit Default-Theme?
- Können Host-Farben das Default-Theme überschreiben?
- Wurde keine bestehende Komponente unnötig dupliziert?
- Sind Buttons, Dialoge, Tabellen und Formulare konsistent?
- Ist Styling zentral anpassbar?
- Kann ein Mensch die UI später ohne viele KI-Iterationsschleifen ändern?
