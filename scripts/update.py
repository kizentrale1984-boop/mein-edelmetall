#!/usr/bin/env python3
"""Holt die Ankaufspreise (bester Händler gold.de, Maple Leaf 1 oz) und schreibt preise.json."""
import json, os, sys, datetime
from zoneinfo import ZoneInfo
sys.path.insert(0, os.path.dirname(__file__))
from ankauf import best
TAGE = ["Montag","Dienstag","Mittwoch","Donnerstag","Freitag","Samstag","Sonntag"]
g, s = best(60, "gold")["hoechster"], best(5, "silber")["hoechster"]
now = datetime.datetime.now(ZoneInfo("Europe/Berlin"))
out = {"stand": f"{TAGE[now.weekday()]}, {now:%d.%m.%Y}, {now:%H:%M} Uhr",
       "gold": {"preis": g["preis"], "haendler": g["haendler"], "zeit": g["zeit"]},
       "silber": {"preis": s["preis"], "haendler": s["haendler"], "zeit": s["zeit"]}}
if not (500 < g["preis"] < 20000 and 5 < s["preis"] < 1000):
    raise SystemExit(f"Unplausible Preise: {out}")
path = os.path.join(os.path.dirname(__file__), "..", "preise.json")
json.dump(out, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False))
