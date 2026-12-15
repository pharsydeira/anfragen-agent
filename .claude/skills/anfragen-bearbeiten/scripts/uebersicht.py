"""Prüft ergebnisse.csv und erzeugt daraus uebersicht.html (nur Standardbibliothek).

Mit --en: inquiries_en.csv und results_en.csv prüfen und overview_en.html erzeugen.
"""
import csv
import sys
from collections import Counter
from html import escape

KATEGORIEN = {"Angebot", "Termin", "Reklamation", "Rechnung", "Notfall"}
PRIOS = ["hoch", "mittel", "niedrig"]

EN = sys.argv[1:] == ["--en"]
if sys.argv[1:] and not EN:
    sys.exit("Aufruf: uebersicht.py [--en]")
ANFRAGEN, ERGEBNISSE, AUSGABE = (
    ("inquiries_en.csv", "results_en.csv", "overview_en.html") if EN
    else ("anfragen.csv", "ergebnisse.csv", "uebersicht.html")
)

# Anzeige in der englischen Übersicht. Die Werte in der CSV bleiben deutsch.
ANZEIGE = {
    "Angebot": "Quote", "Termin": "Appointment", "Reklamation": "Complaint",
    "Rechnung": "Invoice", "Notfall": "Emergency",
    "hoch": "high", "mittel": "medium", "niedrig": "low",
} if EN else {}


def zeige(wert):
    return ANZEIGE.get(wert, wert)


# Feste Texte der Vorlage: deutsch -> englisch.
TEXTE_EN = [
    ('lang="de"', 'lang="en"'),
    ("<title>Anfragenübersicht</title>", "<title>Inquiry overview</title>"),
    ("<h1>Anfragenübersicht</h1>", "<h1>Inquiry overview</h1>"),
    ("Kundenanfragen, kategorisiert und nach Priorität sortiert", "Customer inquiries, categorized and sorted by priority"),
    (">Dunkel<", ">Dark<"),
    ("'Hell' : 'Dunkel'", "'Light' : 'Dark'"),
    ("Anfragen gesamt", "Total inquiries"),
    ("Davon hohe Priorität", "High priority"),
    ("<small>Kategorien</small>", "<small>Categories</small>"),
    ("<label>Kategorie</label>", "<label>Category</label>"),
    ("<label>Priorität</label>", "<label>Priority</label>"),
    ("Demo mit frei erfundenen Daten. Antwortentwürfe vor dem Versand prüfen.", "Demo with fictitious data. Review draft replies before sending."),
    ("' von ' + karten.length + ' Anfragen'", "' of ' + karten.length + ' inquiries'"),
    ("'Keine Anfragen für diese Filter'", "'No inquiries match these filters'"),
]


