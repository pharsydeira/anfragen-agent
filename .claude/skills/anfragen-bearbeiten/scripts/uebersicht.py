"""Prüft ergebnisse.csv und erzeugt daraus uebersicht.html (nur Standardbibliothek)."""
import csv
import sys
from collections import Counter
from html import escape

KATEGORIEN = {"Angebot", "Termin", "Reklamation", "Rechnung", "Notfall"}
PRIOS = ["hoch", "mittel", "niedrig"]


def lesen(pfad):
    with open(pfad, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


anfragen = {a["id"]: a for a in lesen("anfragen.csv")}
zeilen = lesen("ergebnisse.csv")

fehler = []
if sorted(z["id"] for z in zeilen) != sorted(anfragen):
    fehler.append("IDs in ergebnisse.csv und anfragen.csv stimmen nicht überein")
for z in zeilen:
    if z["kategorie"] not in KATEGORIEN:
        fehler.append(f"ID {z['id']}: ungültige Kategorie {z['kategorie']!r}")
    if z["prioritaet"] not in PRIOS:
        fehler.append(f"ID {z['id']}: ungültige Priorität {z['prioritaet']!r}")
    if not z["begruendung"] or not z["antwortentwurf"]:
        fehler.append(f"ID {z['id']}: Begründung oder Antwortentwurf fehlt")
if fehler:
    sys.exit("\n".join(fehler))

zeilen.sort(key=lambda z: (PRIOS.index(z["prioritaet"]), int(z["id"])))
anzahl = Counter(z["prioritaet"] for z in zeilen)

kacheln = "".join(
    f'<div class="kachel {p}"><b>{anzahl[p]}</b>Priorität {p}</div>' for p in PRIOS
)
karten = "".join(
    f"""<article class="{z['prioritaet']}">
<p class="meta"><span class="badge">{z['prioritaet']}</span> {escape(z['kategorie'])} · {escape(z['datum'])} · #{escape(z['id'])}</p>
<h2>{escape(z['betreff'])}</h2>
<p class="von">{escape(z['name'])} · {escape(z['email'])}</p>
<blockquote>{escape(anfragen[z['id']]['nachricht'])}</blockquote>
<p><strong>Begründung:</strong> {escape(z['begruendung'])}</p>
<details><summary>Antwortentwurf</summary><div class="entwurf">{escape(z['antwortentwurf'])}</div></details>
</article>"""
    for z in zeilen
)

seite = f"""<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Anfragenübersicht</title>
<style>
body{{font:16px/1.55 system-ui,sans-serif;background:#f3f4f6;color:#1f2937;margin:0;padding:32px 16px}}
main{{max-width:860px;margin:auto}}
h1{{margin:0}} .sub{{color:#6b7280;margin:4px 0 24px}}
.kacheln{{display:flex;gap:12px;flex-wrap:wrap;margin-bottom:24px}}
.kachel{{flex:1;min-width:140px;background:#fff;border-radius:10px;padding:14px;border-top:4px solid var(--f)}}
.kachel b{{display:block;font-size:28px}}
.hoch{{--f:#c62828}} .mittel{{--f:#b45309}} .niedrig{{--f:#2e7d32}}
article{{background:#fff;border-radius:10px;padding:16px 20px;margin-bottom:14px;border-left:5px solid var(--f)}}
article h2{{font-size:18px;margin:6px 0 2px}}
.meta,.von{{color:#6b7280;font-size:13px;margin:0}}
.badge{{background:var(--f);color:#fff;border-radius:99px;padding:2px 10px;margin-right:6px}}
blockquote{{margin:12px 0;padding:10px 14px;background:#f9fafb;border-radius:8px}}
summary{{cursor:pointer;font-weight:600}}
.entwurf{{white-space:pre-wrap;margin-top:10px;padding:12px 14px;background:#eef4ff;border-radius:8px}}
footer{{color:#6b7280;font-size:13px;text-align:center;margin-top:24px}}
</style></head><body><main>
<h1>Anfragenübersicht</h1>
<p class="sub">{len(zeilen)} Kundenanfragen, nach Priorität sortiert</p>
<div class="kacheln">{kacheln}</div>
{karten}
<footer>Demo mit frei erfundenen Daten. Antwortentwürfe vor dem Versand prüfen.</footer>
</main></body></html>
"""

with open("uebersicht.html", "w", encoding="utf-8") as f:
    f.write(seite)
print(f"uebersicht.html erstellt: {len(zeilen)} Anfragen, " + ", ".join(f"{anzahl[p]} {p}" for p in PRIOS))
