#!/usr/bin/env python3
"""Holt die Ankaufspreise (bester Händler gold.de) für alle Posten der App und schreibt preise.json.
Findet sich für einen Posten heute kein Angebot, bleibt sein letzter Preis stehen (mit altem Datum)."""
import json, os, sys, datetime
from zoneinfo import ZoneInfo
sys.path.insert(0, os.path.dirname(__file__))
from ankauf import hoechster, haendler_link

# id: (stueckelung, art, anlageform, material, nur_produkt, plausibel_von, plausibel_bis)
# anlageform 1 = Münzen, 2 = Münzbarren, 10 = Barren (Werte der gold.de-Verkaufen-Seiten)
POSTEN = {
    "gold":         ("1 oz",  60,  1,  "gold",   None,         500,  20000),   # Maple Leaf Gold
    "silber":       ("1 oz",  5,   1,  "silber", None,         5,    1000),    # Maple Leaf Silber
    "mb_fiji_15kg": ("15 kg", 0,   2,  "silber", "Münzbarren", 3000, 200000),  # gold.de: Münzbarren, verschiedene Hersteller
    "barren_15kg":  ("15 kg", 0,   10, "silber", None,         3000, 200000),  # kein Degussa-15-kg-Angebot, bester 15-kg-Silberbarren
    "mb_fiji_5kg":  ("5 kg",  0,   2,  "silber", "Münzbarren", 1000, 70000),   # ohne Motiv-Barren wie "Arche Noah"
    "mb_fiji_1kg":  ("1 kg",  0,   2,  "silber", "Münzbarren", 200,  14000),   # verschiedene Hersteller, ohne Motiv-Barren
    "mb_cook_5kg":  ("5 kg",  0,   2,  "silber", "Münzbarren", 1000, 70000),
    "kr_gold":      ("1 oz",  30,  1,  "gold",   None,         500,  20000),   # Krügerrand Gold
    "kr_silber":    ("1 oz",  362, 1,  "silber", None,         5,    1000),    # Krügerrand Silber
}
TAGE = ["Montag","Dienstag","Mittwoch","Donnerstag","Freitag","Samstag","Sonntag"]
now = datetime.datetime.now(ZoneInfo("Europe/Berlin"))
heute = f"{now:%d.%m.%Y}"
path = os.path.join(os.path.dirname(__file__), "..", "preise.json")
try:
    alt = json.load(open(path, encoding="utf-8"))
except Exception:
    alt = {}

out = {"stand": f"{TAGE[now.weekday()]}, {heute}, {now:%H:%M} Uhr"}
cache = {}
fehler = []
for k, (st, art, anl, mat, prod, lo, hi) in POSTEN.items():
    try:
        key = (st, art, anl, mat, prod)
        if key not in cache:
            cache[key] = hoechster(st, art, anl, mat, prod)
            cache[key]["link"] = haendler_link(cache[key].get("goto", ""))
        r = cache[key]
        if not lo < r["preis"] < hi:
            raise ValueError(f"unplausibel {r['preis']}")
        out[k] = {"preis": r["preis"], "haendler": r["haendler"].replace("verschiedene Hersteller ", ""), "zeit": r["zeit"], "datum": heute, "link": r["link"]}
    except Exception as e:
        fehler.append(f"{k}: {e}")
        if k in alt and alt[k].get("preis"):
            out[k] = dict(alt[k]); out[k].setdefault("datum", "früher"); out[k]["alt"] = True
        else:
            out[k] = {"preis": 0, "haendler": "kein Angebot", "zeit": "", "datum": "", "alt": True}
if fehler:
    print("Hinweise:", *fehler, sep="\n  ", file=sys.stderr)
if all(out[k].get("alt") for k in POSTEN):
    raise SystemExit("Kein einziger Preis abrufbar, preise.json bleibt unverändert.")
json.dump(out, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
