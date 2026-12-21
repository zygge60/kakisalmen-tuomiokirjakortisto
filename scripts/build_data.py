#!/usr/bin/env python3
"""Rakentaa hakukoneen aineiston Käkisalmen tuomiokirjakortiston CSV-tiedostoista ja kirjoittaa sen ohjelman sisään.

Lukee:
  source/hakusanat.csv, source/ttsl.csv, source/tth.csv, source/ttp.csv
      Kansallisarkiston avoin data (ISO-8859-1), ks. source/README.md
  data/calibration.json
      käräjien alkusivut ja sivutunnukset digitoiduissa niteissä
  data/korjaukset.json
      lähteen virheellisten viitteiden ja asiasanojen, lehtinumerovirheiden ja väärien päiväysten korjaukset

Kirjoittaa:
  index.html
      aineisto tiedoston lopussa olevaan script-elementtiin kdata (niteet, käräjät, sanakirjat ja jutut);
      ohjelmakoodiin ei kosketa
  kakisalmen-tuomiokirjakortisto.html
      sama tiedosto toisella nimellä

Käräjät muodostetaan niteen lehtijärjestyksestä: uudet käräjät alkavat
A-merkinnästä (tai B-merkinnästä tai jutusta 1, kun numerointi alkaa alusta).
Ks. docs/menetelma.md, kohta Käräjien muodostus.

Käyttö:  python3 scripts/build_data.py
Vaatii vain Pythonin vakiokirjaston (3.8+).
"""
import collections
import csv
import datetime
import io
import json
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "source"
DATA = ROOT / "data"
HTML = ROOT / "index.html"
COPY = ROOT / "kakisalmen-tuomiokirjakortisto.html"
KDATA_OPEN = '<script type="application/json" id="kdata">'      # aineiston paikka index.html:n lopussa
KDATA_CLOSE = "</script>"

# Niteet: kortiston signum -> niteen vuodet
VOL_ORDER = ["ggII", "gg1", "gg2"] + ["gg%d" % n for n in range(3, 20)]
VOL_LABEL = {"ggII": "1636–1643", "gg1": "1657–1674", "gg2": "1675–1683"}
for n in range(3, 20):
    VOL_LABEL["gg%d" % n] = str(1681 + n)  # gg3 = 1684 ... gg19 = 1700

PARISHES = ["Ilomantsi", "Impilahti", "Jaakkima", "Joukio", "Kitee", "Kurkijoki", "Käkisalmi", "Liperi",
            "Pielisjärvi", "Pyhäjärvi", "Pälkjärvi", "Rautu", "Räisälä", "Sakkola", "Salmi", "Sortavala",
            "Suistamo", "Suojärvi", "Tiurula", "Tohmajärvi", "Uukuniemi"]
PARISH_ALIAS = {"tiurala": "Tiurula", "salmis": "Salmi", "sackula": "Sakkola", "sordawala": "Sortavala",
                "jougio": "Joukio", "uukunniemi": "Uukuniemi", "käkisalmen kaupunk": "Käkisalmi",
                "käkisalmen kaupunki": "Käkisalmi", "käkisalmen läänin": "Käkisalmi", "käkisalmi": "Käkisalmi"}

FAR = 10   # jatko-osa: numerointi jatkuu, mutta jutut ovat yli näin monen lehden päässä käräjistä
NEAR = 3   # samoin päivätty juttu liitetään viereisiin käräjiin, jos se on enintään näin monen lehden päässä


# ---------------------------------------------------------------- apufunktiot
def read_text(path):
    raw = path.read_bytes()
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError:
        return raw.decode("iso-8859-1")


def clean(s):
    return re.sub(r"\s+", " ", (s or "").replace("\u00a0", " ")).strip()


def norm_viite(v):
    """'gg1/785v/4' -> ('gg1', '785v', '4'); virheelliset -> None"""
    v = clean(v).replace(" ", "")
    m = re.match(r"^(gg(?:II|\d+))/([^/]+)(?:/(.+))?$", v, re.I)
    if not m:
        return None
    vol = "ggII" if m.group(1).lower() == "ggii" else m.group(1).lower()
    if vol not in VOL_LABEL:
        return None
    return vol, m.group(2).lower(), (m.group(3) or "").upper()


def folio_num(f):
    m = re.match(r"(\d+)\s*(v?)", f or "")
    return int(m.group(1)) + (0.5 if m.group(2) else 0) if m else None


