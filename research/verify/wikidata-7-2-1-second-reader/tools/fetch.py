"""Fetch each placed QID via Special:EntityData and compare with the facet evidence (M1-M3).
Usage: python3 -I fetch.py REPO_ROOT OUT_DIR"""
import json, sys, time, tomllib, urllib.request, re, pathlib
root = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[2])
pl = (root/"research/crosswalk/wikidata-7-2-1-generation/data/placements.tsv").read_text().splitlines()
hdr, rows = pl[0].split("\t"), [dict(zip(pl[0].split("\t"), l.split("\t"))) for l in pl[1:] if l]
cache = out/"entities"; cache.mkdir(parents=True, exist_ok=True)
def ent(q):
    f = cache/f"{q}.json"
    if not f.exists():
        req = urllib.request.Request(f"https://www.wikidata.org/wiki/Special:EntityData/{q}.json",
                                     headers={"User-Agent": "taocp-inventory-verify/0.1"})
        f.write_bytes(urllib.request.urlopen(req).read()); time.sleep(0.5)
    d = json.loads(f.read_text())["entities"]
    k = next(iter(d)); e = d[k]
    return k, e.get("labels",{}).get("en",{}).get("value",""), e.get("descriptions",{}).get("en",{}).get("value",""), e.get("sitelinks",{}).get("enwiki",{}).get("title","")
res = []
for r in rows:
    c = tomllib.loads((root/f"inventory/concepts/{r['concept']}.toml").read_text())
    wd = [f for f in c["facets"] if f["scheme"]=="wikidata" and f["code"]==r["qid"]]
    m1 = "ok" if len(wd)==1 and wd[0]["match"]==r["match"] else f"FAIL {wd}"
    k, lab, desc, enw = ent(r["qid"])
    ev = wd[0]["evidence"] if wd else ""
    m2 = []
    if k != r["qid"]: m2.append(f"redirect->{k}")
    if f"'{lab}'" not in ev: m2.append(f"label '{lab}' not in evidence")
    if desc and f"({desc})" not in ev: m2.append(f"desc '{desc}' not in evidence")
    if enw and f"en:{enw.replace(' ','_')}" not in ev: m2.append(f"enwiki {enw} not in evidence")
    if not enw and "enwiki sitelink" in ev and "enwiki sitelink none" not in ev: m2.append("evidence claims enwiki, none live")
    m3 = "n/a"
    if r["basis"]=="mirror":
        wp = [f for f in c["facets"] if f["scheme"]=="wikipedia" and enw and f["code"]==f"en:{enw.replace(' ','_')}"]
        m3 = "ok" if wp and wp[0]["match"]==r["match"] else f"FAIL {[(f['code'],f['match']) for f in wp]}"
    res.append([r["concept"], r["qid"], r["match"], r["basis"], m1, "ok" if not m2 else "; ".join(m2), m3, lab, desc, enw])
with open(out/"mechanical.tsv","w") as f:
    f.write("concept\tqid\tmatch\tbasis\tM1\tM2\tM3\tlive_label\tlive_description\tlive_enwiki\n")
    for x in res: f.write("\t".join(x)+"\n")
print(sum(1 for x in res if x[4]=="ok" and x[5]=="ok" and x[6] in ("ok","n/a")), "/", len(res), "all mechanical ok")
