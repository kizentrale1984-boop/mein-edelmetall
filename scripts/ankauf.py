#!/usr/bin/env python3
"""Holt den besten Ankaufspreis (oberster Händler) für 1 oz Maple Leaf Gold und Silber von gold.de.
Benötigt Netzwerkfreigabe für www.gold.de. Ausgabe: JSON."""
import re, html, json, urllib.request
URL = "https://www.gold.de/ajax/schnellsuche.php?jahrgang=0&stueckelung=1%20oz&art={art}&anlageform=1&haendler_id=0&material={mat}&preis=1&seite=0&invest=0&get_filter_ausf=std&form_extra=vkseite&func=produkte"
def best(art, mat):
    req = urllib.request.Request(URL.format(art=art, mat=mat), headers={"User-Agent": "Mozilla/5.0", "X-Requested-With": "XMLHttpRequest"})
    s = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
    t = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)))
    rows = re.findall(r"Jahrgang: (\S+) (.*?) [\d.]+ /5 \(\d+\) (\d\d:\d\d) - Fehler melden .*?Spotpreis ([+-][\d,]+ %) ([\d.]+,\d\d) €", t)
    out = []
    for jg, name, zeit, spot, preis in rows:
        out.append({"haendler": name.strip(), "zeit": zeit, "spot_diff": spot, "preis": float(preis.replace(".", "").replace(",", "."))})
    if not out: raise SystemExit(f"Keine Ankauf-Zeilen für {mat} gefunden")
    top = out[0]
    return {"oberster": top, "hoechster": max(out, key=lambda r: r["preis"]), "anzahl": len(out)}
if __name__ == "__main__":
    print(json.dumps({"gold_maple_leaf_1oz": best(60, "gold"), "silber_maple_leaf_1oz": best(5, "silber")}, ensure_ascii=False, indent=1))
