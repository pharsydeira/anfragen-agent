[English](README.md) | Deutsch

# anfragen-agent

Ein [Claude-Code](https://claude.com/claude-code)-Skill, der Kundenanfragen sortiert, priorisiert und Antworten vorformuliert. Als Beispiel dient der **frei erfundene** Malerbetrieb „Farbenfroh“. Alle Namen, E-Mail-Adressen und Anfragen sind fiktiv.

## Was er macht

Für jede Anfrage aus `anfragen.csv` bestimmt der Skill:

- **Kategorie**: Angebot, Termin, Reklamation, Rechnung oder Notfall
- **Priorität**: hoch, mittel oder niedrig, mit kurzer Begründung
- **Antwortentwurf**: freundlich und professionell, mit Platzhaltern für alles, was ein Mensch entscheiden muss

Das Ergebnis landet in `ergebnisse.csv` und in `uebersicht.html`, einer Übersicht für den Browser.

Der Skill antwortet in der Sprache der jeweiligen Anfrage. Zum Ausprobieren auf Englisch gibt es einen zweiten Datensatz des ebenfalls erfundenen Betriebs „Brightside Painting & Decorating“.

## Voraussetzungen

- Claude Code
- Python 3.10 oder neuer (keine zusätzlichen Pakete)

## Benutzung

```sh
git clone https://github.com/pharsydeira/anfragen-agent.git
cd anfragen-agent
claude
```

Dann in Claude Code `/anfragen-bearbeiten` eingeben. `uebersicht.html` lässt sich anschließend per Doppelklick öffnen.

Für den englischen Datensatz `/anfragen-bearbeiten en` eingeben. Das Ergebnis landet in `results_en.csv` und `overview_en.html`.

Nur die HTML aus einer vorhandenen `ergebnisse.csv` neu erzeugen:

```sh
python .claude/skills/anfragen-bearbeiten/scripts/uebersicht.py

# Englisch
python .claude/skills/anfragen-bearbeiten/scripts/uebersicht.py --en
```

## Aufbau

| Datei | Inhalt |
| --- | --- |
| `anfragen.csv` | 15 Beispielanfragen |
| `ergebnisse.csv` | Bewertungen und Antwortentwürfe |
| `uebersicht.html` | Übersicht für den Browser |
| `inquiries_en.csv` | 15 englische Beispielanfragen |
| `results_en.csv` | Englische Bewertungen und Antwortentwürfe |
| `overview_en.html` | Englische Übersicht für den Browser |
| `.claude/skills/anfragen-bearbeiten/` | Skill und HTML-Skript |

## Hinweise

- Es wird nichts versendet. Entwürfe vor dem Versand immer prüfen.
- Bei echten Kundendaten den Datenschutz (DSGVO) beachten und die Daten **nicht** in ein öffentliches Repository committen.

## Lizenz

[MIT](LICENSE)