def folio_end(f):
    """Lehtialueen loppu: '216-222v' -> 222.5; yksittäinen lehti -> sama kuin alku."""
    m = re.match(r"\d+v?-(\d+)(v?)", f or "")
    a = folio_num(f)
    if not m or a is None:
        return a
    return max(a, int(m.group(1)) + (0.5 if m.group(2) else 0))


def folio_str(x):
    return "%d%s" % (int(x), "v" if x != int(x) else "")


def parse_date(a):
    a = clean(a).replace(" ", "")
    m = re.match(r"(\d{4})\.(\d{1,2})\.(\d{1,2})", a)
    if m:
        return "%s-%02d-%02d" % (m.group(1), int(m.group(2)), int(m.group(3)))
    m = re.match(r"(\d{4})\.(\d{1,2})", a)
    if m:
        return "%s-%02d-00" % (m.group(1), int(m.group(2)))
    m = re.match(r"(\d{4})", a)
    return m.group(1) + "-00-00" if m else None


def case_order(c):
    if c in ("A", "B", ""):
        return (-1, c)
    m = re.match(r"(\d+)", c)
    return (int(m.group(1)) if m else 999, c)


def tok_parishes(s):
    """Käräjäkunnan (usein katkaistu) nimi -> lista mahdollisista pitäjistä kullekin osalle."""
    s = re.sub(r"^(Käkisalmi|K|kisalmi|salmi)/", "", clean(s))
    out = []
    for t in re.split(r"[,/]", s):
        t = t.strip()
        tl = t.lower()
        if not t:
            continue
        if tl in PARISH_ALIAS:
            out.append([PARISH_ALIAS[tl]])
            continue
        cand = [p for p in PARISHES if p.lower().startswith(tl)]
        if cand:
            out.append(cand)
    return out


def most_common_longest(counter):
    """Yleisin merkkijono. Jos se on katkennut (hakusanat.csv katkaisee ajan 27 merkkiin), sen pisin täysi muoto."""
    if not counter:
        return ""
    best = max(counter.items(), key=lambda kv: (kv[1], len(kv[0])))[0]
    if len(best) == 27 or best[-1:] in ("-", ",", "."):
        longer = [k for k in counter if k != best and k.startswith(best)]
        if longer:
            return max(longer, key=len)
    return best


# ---------------------------------------------------------------- lähdetiedostot
def read_csv_text(path):
    """Lähdetiedoston teksti. Kenoviivalla suojattu lainausmerkki (\\") muutetaan CSV:n omaan muotoon (""):
    Pythonin csv-lukija ei tunne kenoviivaa, ja rivi sulautuisi muuten seuraaviin (ttsl.csv ja tth.csv, 26 riviä)."""
    return read_text(path).replace('\\"', '""')


def read_sources():
    H = list(csv.DictReader(io.StringIO(read_csv_text(SRC / "hakusanat.csv"))))
    S = list(csv.DictReader(io.StringIO(read_csv_text(SRC / "ttsl.csv")), delimiter=";"))
    T = list(csv.DictReader(io.StringIO(read_csv_text(SRC / "tth.csv")), delimiter=";"))
    P = []
    # ttp.csv:ssä jokainen rivi on lainausmerkeissä ja sisäiset lainausmerkit tuplattu
    for line in read_text(SRC / "ttp.csv").splitlines()[1:]:
        line = line.strip().rstrip(";")
        if line.startswith('"') and line.endswith('"'):
            line = line[1:-1]
        row = next(csv.reader([line.replace('""', '"')]))
        if len(row) == 5:
            P.append(row)
    return H, S, T, P


def viite_key(v):
    """Viite vertailua varten: ilman välilyöntejä, pienillä kirjaimilla."""
    return re.sub(r"\s+", "", v or "").lower()


def read_corrections():
    """data/korjaukset.json: viitteet {virheellinen viite: {viite, peruste}}, asiasanat {virheellinen asiasana:
    {asiasanat, talonpojat, saatylaiset, paikat, peruste}}, lehdet {viite: oikea lehti},
    paivaykset {nide/alkulehti: {aika, peruste}}."""
    path = DATA / "korjaukset.json"
    if not path.exists():
        return {}, {}, {}, {}
    k = json.loads(path.read_text(encoding="utf-8"))
    viitteet = {viite_key(v): (x["viite"] if isinstance(x, dict) else x) for v, x in k.get("viitteet", {}).items()}
    lehdet = {}
    for viite, lehti in k.get("lehdet", {}).items():
        nv = norm_viite(viite)
        if nv:
            lehdet[nv] = lehti["lehti"] if isinstance(lehti, dict) else lehti
    asiasanat = {clean(a): x for a, x in k.get("asiasanat", {}).items()}
    return viitteet, asiasanat, lehdet, k.get("paivaykset", {})


