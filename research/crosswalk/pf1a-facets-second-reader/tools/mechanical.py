"""Mechanical checks M1-M2 for the pf1a-defined concept facets (adapted from research/crosswalk/printed-facets-second-reader) (see ../README.md).
Fallbacks used in this run: OEIS names from oeis/oeisdata .seq files where the JSON API refused; Wikipedia
titles checked against the enwiki sitelinks of the wbgetentities answer where the Wikipedia API refused.

usage: python3 -I mechanical.py REPO MSC_CSV CCS_XML FETCH_DIR OUT_TSV [--all]
FETCH_DIR holds the responses written by fetch.py plus wqs.json (Wikidata Query Service).
Without --all only provisional facets are checked; with --all every facet in the population.
"""
import csv, glob, json, os, re, sys, tomllib
import xml.etree.ElementTree as ET

repo, msc_path, ccs_path, fdir, out = sys.argv[1:6]
ALL = "--all" in sys.argv
pop = open(os.path.join(repo, "research/crosswalk/pf1a-facets-second-reader/data/population.txt")).read().split()

def norm(s):
    s = s.replace("$", "").replace("\\", "").replace("{", "").replace("}", "")
    return re.sub(r"\s+", " ", s).strip()

msc = {}
with open(msc_path, encoding="iso-8859-1", newline="") as f:
    r = csv.reader(f, delimiter="\t"); next(r)
    for row in r:
        if row:
            msc[row[0].strip()] = row[1]

NS = {"rdf": "http://www.w3.org/1999/02/22-rdf-syntax-ns#", "skos": "http://www.w3.org/2004/02/skos/core#"}
A, R = "{%s}about" % NS["rdf"], "{%s}resource" % NS["rdf"]
ccs_label, ccs_broader = {}, {}
for c in ET.parse(ccs_path).getroot().iter("{%s}Concept" % NS["skos"]):
    ccs_label[c.get(A)] = c.find("skos:prefLabel", NS).text
    ccs_broader[c.get(A)] = [b.get(R) for b in c.findall("skos:broader", NS)]
def ccs_paths(code, depth=0):
    bs = ccs_broader.get(code, [])
    if not bs or depth > 12:
        return [[ccs_label[code]]]
    return [p + [ccs_label[code]] for b in bs for p in ccs_paths(b, depth + 1)]

auth = {}
for row in csv.DictReader(open(os.path.join(repo, "research/errata/err4f2/authorities/authorities.tsv")), delimiter="\t"):
    auth[row["id"]] = row["label"]
codes_tsv = {}
p = os.path.join(repo, "inventory/vocabularies/msc2020/codes.tsv")
if os.path.exists(p):
    for row in csv.reader(open(p), delimiter="\t"):
        if row:
            codes_tsv[row[0]] = row[1] if len(row) > 1 else ""

wd = {}
for b in json.load(open(os.path.join(fdir, "wqs.json")))["results"]["bindings"]:
    q = b["item"]["value"].rsplit("/", 1)[1]
    e = wd.setdefault(q, {"label": None, "desc": None, "enwiki": None, "redir": None})
    for k, v in (("label", "label"), ("desc", "desc"), ("article", "enwiki"), ("redir", "redir")):
        if k in b:
            e[v] = b[k]["value"]
    if e["enwiki"] and e["enwiki"].startswith("https://"):
        from urllib.parse import unquote
        e["enwiki"] = unquote(e["enwiki"].rsplit("/wiki/", 1)[1]).replace("_", " ")
wp = {}
for f in sorted(glob.glob(os.path.join(fdir, "wp-*.json"))):
    qy = json.load(open(f))["query"]
    nm = {n["from"]: n["to"] for n in qy.get("normalized", [])}
    rd = {x["from"]: x for x in qy.get("redirects", [])}
    pages = {pg["title"]: pg for pg in qy["pages"].values()}
    for t in list(nm) + list(rd) + list(pages):
        pass
    for pg in pages.values():
        wp[pg["title"]] = {"missing": "missing" in pg, "item": (pg.get("pageprops") or {}).get("wikibase_item"), "redirect_from": None}
    for src, x in rd.items():
        wp[src] = {"missing": False, "item": None, "redirect_from": None, "redirect_to": x["to"] + ("#" + x["tofragment"] if x.get("tofragment") else "")}

def oeis_name(a):
    p = os.path.join(fdir, a + ".json")
    seq = os.path.join(fdir, a + ".seq")  # oeis/oeisdata internal-format file, when the JSON API refused
    if not os.path.exists(p) and os.path.exists(seq):
        for line in open(seq, encoding="utf-8"):
            if line.startswith("%N " + a + " "):
                return line.split(" ", 2)[2].strip()
        return ""
    if not os.path.exists(p):
        return None
    try:
        j = json.load(open(p))
    except Exception:
        return None
    res = j if isinstance(j, list) else (j.get("results") or [])
    hit = [e for e in res if "A%06d" % e.get("number", -1) == a]
    return hit[0]["name"] if hit else ""

