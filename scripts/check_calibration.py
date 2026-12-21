#!/usr/bin/env python3
"""Tarkistaa sovituspisteet (data/calibration.json) ja laskee kuva-arvion tarkkuuden.

Tarkistukset:
  1. Järjestys: niteen sisällä kuvanumero ei saa pienentyä, kun lehtinumero kasvaa.
  2. Sama kuva: kaksi pistettä ei voi olla samalla kuvalla, jos niiden lehtiero on vähintään 1,5
     (yhdellä kuvalla on yksi aukeama).
  3. Piikki: yhden tai kahden pisteen ero (kuva − lehti) poikkeaa vähintään 3 kuvaa sekä edeltävästä
     että seuraavasta pisteestä, jotka ovat keskenään enintään 2 kuvan päässä. Sivulta luettuja
     (kenttä tarkistettu) pisteitä ei merkitä, koska ero voi oikeasti hypätä (lisälehdet, numerointivirheet).
  4. Käräjät: jokaisen pisteen pitää osua jonkin käräjien alkulehteen (index.html:n aineisto), paitsi
     väliotsikoiksi merkittyjen.
Kohdat 1 ja 2 ovat virheitä (paluukoodi 1), kohdat 3 ja 4 varoituksia: lue sivu sisältöhausta.

Tarkkuustesti: kukin piste jätetään vuorollaan pois ja sen kuva arvioidaan viereisistä pisteistä
samalla pyöristyksellä kuin sovelluksessa (Math.round).

Käyttö:  python3 scripts/check_calibration.py     (aja build_data.py ensin)
"""
import collections
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"


def folio_str(x):
    return "%d%s" % (int(x), "v" if x != int(x) else "")


def js_round(x):
    return math.floor(x + 0.5)


def read_meta():
    """Käräjät ja niteet index.html:n lopussa olevasta aineistosta (script-elementti kdata)."""
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    mark = '<script type="application/json" id="kdata">'
    a = html.find(mark)
    b = html.find("</script>", a)
    if a < 0 or b < 0:
        sys.exit("index.html: aineistoa (script-elementti kdata) ei löytynyt")
    meta = json.loads(html[a + len(mark):b]).get("meta")
    if not meta:
        sys.exit("index.html: aineisto on tyhjä; aja ensin scripts/build_data.py")
    return meta


def main():
    cal = json.loads((DATA / "calibration.json").read_text(encoding="utf-8"))
    meta = read_meta()
    errors, warnings, loo = [], [], []
    src = collections.Counter()
    checked = total = 0
    for v in cal["volumes"]:
        pts = sorted(v["starts"], key=lambda p: (p["folio"], p["page"]))
        name = "nide %s" % v["label"]
        for p in pts:
            total += 1
            src[p["source"]] += 1
            checked += 1 if p.get("tarkistettu") else 0
        for a, b in zip(pts, pts[1:]):
            where = "%s, lehdet %s ja %s" % (name, folio_str(a["folio"]), folio_str(b["folio"]))
            if b["page"] < a["page"]:
                errors.append("järjestys: %s, kuvat %d ja %d" % (where, a["page"], b["page"]))
            elif b["page"] == a["page"] and b["folio"] - a["folio"] >= 1.5:
                errors.append("sama kuva: %s, molemmat kuvalla %d" % (where, a["page"]))
        off = [p["page"] - p["folio"] for p in pts]
        for run in (1, 2):
            for i in range(1, len(pts) - run):
                a, b = off[i - 1], off[i + run]
                mid = range(i, i + run)
                if abs(a - b) <= 2 and all(abs(off[j] - a) >= 3 and abs(off[j] - b) >= 3 for j in mid) \
                        and not all(pts[j].get("tarkistettu") for j in mid):
                    warnings.append("piikki: %s, %s" % (name, ", ".join(
                        "lehti %s → kuva %d" % (folio_str(pts[j]["folio"]), pts[j]["page"]) for j in mid)))
        for i in range(1, len(pts) - 1):
            a, b, c = pts[i - 1], pts[i], pts[i + 1]
            if c["folio"] > a["folio"]:
                est = a["page"] + (b["folio"] - a["folio"]) * (c["page"] - a["page"]) / (c["folio"] - a["folio"])
                loo.append(abs(js_round(est) - b["page"]))
    # käräjät
    vol_label = {v["id"]: v["label"] for v in meta["vols"]}
    interm = {(v["id"], p["folio"], p["page"]) for v in cal["volumes"] for p in v["starts"] if "väliotsikko" in p.get("huom", "")}
    for v in meta["vols"]:
        for f, page, _, si in v["cal"]:
            if si < 0 and (v["id"], f, page) not in interm:
                warnings.append("ei käräjien alku: nide %s, lehti %s → kuva %d" % (v["label"], folio_str(f), page))
    nostart = [s for s in meta["ses"] if s[4] == 0]

    print("sovituspisteitä %d, joista sivulta tarkistettuja %d" % (total, checked))
    print("lähteet: " + ", ".join("%s %d" % kv for kv in src.most_common()))
    print("käräjiä %d, alkukuva %d:lla, ilman alkukuvaa %d" % (len(meta["ses"]), len(meta["ses"]) - len(nostart), len(nostart)))
    for s in nostart:
        print("  ilman alkukuvaa: nide %s, %s" % (vol_label[meta["vols"][s[0]]["id"]], s[2]))
    n = len(loo)
    pct = lambda k: 100.0 * sum(1 for e in loo if e <= k) / n
    print("tarkkuustesti (%d pistettä): sama kuva %.1f %%, enintään 1 kuvan ero %.1f %%, enintään 2 kuvan ero %.1f %%, suurin ero %d"
          % (n, pct(0), pct(1), pct(2), max(loo)))
    print("virheitä %d, varoituksia %d" % (len(errors), len(warnings)))
    for e in errors:
        print("  VIRHE " + e)
    for w in warnings:
        print("  varoitus " + w)
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