# ---------------------------------------------------------------- jutut
def collect_cases(H, S, T, P, viitteet, asiasanat, lehdet):
    cases = {}
    bad = collections.Counter()
    used = collections.Counter()               # montako riviä kukin viitekorjaus koski
    kw_used = collections.Counter()            # montako riviä kukin asiasanakorjaus koski

    def case_of(viite, aika, place):
        key = viite_key(viite)
        if key in viitteet:                    # lähteen virheellinen viite: käytetään korjattua
            used[key] += 1
            viite = viitteet[key]
        nv = norm_viite(viite)
        if not nv:
            return None
        c = cases.get(nv)
        if c is None:
            c = cases[nv] = dict(nv=nv, vol=nv[0], folio=nv[1], case=nv[2], aikas=collections.Counter(),
                                 places=collections.Counter(), kw=[], pe=[], nb=[], pl=[])
        if clean(aika):
            c["aikas"][clean(aika)] += 1
        if clean(place):
            c["places"][clean(place)] += 1
        return c

    for r in H:
        c = case_of(r["viite"], r["aika"], r["paikkakunta"])
        if not c:
            bad["hakusanat"] += 1
            continue
        k = clean(r["hakusana"])
        fix = asiasanat.get(k)
        if fix:                                # asiasanakentässä on muiden kenttien tekstiä (data/korjaukset.json)
            kw_used[k] += 1
            c["kw"] += [x for x in fix.get("asiasanat", []) if x not in c["kw"]]
            c["pe"] += [tuple(x) for x in fix.get("talonpojat", [])]
            c["nb"] += fix.get("saatylaiset", [])
            c["pl"] += [tuple(x) for x in fix.get("paikat", [])]
            continue
        if k and k not in c["kw"]:
            c["kw"].append(k)
    for r in S:
        c = case_of(r["viite"], r["aika"], r["karajakunta"])
        if not c:
            bad["ttsl"] += 1
            continue
        c["pe"].append((clean(r["sukunimi"]), clean(r["etunimi"]), clean(r["kotipaikka"])))
    for r in T:
        c = case_of(r["viite"], r["aika"], r["karajakunta"])
        if not c:
            bad["tth"] += 1
            continue
        c["nb"].append(clean(r["nimi_ammatti_kotipaikka"]).rstrip(", "))
    for r in P:
        c = case_of(r[4], r[3], r[2])
        if not c:
            bad["ttp"] += 1
            continue
        c["pl"].append((clean(r[0]), clean(r[1])))

    for nv, c in cases.items():
        fix = lehdet.get(nv)                       # lähteen lehtinumerovirheen korjaus
        c["fixed"] = fix is not None
        c["f"] = folio_num(fix if fix is not None else c["folio"])
        if c["f"] is None:
            c["f"] = 0
        c["fe"] = c["f"] if fix is not None else (folio_end(c["folio"]) or c["f"])
        m = re.match(r"^(\d+)$", c["case"])
        c["n"] = int(m.group(1)) if m else None
        c["a"] = most_common_longest(c["aikas"])   # jutun päiväys: yleisin eri tiedostoista
        c["par"] = {x[0] for pl in c["places"] for x in tok_parishes(pl) if len(x) == 1}
        c["far"] = False
        c["dup"] = len(c["pe"]) - len(set(c["pe"]))
        c["pe"] = list(dict.fromkeys(c["pe"]))     # lähteessä toistuva rivi (sama henkilö ja kotipaikka) vain kerran

    # Sama asiasana eri kirjainkoolla (esim. KASKI ja KASKi) yhdistetään yleisimpään muotoon.
    # Muuten kirjoitusasuun ei kosketa: kysymysmerkkiin päättyvä asiasana on oma asiasanansa.
    forms = collections.Counter(k for c in cases.values() for k in c["kw"])
    groups = collections.defaultdict(list)
    for k in forms:
        groups[k.upper()].append(k)
    canon = {}
    for g in groups.values():
        if len(g) > 1:
            best = max(g, key=lambda k: (forms[k], k == k.upper()))
            canon.update({k: best for k in g if k != best})
    for c in cases.values():
        c["kw"] = list(dict.fromkeys(canon.get(k, k) for k in c["kw"]))
    return cases, bad, used, kw_used, len(canon)


