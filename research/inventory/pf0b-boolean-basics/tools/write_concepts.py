#!/usr/bin/env python3
"""Write the pf0b 7.1.1 concept records from concept_data.py, and append pf0b items to four
existing records. MSC2020 labels are looked up in the pinned MSC_2020.csv (an unknown code stops
the run); OEIS names come from data/oeis/*.json (fetched 2026-12-06).

Usage: write_concepts.py MSC_2020.csv REPO_ROOT
"""
import csv, json, os, sys, tomllib
sys.path.insert(0, os.path.dirname(__file__))
from concept_data import CONCEPTS, UPDATES, U, SRC  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
MSC_EV = "code and label '{}' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement"
OEIS_EV = "entry name '{}' read in the OEIS JSON response of 2026-12-06 (research/inventory/pf0b-boolean-basics/data/oeis/{}.json); terms compared in data/oeis_match-output.txt; match strength is a judgement"


def q(s):
    return json.dumps(s, ensure_ascii=False)


def item(d):
    return "  { " + ", ".join(f"{k} = {q(v)}" for k, v in d.items()) + " }"


def arr(name, items):
    return f"{name} = [\n" + ",\n".join(item(i) for i in items) + "\n]" if items else f"{name} = []"


def render(cid, c, msc, oeis_names):
    facets = [{"scheme": "msc2020", "code": code, "match": m, "standing": "provisional", "evidence": MSC_EV.format(msc[code])} for code, m in c.get("msc", [])]
    facets += [{"scheme": "oeis", "code": a, "match": m, "standing": "provisional", "evidence": OEIS_EV.format(oeis_names[a][:90], a)} for a, m in c.get("oeis", [])]
    L = [f"id = {q(cid)}", f"label = {q(c['label'])}", f"aliases = {q(c['aliases'])}", f"type = {q(c['type'])}",
         f'summary = """{c["summary"]}"""', f"defined_in = {q([U])}", "occurs_in = []",
         arr("content", c["content"]), arr("relations", c["relations"]), arr("facets", facets), 'merged_into = ""']
    return "\n".join(L) + "\n"


def main():
    mscf, root = sys.argv[1:3]
    with open(mscf, encoding="latin-1") as f:
        msc = {r["code"]: r["text"] for r in csv.DictReader(f, delimiter="\t")}
    oeis = {}
    for fn in os.listdir(os.path.join(HERE, "..", "data", "oeis")):
        d = json.load(open(os.path.join(HERE, "..", "data", "oeis", fn)))
        r = d[0] if isinstance(d, list) else d["results"][0]
        oeis[fn[:-5]] = r["name"]
    for cid, c in CONCEPTS.items():
        for code, _ in c.get("msc", []):
            assert code in msc, code
        text = render(cid, c, msc, oeis)
        tomllib.loads(text)
        open(os.path.join(root, "inventory", "concepts", cid + ".toml"), "w", encoding="utf-8").write(text)
    for cid, items in UPDATES.items():
        path = os.path.join(root, "inventory", "concepts", cid + ".toml")
        old = open(path, encoding="utf-8").read()
        rec = tomllib.loads(old)
        if U in rec["defined_in"]:
            continue  # idempotent
        lines = old.split("\n")
        out = []
        for ln in lines:
            if ln.startswith("defined_in = "):
                ln = f"defined_in = {q([U] + rec['defined_in'])}"
            out.append(ln)
        text = "\n".join(out)
        # append items at the end of the content array (the line holding the closing ']' after 'content = [')
        start = text.index("content = [")
        end = text.index("\n]", start)
        text = text[:end] + ",\n" + ",\n".join(item(i) for i in items) + text[end:]
        tomllib.loads(text)
        open(path, "w", encoding="utf-8").write(text)
    print(f"{len(CONCEPTS)} records written, {len(UPDATES)} updated")


if __name__ == "__main__":
    main()
