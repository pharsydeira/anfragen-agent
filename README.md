English | [Deutsch](README.de.md)

# anfragen-agent

A [Claude Code](https://claude.com/claude-code) skill that sorts and prioritizes customer inquiries and drafts replies ("Anfragen" is German for "inquiries"). It comes with two demo datasets from **fictitious** painting companies: "Farbenfroh" (German) and "Brightside Painting & Decorating" (English). All names, email addresses and inquiries are made up.

## What it does

For each inquiry the skill determines:

- **Category**: quote, appointment, complaint, invoice or emergency
- **Priority**: high, medium or low, with a short reason
- **Draft reply**: friendly and professional, in the language of the inquiry, with placeholders for anything a human has to decide

The result is written to a CSV file and an HTML overview for the browser. Category and priority are stored with their German values in the CSV; the English overview translates them.

## Requirements

- Claude Code
- Python 3.10 or newer (no additional packages)

## Usage

```sh
git clone https://github.com/pharsydeira/anfragen-agent.git
cd anfragen-agent
claude
```

Then, in Claude Code, type `/anfragen-bearbeiten en` for the English dataset or `/anfragen-bearbeiten` for the German one. Afterwards, open `overview_en.html` or `uebersicht.html` with a double-click.

To only regenerate the HTML from an existing results file:

```sh
# English
python .claude/skills/anfragen-bearbeiten/scripts/uebersicht.py --en

# German
python .claude/skills/anfragen-bearbeiten/scripts/uebersicht.py
```

## Files

| | English | German |
| --- | --- | --- |
| 15 sample inquiries | `inquiries_en.csv` | `anfragen.csv` |
| Assessments and draft replies | `results_en.csv` | `ergebnisse.csv` |
| Overview for the browser | `overview_en.html` | `uebersicht.html` |

The skill and the HTML script live in `.claude/skills/anfragen-bearbeiten/`.

## Notes

- Nothing is sent. Always review drafts before sending them.
- With real customer data, observe data protection law (GDPR) and do **not** commit the data to a public repository.

## License

[MIT](LICENSE)