# ---------------------------------------------------------------- käräjien muodostus
class Seg:
    """Yhdet käräjät (jakso): A-merkinnästä seuraavaan."""

    def __init__(self, vol, first):
        self.vol, self.cases, self.max = vol, [], 0
        self.hasA = self.hasB = False
        self.how = first["case"] if first["case"] in ("A", "B") or first["n"] == 1 else "muu"
        self.start = first["f"]
        self.aikas = collections.Counter()
        self.par = set()
        self.nums = set()
        self.far_start = ""
        self.parts = []

    def add(self, c):
        self.cases.append(c)
        self.aikas[c["a"]] += 1
        self.par |= c["par"]
        if c["case"] == "A":
            self.hasA = True
        if c["case"] == "B":
            self.hasB = True
        if c["n"] is not None:
            self.max = max(self.max, c["n"])
            self.nums.add(c["n"])

    def dom(self):
        return self.aikas.most_common(1)[0][0] if self.aikas else ""

    def span(self):
        fs = [c for c in self.cases if not c["far"]]
        return min(c["f"] for c in fs), max(c["fe"] for c in fs)


def segment_volume(vol, cs, notes):
    """Jakaa yhden niteen jutut käräjiin lehtijärjestyksessä."""
    byf = collections.defaultdict(list)
    for c in cs:
        byf[c["f"]].append(c)
    folios = sorted(byf)
    okey = lambda c: (0 if c["case"] == "A" else 1 if c["case"] == "B" else 2,
                      c["n"] if c["n"] is not None else 9999, c["case"])

    def next_num(seq, i, fi):
        for x in seq[i + 1:]:
            if x["n"] is not None:
                return x["n"]
        for ff in folios[fi + 1:fi + 4]:
            for x in sorted(byf[ff], key=okey):
                if x["n"] is not None:
                    return x["n"]
        return None

    segs, strays, cur = [], [], None
    for fi, f in enumerate(folios):
        here = byf[f]
        dom = cur.dom() if cur else None
        # samalla lehdellä: ensin edellisten käräjien numerointia jatkavat jutut, sitten A, B ja loput
        first = sorted([c for c in here if cur and c["n"] is not None and c["n"] > cur.max
                        and (c["a"] == dom or c["par"] & cur.par)], key=okey)
        if cur and cur.max == 0 and not cur.hasB and not any(c["case"] == "A" for c in here):
            first = []      # käräjät ovat vasta alkaneet: tämän lehden B kuuluu niihin ja tulee ennen juttuja
        rest = sorted([c for c in here if not any(c is x for x in first)], key=okey)
        seq = first + rest
        for i, c in enumerate(seq):
            start = False
            if cur is None:
                start = True
            elif c["case"] == "A":
                start = cur.max > 0 or (cur.hasA and c["a"] != cur.dom())
            elif c["case"] == "B":
                nx = next_num(seq, i, fi)
                start = cur.hasB or (cur.max > 0 and (nx is None or nx <= cur.max))
            elif c["n"] == 1 and cur.max >= 1:
                nx = next_num(seq, i, fi)
                start = c["a"] != cur.dom() or (cur.max >= 3 and nx is not None and 2 <= nx <= 4)
            if start:
                cur = Seg(vol, c)
                segs.append(cur)
            elif c["n"] is not None and c["a"] != cur.dom() and (
                    c["n"] <= cur.max or (c["par"] and cur.par and not (c["par"] & cur.par))):
                strays.append((c, cur))        # päiväys ei sovi näihin käräjiin: ratkaistaan alla
                continue
            cur.add(c)

    # Irralliset jutut: päiväys poikkeaa ympäröivistä käräjistä eikä numerointi jatku
    by_aika = collections.defaultdict(list)
    for s in segs:
        by_aika[s.dom()].append(s)
    orphan = collections.defaultdict(list)
    for c, near in strays:
        cands = [s for s in by_aika.get(c["a"], []) if s is not near and s.cases]

        def gap(s):
            lo, hi = s.span()
            return 0 if lo <= c["f"] <= hi else min(abs(c["f"] - lo), abs(c["f"] - hi))
        if cands:
            s = min(cands, key=gap)
            if gap(s) <= NEAR:
                s.add(c)                                        # viereisten, samoin päivättyjen käräjien juttu
            elif c["n"] > s.max or (s.far_start and c["n"] not in s.nums):
                c["far"] = True                                 # numerointi jatkuu kauempana: jatko-osa
                s.add(c)
                if not s.far_start or c["f"] < folio_num(s.far_start):
                    s.far_start = folio_str(c["f"])
            else:
                near.add(c)                                     # lehti ratkaisee; kortin päiväys poikkeaa
                notes.append(("päiväys", near, c))
        elif c["par"] and near.par and not (c["par"] & near.par):
            orphan[(c["a"], id(near))].append(c)                # omat käräjänsä ilman A-merkintää
        else:
            near.add(c)
            notes.append(("päiväys", near, c))
    for (aika, _), group in orphan.items():
        group.sort(key=lambda c: (c["f"], okey(c)))
        s = Seg(vol, group[0])
        for c in group:
            s.add(c)
        segs.append(s)
        notes.append(("ei A:ta", s, group[0]))
    segs = [s for s in segs if s.cases]
    segs.sort(key=lambda s: s.start)
    return segs


