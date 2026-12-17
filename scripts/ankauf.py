#!/usr/bin/env python3
"""Holt Ankaufspreise von gold.de (Verkaufen-Seiten, AJAX-Endpunkt schnellsuche.php).
Benötigt Netzwerkzugriff auf www.gold.de. Ausgabe: JSON."""
import re, html, json, urllib.parse, urllib.request

URL = ("https://www.gold.de/ajax/schnellsuche.php?jahrgang=0&stueckelung={st}&art={art}&anlageform={anlage}"
       "&haendler_id=0&material={mat}&preis=1&seite=0&invest=0&get_filter_ausf=std&form_extra=vkseite&func=produkte")
ZEILE = re.compile(r"(?:» )?([^»]*?) Einheit: \S+ \S+ (?:Jahrgang: \S+ )?(.*?) [\d.]+ /5 \(\d+\) (\d\d:\d\d) - Fehler melden"
                   r" .*?Spotpreis ([+-][\d,]+ %) ([\d.]+,\d\d) €")

def angebote(stueckelung, art, anlageform, material):
    """Alle Ankaufsangebote (Produkt, Händler, Zeit, Preis), so wie gold.de sie listet."""
    url = URL.format(st=urllib.parse.quote(stueckelung), art=art, anlage=anlageform, mat=material)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "X-Requested-With": "XMLHttpRequest"})
    s = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
    out = []
    for block in re.split(r'(?=<div class="pv-row)', s):
        t = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", block)))
        g = re.search(r'data-gotoid="([^"]+)"', block)
        for p, h, z, sp, pr in ZEILE.findall(t):
            out.append({"produkt": p.strip(), "haendler": h.strip(), "zeit": z, "spot_diff": sp,
                        "preis": float(pr.replace(".", "").replace(",", ".")),
                        "goto": "https://www.gold.de/goto/index.php?" + g.group(1) if g else ""})
    return out

def haendler_link(goto):
    """Direkter Link zum Händler: gold.de leitet per Refresh-Header weiter; sonst der gold.de-Link."""
    if not goto: return ""
    try:
        req = urllib.request.Request(goto, headers={"User-Agent": "Mozilla/5.0", "Referer": "https://www.gold.de/"})
        r = urllib.request.urlopen(req, timeout=20)
        m = re.search(r"url=(https?://\S+)", r.headers.get("refresh", "") or "")
        return m.group(1) if m else goto
    except Exception:
        return goto

def hoechster(stueckelung, art, anlageform, material, produkt=None):
    """Bester (höchster) Ankaufspreis; mit produkt nur Zeilen dieses Produktnamens (z. B. 'Münzbarren' ohne Motive)."""
    rows = angebote(stueckelung, art, anlageform, material)
    if produkt:
        rows = [r for r in rows if r["produkt"] == produkt]
    if not rows:
        raise LookupError(f"Keine Ankaufsangebote: {stueckelung} art={art} anlageform={anlageform} {material} {produkt or ''}")
    return max(rows, key=lambda r: r["preis"])

def best(art, mat):
    """Alte Schnittstelle: Maple Leaf & Co., 1 oz Münze."""
    rows = angebote("1 oz", art, 1, mat)
    if not rows: raise SystemExit(f"Keine Ankauf-Zeilen für {mat} gefunden")
    return {"oberster": rows[0], "hoechster": max(rows, key=lambda r: r["preis"]), "anzahl": len(rows)}

if __name__ == "__main__":
    print(json.dumps({"gold_maple_leaf_1oz": best(60, "gold"), "silber_maple_leaf_1oz": best(5, "silber")}, ensure_ascii=False, indent=1))
