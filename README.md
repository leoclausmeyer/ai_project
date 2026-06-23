# profilsys AI Development Foundation

Dieses Repository enthält kurze, verbindliche Grundlagen für KI-gestützte Entwicklung.

Ziel ist nicht, jedes Projekt vollständig gleich zu machen. Ziel ist, Wildwuchs zu vermeiden:
- Frontends sollen wiedererkennbar, themefähig und zentral wartbar sein.
- Sourcecode soll menschlich debugbar bleiben.
- KI darf bestehende Strukturen nicht durch immer neue Varianten umgehen.

## Struktur

```text
docs/
├── frontend-guidelines.md
└── sourcecode-guidelines.md

styles/
└── theme.css

python/
└── theme.py
```

## Verwendung

Die Markdown-Dateien dienen als kurze Regeln für Entwickler und KI-Assistenten.

Die Datei `styles/theme.css` enthält konkrete Default-Tokens für Frontends. Komponenten sollen diese Tokens verwenden und keine lokalen Farben hart codieren.

Die Datei `python/theme.py` enthält eine einfache Alternative für Tools, die Theme-Werte in Python verwalten, mergen oder ausliefern.

## Wichtigste Regel

KI darf nicht durch neue Varianten Probleme lösen, die eigentlich durch Verstehen und Erweitern bestehender Strukturen gelöst werden müssen.