def build_sessions(cases, paivaykset):
    """Muodostaa käräjät kaikista niteistä ja laskee niille päiväyksen ja pitäjät."""
    notes, segs = [], []
    for vol in VOL_ORDER:
        cs = [c for c in cases.values() if c["vol"] == vol]
        if cs:
            segs += segment_volume(vol, cs, notes)

    resolved, co = {}, collections.Counter()
    for s in segs:
        # päiväys: A-merkinnän päiväys, muuten juttujen yleisin; katkenneesta pisin muoto;
        # korjaus niteen otsikosta, jos sellainen on kirjattu tiedostoon data/korjaukset.json
        allstr = collections.Counter()
        a_cards = [c for c in s.cases if c["case"] == "A" and c["a"]]
        for c in (a_cards[:1] or s.cases):
            allstr[c["a"]] += 1
        for c in s.cases:
            for a in c["aikas"]:
                allstr.setdefault(a, 0)
        s.aika = most_common_longest(allstr)
        s.card_aika = ""
        key = "%s/%s" % (s.vol, folio_str(s.start))
        if key in paivaykset:
            s.card_aika, s.aika = s.aika, paivaykset[key]["aika"]
        s.date = parse_date(s.aika)
        # pitäjät: yhdistetään käräjien omien juttujen (eri tavoin katkaistut) käräjäkunnan nimet
        lists = [tok_parishes(p) for c in s.cases for p in c["places"]]
        best = max(lists, key=lambda l: (sum(len(x) == 1 for x in l), len(l))) if lists else []
        sure = {x[0] for l in lists for x in l if len(x) == 1}
        amb = [x for x in best if len(x) > 1 and not (set(x) & sure)]
        resolved[id(s)] = (sure, amb)
        for a in sure:
            for b in sure:
                if a != b:
                    co[(a, b)] += 1
    for s in segs:
        sure, amb = resolved[id(s)]
        for x in amb:  # monitulkintainen lyhenne: valitaan pitäjä, joka esiintyy useimmin samojen kanssa
            pick = max(x, key=lambda p: sum(co[(p, q)] for q in sure))
            if sum(co[(pick, q)] for q in sure) > 0:
                sure.add(pick)
        s.parishes = sorted(sure)

    # saman käräjien erilliset osat: sama nide, päivä ja pitäjät, mutta oma A-merkintä kauempana niteessä
    groups = collections.defaultdict(list)
    for s in segs:
        if s.date and s.parishes:
            groups[(s.vol, s.date, tuple(s.parishes))].append(s)
    for g in groups.values():
        g.sort(key=lambda s: s.start)
        for a, b in zip(g, g[1:]):
            if b.start - a.span()[1] >= FAR:
                a.parts.append(b)
                b.parts.append(a)
    return segs, notes