# Fallback when the Wikipedia API refused: the enwiki sitelinks in the wbgetentities answer
# (wd-*.json). A sitelink without a redirect badge names an existing, non-redirect article.
REDIRECT_BADGES = {"Q70893996", "Q70894304"}
sitelink = {}
for f in sorted(glob.glob(os.path.join(fdir, "wd-*.json"))):
    for q_, e_ in json.load(open(f))["entities"].items():
        sl = e_.get("sitelinks", {}).get("enwiki")
        if sl:
            sitelink[sl["title"]] = (q_, bool(REDIRECT_BADGES & set(sl.get("badges", []))))
if not wp:
    for t_, (q_, red) in sitelink.items():
        wp[t_] = ({"missing": False, "item": None, "redirect_from": None, "redirect_to": "(redirect badge)"} if red
                  else {"missing": False, "item": q_, "redirect_from": None})

def quoted(ev, pats):
    for pat in pats:
        m = re.search(pat, ev)
        if m:
            return m.group(1)
    return None

rows = []
for f in pop:
    d = tomllib.load(open(os.path.join(repo, f), "rb"))
    facets = d.get("facets", [])
    wdcodes = [x["code"] for x in facets if x["scheme"] == "wikidata"]
    wptitles = [x["code"] for x in facets if x["scheme"] == "wikipedia"]
    for i, x in enumerate(facets):
        if x["standing"] != "provisional" and not ALL:
            continue
        sch, code, ev = x["scheme"], x["code"], x.get("evidence", "")
        m1 = m2 = "n/a"; pinned = ""; claimed = ""
        if sch == "msc2020":
            m1 = "pass" if code in msc else "FAIL"
            pinned = msc.get(code, "")
            claimed = quoted(ev, [r"label '(.*?)' (?:verified|read)", r"msc2020 " + re.escape(code) + r" '(.*?)';", r"codes\.tsv: '(.*?)';"])
            if claimed is None and "authorities.tsv" in ev and code in auth:
                claimed = auth[code]
            if claimed is None:
                m2 = "no-quote"; claimed = ""
            else:
                m2 = "pass" if norm(claimed) == norm(pinned) else "FAIL"
        elif sch == "acm-ccs-2012":
            m1 = "pass" if code in ccs_label else "FAIL"
            if m1 == "pass":
                paths = [" → ".join(pth) for pth in ccs_paths(code)]
                pinned = " | ".join(paths)
                claimed = quoted(ev, [r"concept '(.*?)' read"]) or ""
                m2 = "pass" if claimed in paths else ("no-quote" if not claimed else "FAIL")
        elif sch == "oeis":
            nm = oeis_name(code)
            if nm is None:
                m1 = m2 = "unfetched"
            else:
                m1 = "pass" if nm else "FAIL"; pinned = nm
                claimed = quoted(ev, [r"name read [^:]*: '(.*?)'; "]) 
                if claimed is None and "authorities.tsv" in ev and code in auth:
                    claimed = auth[code].split(" | ")[0]
                if claimed is None:
                    m2 = "no-quote"; claimed = ""
                else:
                    c2 = claimed.removesuffix("...").removesuffix("…").rstrip()
                    m2 = "pass" if claimed == nm else ("pass-prefix" if nm.startswith(c2) else "FAIL")
        elif sch == "wikidata":
            e = wd.get(code)
            m1 = "pass" if e and e["label"] and not e["redir"] else ("redirect" if e and e["redir"] else "FAIL")
            if e:
                pinned = f"{e['label']} | {e['desc']} | enwiki={e['enwiki']}"
                t = quoted(ev, [r"article '(.*?)' is about", r"enwiki sitelink en:(\S+?)[,;) ]", r"wikibase_item of en:(.*?);"])
                if t is None and "enwiki sitelink none" in ev:
                    t = "none"
                if t is None:
                    m2 = "no-quote"
                else:
                    t = t.replace("_", " "); claimed = t
                    m2 = "pass" if t == (e["enwiki"] or "none") else "FAIL"
                lab = quoted(ev, [r"is about Q\d+ \('(.*?)'\)", r"Wikidata item '(.*?)' \("])
                if lab is not None and m2 == "pass" and lab != e["label"]:
                    m2 = "label-differs"; claimed += f" / label '{lab}'"
        elif sch == "wikipedia":
            t = code.removeprefix("en:").replace("_", " ")
            base = t.split("#")[0]
            e = wp.get(base)
            if e is None:
                m1 = m2 = "unfetched"
            elif e["missing"]:
                m1 = "FAIL"
            elif e.get("redirect_to"):
                m1 = "redirect"; pinned = "redirects to " + e["redirect_to"]
            else:
                m1 = "pass"; pinned = f"wikibase_item={e['item']}"
                qq = re.findall(r"Q\d+", ev)
                claimed = qq[0] if qq else ""
                m2 = ("pass" if e["item"] == qq[0] else "FAIL") if qq else "no-quote"
                if "#" in t:
                    pinned += " (section anchor not checked)"
        else:
            m1 = m2 = "other-scheme"
        rows.append([d["id"], str(i), sch, code, x["match"], x["standing"], m1, m2, claimed or "", pinned])

with open(out, "w") as f:
    f.write("concept\tfacet_index\tscheme\tcode\tmatch\tstanding\tM1_code\tM2_label\tclaimed_label\tpinned_label\n")
    for r in rows:
        f.write("\t".join(r) + "\n")
from collections import Counter
print(Counter((r[2], r[6], r[7]) for r in rows))