def lesen(pfad):
    with open(pfad, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


anfragen = {a["id"]: a for a in lesen(ANFRAGEN)}
zeilen = lesen(ERGEBNISSE)

fehler = []
if sorted(z["id"] for z in zeilen) != sorted(anfragen):
    fehler.append(f"IDs in {ERGEBNISSE} und {ANFRAGEN} stimmen nicht überein")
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

kat_anzahl = Counter(z["kategorie"] for z in zeilen)


def chips(gruppe, werte):
    teile = [f'<button class="chip" data-gruppe="{gruppe}" data-wert="" aria-pressed="true">{"All" if EN else "Alle"}</button>']
    teile += [
        f'<button class="chip" data-gruppe="{gruppe}" data-wert="{w}" aria-pressed="false">{zeige(w).capitalize()}</button>'
        for w in werte
    ]
    return "".join(teile)


karten = "".join(
    f"""<article class="karte {z['prioritaet']}" data-prioritaet="{z['prioritaet']}" data-kategorie="{z['kategorie']}">
<div class="meta"><span class="badge">{zeige(z['prioritaet'])}</span><span>{zeige(z['kategorie'])}</span><span class="rechts">{escape(z['datum'])} · #{escape(z['id'])}</span></div>
<h2>{escape(z['betreff'])}</h2>
<p class="von">{escape(z['name'])} · {escape(z['email'])}</p>
<p class="nachricht">{escape(anfragen[z['id']]['nachricht'])}</p>
<p class="grund"><strong>{"Assessment" if EN else "Einschätzung"}</strong> {escape(z['begruendung'])}</p>
<details><summary>{"Draft reply" if EN else "Antwortentwurf"}</summary><div class="entwurf">{escape(z['antwortentwurf'])}</div></details>
</article>"""
    for z in zeilen
)

vorlage = """<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Anfragenübersicht</title>
<style>
:root{color-scheme:light;--bg:#f6f7f9;--flaeche:#fff;--rand:#e6e8ec;--text:#111827;--leise:#667085;--akzent:#4f5fd5;--weich:#f1f3f9;
--hoch:#b42318;--hoch-bg:#fee4e2;--mittel:#93540a;--mittel-bg:#fef0c7;--niedrig:#067647;--niedrig-bg:#dcfae6}
:root[data-theme=dark]{color-scheme:dark;--bg:#0d0f14;--flaeche:#161a22;--rand:#272d39;--text:#eef0f4;--leise:#98a2b3;--akzent:#8b98f0;--weich:#1e2430;
--hoch:#fda29b;--hoch-bg:#4c1d1b;--mittel:#fec84b;--mittel-bg:#42300b;--niedrig:#75e0a7;--niedrig-bg:#0c3526}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--text);font:16px/1.6 Inter,"Segoe UI Variable Text","Segoe UI",system-ui,sans-serif;transition:background .2s,color .2s}
main{max-width:1180px;margin:auto;padding:56px 24px}
header{display:flex;justify-content:space-between;align-items:center;gap:16px;margin-bottom:36px}
h1{margin:0;font-size:30px;letter-spacing:-.02em;line-height:1.2}
.sub{margin:6px 0 0;color:var(--leise)}
button{font:inherit;cursor:pointer;color:var(--text);background:var(--flaeche);border:1px solid var(--rand);border-radius:99px;padding:7px 16px;font-size:14px}
button:hover{border-color:var(--akzent)}
.kpis{display:grid;grid-template-columns:1fr 1fr 2fr;gap:18px;margin-bottom:36px}
.kpi{background:var(--flaeche);border:1px solid var(--rand);border-radius:18px;padding:22px 24px}
.kpi small{display:block;color:var(--leise);font-size:13px}
.kpi b{display:block;font-size:42px;line-height:1.2;margin-top:8px;letter-spacing:-.02em}
.kpi.alarm b{color:var(--hoch)}
.kats{display:flex;flex-wrap:wrap;gap:8px;margin-top:18px}
.kats span{background:var(--weich);border-radius:10px;padding:6px 11px;font-size:13px}
.filter{display:grid;gap:10px;margin-bottom:24px}
.zeile{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.zeile label{width:88px;color:var(--leise);font-size:13px}
.chip[aria-pressed=true]{background:var(--akzent);border-color:var(--akzent);color:var(--bg)}
.treffer{color:var(--leise);font-size:13px;margin:0 0 14px}
.raster{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(440px,100%),1fr));gap:18px;align-items:start}
.karte{background:var(--flaeche);border:1px solid var(--rand);border-radius:18px;padding:22px 24px;transition:border-color .2s}
.karte:hover{border-color:var(--akzent)}
.karte[hidden]{display:none}
.hoch{--p:var(--hoch);--p-bg:var(--hoch-bg)}.mittel{--p:var(--mittel);--p-bg:var(--mittel-bg)}.niedrig{--p:var(--niedrig);--p-bg:var(--niedrig-bg)}
.meta{display:flex;align-items:center;gap:10px;font-size:13px;color:var(--leise)}
.badge{background:var(--p-bg);color:var(--p);border-radius:99px;padding:3px 11px;font-weight:600;text-transform:capitalize}
.rechts{margin-left:auto}
.karte h2{font-size:18px;line-height:1.35;margin:16px 0 4px;letter-spacing:-.01em}
.von{margin:0;font-size:13px;color:var(--leise);overflow-wrap:anywhere}
.nachricht{margin:16px 0}
.grund{margin:0 0 16px;font-size:14px;color:var(--leise)}
.grund strong{color:var(--text);font-weight:600;margin-right:4px}
details{border-top:1px solid var(--rand);padding-top:14px}
summary{cursor:pointer;color:var(--akzent);font-weight:600;font-size:14px}
.entwurf{white-space:pre-wrap;margin-top:12px;padding:16px;background:var(--weich);border-radius:12px;font-size:15px}
footer{color:var(--leise);font-size:13px;text-align:center;margin-top:48px}
@media(max-width:760px){main{padding:32px 16px}.kpis{grid-template-columns:1fr 1fr}.kpi.breit{grid-column:1/-1}header{align-items:flex-start}.zeile label{width:100%}}
</style></head><body><main>
<header><div><h1>Anfragenübersicht</h1><p class="sub">Kundenanfragen, kategorisiert und nach Priorität sortiert</p></div>
<button id="theme">Dunkel</button></header>
<section class="kpis">
<div class="kpi"><small>Anfragen gesamt</small><b>__GESAMT__</b></div>
<div class="kpi alarm"><small>Davon hohe Priorität</small><b>__HOCH__</b></div>
<div class="kpi breit"><small>Kategorien</small><div class="kats">__KATS__</div></div>
</section>
<div class="filter">
<div class="zeile"><label>Kategorie</label>__F_KAT__</div>
<div class="zeile"><label>Priorität</label>__F_PRIO__</div>
</div>
<p class="treffer" id="treffer" aria-live="polite"></p>
<div class="raster">__KARTEN__</div>
<footer>Demo mit frei erfundenen Daten. Antwortentwürfe vor dem Versand prüfen.</footer>
</main>
<script>
const wurzel = document.documentElement, knopf = document.getElementById('theme');
function thema(t) { wurzel.dataset.theme = t; knopf.textContent = t === 'dark' ? 'Hell' : 'Dunkel'; }
thema(location.hash === '#dark' ? 'dark' : 'light');
knopf.onclick = () => thema(wurzel.dataset.theme === 'dark' ? 'light' : 'dark');
const wahl = {kategorie: '', prioritaet: ''}, karten = [...document.querySelectorAll('.karte')];
function filtern() {
  let n = 0;
  for (const k of karten) {
    k.hidden = Object.entries(wahl).some(([g, w]) => w && k.dataset[g] !== w);
    n += !k.hidden;
  }
  document.getElementById('treffer').textContent = n ? n + ' von ' + karten.length + ' Anfragen' : 'Keine Anfragen für diese Filter';
}
for (const c of document.querySelectorAll('.chip')) c.onclick = () => {
  wahl[c.dataset.gruppe] = c.dataset.wert;
  for (const o of document.querySelectorAll('.chip[data-gruppe=' + c.dataset.gruppe + ']')) o.setAttribute('aria-pressed', o === c);
  filtern();
};
filtern();
</script></body></html>
"""

kats = sorted(kat_anzahl, key=zeige)
werte = {
    "__GESAMT__": str(len(zeilen)),
    "__HOCH__": str(anzahl["hoch"]),
    "__KATS__": "".join(f"<span>{zeige(k)} <strong>{kat_anzahl[k]}</strong></span>" for k in kats),
    "__F_KAT__": chips("kategorie", kats),
    "__F_PRIO__": chips("prioritaet", PRIOS),
}
seite = vorlage
if EN:
    for deutsch, englisch in TEXTE_EN:
        assert deutsch in seite, deutsch
        seite = seite.replace(deutsch, englisch)
for marke, wert in werte.items():
    seite = seite.replace(marke, wert)
seite = seite.replace("__KARTEN__", karten)

with open(AUSGABE, "w", encoding="utf-8") as f:
    f.write(seite)
print(f"{AUSGABE} erstellt: {len(zeilen)} Anfragen, " + ", ".join(f"{anzahl[p]} {p}" for p in PRIOS))