# ---------------------------------------------------------------- data sovellukselle
def build(cases, segs, calib):
    order = sorted(segs, key=lambda s: (s.date or "9999", VOL_ORDER.index(s.vol), s.start))
    sidx = {id(s): i for i, s in enumerate(order)}
    par = sorted({p for s in segs for p in s.parishes})
    urls, uidx = [], {}

    def url_index(u):
        if u not in uidx:
            uidx[u] = len(urls)
            urls.append(u)
        return uidx[u]

    cal_by_vol = {v["id"]: v for v in calib["volumes"]}
    by_start = collections.defaultdict(lambda: collections.defaultdict(list))
    for s in segs:
        by_start[s.vol][s.start].append(s)
    ses_start, vols, unmatched = {}, [], []
    for v in VOL_ORDER:
        cv = cal_by_vol.get(v, {})
        pts = sorted(cv.get("starts", []), key=lambda p: (p["folio"], p["page"]))
        rows = []
        for p in pts:
            # piste kuuluu käräjille, jotka alkavat samalta lehdeltä; jos niitä on kahdet, päiväys ratkaisee.
            # Puolen lehden päästä piste liitetään vain, jos päiväys täsmää.
            pd = parse_date(p.get("session", ""))
            free = lambda x: sidx[id(x)] not in ses_start
            same = lambda x: pd in (x.date, parse_date(x.card_aika))
            here = [x for x in by_start[v].get(p["folio"], []) if free(x)]
            s = next((x for x in here if same(x)), here[0] if here else None)
            if s is None:
                for d in (0.5, -0.5):
                    s = next((x for x in by_start[v].get(p["folio"] + d, []) if free(x) and same(x)), None)
                    if s is not None:
                        break
            if "väliotsikko" in p.get("huom", ""):
                s = None
            si = sidx[id(s)] if s is not None else -1
            ui = url_index(p["astia"]) if p.get("astia") else -1
            rows.append([p["folio"], p["page"], ui, si])
            if si >= 0 and si not in ses_start:
                ses_start[si] = (p["page"], ui, 1 if p["source"] == "digihakemisto" else 0)
            elif si < 0 and "väliotsikko" not in p.get("huom", ""):
                unmatched.append("%s lehti %s → kuva %s (%s)" % (v, folio_str(p["folio"]), p["page"], p["session"]))
        vols.append(dict(id=v, label=VOL_LABEL[v], cal=rows, aid=cv.get("aineistoId", ""),
                         pid=[list(x) for x in cv.get("pages", [])]))
    vi = {v: i for i, v in enumerate(VOL_ORDER)}
    ses = []
    for i, s in enumerate(order):
        st = ses_start.get(i)
        ses.append([vi[s.vol], s.date or "", s.aika, [par.index(p) for p in s.parishes],
                    st[0] if st else 0, st[1] if st else -1, st[2] if st else 0,
                    s.far_start, sorted(sidx[id(x)] for x in s.parts), s.card_aika])

    def dictionary():
        items, index = [], {}

        def add(x):
            if x not in index:
                index[x] = len(items)
                items.append(x)
            return index[x]
        return items, add

    KW, kw = dictionary(); SN, sn = dictionary(); FN, fn = dictionary(); HM, hm = dictionary()
    PL, pl = dictionary(); PT, pt = dictionary(); NB, nb = dictionary()
    rows = []
    for s in segs:
        si = sidx[id(s)]
        for c in s.cases:
            people = []
            for a, b, h in c["pe"]:
                people += [sn(a), fn(b), hm(h)]
            places = []
            for name, typ in dict.fromkeys(map(tuple, c["pl"])):
                places += [pl(name), pt(typ)]
            row = [si, c["folio"], c["case"], [kw(k) for k in c["kw"] if k], people,
                   [nb(x) for x in dict.fromkeys(c["nb"]) if x], places]
            if c["fixed"]:
                row.append(c["f"])          # korjattu lehtinumero kuvan arviointia varten
            rows.append((si, c["f"], case_order(c["case"]), row))
    rows.sort(key=lambda r: (r[0], r[1], r[2]))
    C = [r[3] for r in rows]
    meta = dict(built=datetime.date.today().isoformat(), ncases=len(C), nses=len(ses),
                npe=sum(len(r[4]) // 3 for r in C), vols=vols, urls=urls, par=par, ses=ses,
                kw=KW, sn=SN, fn=FN, hm=HM, pl=PL, pt=PT, nb=NB)
    return meta, C, unmatched


def data_block(meta, C):
    """Aineisto JSON-tekstinä: metan jokainen kenttä ja jokainen juttu omalla rivillään."""
    dump = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":"))
    text = ('{"meta":{\n' + ",\n".join("%s:%s" % (dump(k), dump(v)) for k, v in meta.items())
            + '\n},\n"cases":[\n' + ",\n".join(dump(r) for r in C) + "\n]}")
    return text.replace("<", "\\u003c")       # aineisto ei saa päättää script-elementtiä


def write_html(meta, C):
    """Vaihtaa index.html:n aineiston ja kirjoittaa saman tiedoston myös toisella nimellä."""
    html = HTML.read_text(encoding="utf-8")
    a = html.find(KDATA_OPEN)
    b = html.find(KDATA_CLOSE, a)
    if a < 0 or b < 0 or html.count(KDATA_OPEN) != 1:
        raise SystemExit("index.html: aineiston paikkaa (script-elementti kdata) ei löytynyt")
    out = html[:a + len(KDATA_OPEN)] + "\n" + data_block(meta, C) + "\n" + html[b:]
    for path in (HTML, COPY):
        tmp = path.with_name(path.name + ".tmp")
        tmp.write_text(out, encoding="utf-8")
        os.replace(tmp, path)
    return len(out.encode("utf-8"))


def main():
    H, S, T, P = read_sources()
    viitteet, asiasanat, lehdet, paivaykset = read_corrections()
    cases, bad, used, kw_used, kw_merged = collect_cases(H, S, T, P, viitteet, asiasanat, lehdet)
    segs, notes = build_sessions(cases, paivaykset)
    calib = json.loads((DATA / "calibration.json").read_text(encoding="utf-8"))
    meta, C, unmatched = build(cases, segs, calib)
    dup_people = sum(c["dup"] for c in cases.values())
    size = write_html(meta, C)
    print("kirjoitettu %s ja %s (%.1f Mt)" % (HTML.name, COPY.name, size / 1048576))
    starts = sum(1 for s in meta["ses"] if s[4] > 0)
    how = collections.Counter(s.how for s in segs)
    print("jutut %d, käräjät %d (alkusivu %d), henkilömaininnat %d" % (len(C), len(meta["ses"]), starts, meta["npe"]))
    print("käräjien alku: A %d, B %d, juttu 1 %d, muu %d; jatko-osia %d (%d juttua); kaksiosaisia käräjiä %d" % (
        how["A"], how["B"], how["1"], how["muu"], sum(1 for s in segs if s.far_start),
        sum(1 for c in cases.values() if c["far"]), sum(1 for s in segs if s.parts) // 2))
    print("hylätyt virheelliset rivit:", dict(bad))
    print("korjaukset: viitteitä %d (%d riviä), asiasanoja %d (%d riviä), lehtiä %d, päiväyksiä %d" % (
        len(used), sum(used.values()), len(kw_used), sum(kw_used.values()), len(lehdet),
        sum(1 for s in segs if s.card_aika)))
    for key in asiasanat:
        if key not in kw_used:
            print("  varoitus: asiasanakorjaus %s ei osu yhteenkään riviin" % key)
    print("toistuvia henkilörivejä yhdistetty: %d" % dup_people)
    print("asiasanoja %d (kirjainkoon takia kahtena olleita yhdistetty %d)" % (len(meta["kw"]), kw_merged))
    for key in viitteet:
        if key not in used:
            print("  varoitus: viitekorjaus %s ei osu yhteenkään riviin" % key)
    for k in paivaykset:
        if not any("%s/%s" % (s.vol, folio_str(s.start)) == k for s in segs):
            print("  varoitus: päiväyskorjaus %s ei osu minkään käräjien alkuun" % k)
    if unmatched:
        print("sovituspisteet, jotka eivät osu käräjien alkuun (%d):" % len(unmatched))
        for u in unmatched:
            print("  " + u)
    # tarkistettavat: kortit, joiden päiväys poikkeaa käräjistä, joihin ne lehtensä perusteella kuuluvat
    odd = collections.OrderedDict()
    for kind, seg, c in notes:
        odd.setdefault((kind, id(seg), c["a"]), [seg, []])[1].append(c)
    if odd:
        print("tarkistettavat (%d):" % len(odd))
    for (kind, _, aika), (seg, cs) in odd.items():
        where = "%s/%s" % (seg.vol, cs[0]["folio"]) + ("–%s" % cs[-1]["folio"] if len(cs) > 1 else "")
        if kind == "ei A:ta":
            print("  käräjät ilman A-merkintää: %s, %s, %d juttua" % (where, seg.aika, len(seg.cases)))
        else:
            print("  päiväys poikkeaa: %s, %d juttua, kortissa %s, käräjät %s" % (where, len(cs), aika, seg.aika))


if __name__ == "__main__":
    main()
