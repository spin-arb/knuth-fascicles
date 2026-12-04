"""Concept content statements on the site: notation, page and exports, checked against the records.

    python3 site/tests/statements.test.py           # after python3 site/build.py --all
    python3 site/tests/statements.test.py --katex DIR   # also parse every atom with KaTeX from DIR/node_modules

For every statement of every concept record: the typesetter's segments concatenate to the
record's text exactly; every typeset atom spells the same notation as its source (only the
script markers and Greek names change form); the built concept page carries the statement under
its anchor with its kind, locator and standing; the Markdown copy carries the text verbatim (up
to line breaks and Markdown escapes); data/concepts.jsonld and data/locators.json carry it. With
--katex, node renders every atom with the pinned KaTeX in strict mode. Run by the site workflow.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "site"))
from kfsite.mathtext import segments, same_notation, to_html  # noqa: E402
from kfsite.pages import md_text, statement_anchors  # noqa: E402

PUBLIC = ROOT / "site/_build/public"

# cases whose rendering is decided, not merely invariant
CASES = [
    ("x_{l-1}", r"\(x_{l-1}\)"),
    ("2^(2^d)", r"\(2^{(2^{d})}\)"),  # parentheses in a script are kept
    ("X^(t)_NW", r"\(X^{(t)}_{NW}\)"),
    ("mu_{d,k}", r"\(\mu_{d,k}\)"),
    ("sum_{1<=k<=n} rho k", r"\(\sum_{1\le k\le n}\)"),
    ("x ^ y", "<i class=\"kf-v\">x</i> ^ <i class=\"kf-v\">y</i>"),  # spaced ^ is exclusive-or: text
    ("check_formulas.py", "check_formulas.py"),  # a file name is not notation
    ("'BDIF t,l,x'", "'BDIF t,l,x'"),  # quoted material is left as written
    ("2^n - 1", "−"),  # minus between an atom and a number
    ("3 x 20 pentominoes", "3 × 20"),
    ("2^floor(n/5)", r"\(2^{\operatorname{floor} (n/5)}\)"),  # a function word takes its argument
    ("2^n(n+1)", r"\(2^{n}\)</span>(<i"),  # a single-letter exponent does not
    ("1960s", "1960s"),
    ("i.e. e.g. p.5", "i.e. e.g. p.5"),
]


def locator_present(at: str, block: str) -> bool:
    # Unknown page locations are valid inventory data. Check the actual locator
    # marker, not an occurrence of "unknown" in a statement or its evidence.
    if at in ("", "unknown"):
        marker = "<code>unknown</code>" if at else "unknown"
        return f'<p class="kf-stmt__src">{marker} · ' in block
    return f'p. {at.split(":p", 1)[-1]}' in block


def main() -> int:
    fails = []
    locator_cases = [
        ("unknown", '<p class="kf-stmt__src"><code>unknown</code> · ', True),
        ("", '<p class="kf-stmt__src">unknown · ', True),
        ("unknown", '<p class="kf-stmt__text">unknown</p>', False),
        ("unknown", '<p class="kf-stmt__src">p. 7 · ', False),
        ("v2:p37", '<p class="kf-stmt__src">Volume 2 p. 37 · ', True),
        ("v2:p37", '<p class="kf-stmt__src">unknown · ', False),
        ("v2:p37", '<p class="kf-stmt__src">Volume 2 p. 38 · ', False),
    ]
    for at, block, want in locator_cases:
        if locator_present(at, block) != want:
            fails.append(f"locator case {at!r}: expected {want} for {block!r}")
    for src, want in CASES:
        got = to_html(src)
        if want not in got:
            fails.append(f"case {src!r}: expected {want!r} in {got!r}")

    md_copy, jsonld, locs = {}, None, None
    if PUBLIC.exists():
        jsonld = {n["skos:notation"]: n for n in json.loads((PUBLIC / "data/concepts.jsonld").read_text())["@graph"] if "skos:notation" in n}
        locs = {r["id"]: r for r in json.loads((PUBLIC / "data/locators.json").read_text())["records"] if r["t"] == "statement"}
    atoms, n = set(), 0
    for f in sorted((ROOT / "inventory/concepts").glob("*.toml")):
        rec = tomllib.loads(f.read_text())
        content = rec.get("content") or []
        if not content:
            continue
        cid = rec["id"]
        page = (PUBLIC / f"concepts/{cid}/index.html").read_text() if PUBLIC.exists() else None
        md = (PUBLIC / f"concepts/{cid}/index.md").read_text() if PUBLIC.exists() else None
        for e, a in zip(content, statement_anchors(content)):
            n += 1
            segs = segments(e["text"])
            if "".join(s[1] for s in segs) != e["text"]:
                fails.append(f"{cid}#{a}: segments do not reassemble the text")
            for kind, src, tex in segs:
                if kind == "tex":
                    atoms.add(tex)
                    if not same_notation(src, tex):
                        fails.append(f"{cid}#{a}: atom {src!r} typeset as {tex!r}")
            if page is None:
                continue
            m = re.search(rf'<div class="kf-stmt kf-stmt--{re.escape(e["kind"])}" id="{a}">(.*?)</div>', page)
            if not m:
                fails.append(f"{cid}#{a}: not on the page")
            else:
                block = m.group(1)
                if not locator_present(e["at"], block) or f'kf-st--{e["standing"]}' not in block:
                    fails.append(f"{cid}#{a}: locator or standing missing on the page")
                if to_html(e["text"]) not in block:
                    fails.append(f"{cid}#{a}: page text differs from the typeset record text")
            if md_text(e["text"]) not in md:
                fails.append(f"{cid}#{a}: not verbatim in the Markdown copy")
            node = jsonld.get(cid, {})
            if not any(s.get("kf:text") == e["text"] and s.get("kf:at") == e["at"] and s.get("kf:standing") == e["standing"] for s in node.get("kf:statement", [])):
                fails.append(f"{cid}#{a}: not in concepts.jsonld")
            if locs.get(f"{cid}#{a}", {}).get("x") != " ".join(e["text"].split()):
                fails.append(f"{cid}#{a}: not in the locator index")

    if "--katex" in sys.argv:
        kdir = sys.argv[sys.argv.index("--katex") + 1]
        js = "const k=require('katex');const a=JSON.parse(require('fs').readFileSync(0,'utf8'));let b=[];for(const t of a){try{k.renderToString(t,{throwOnError:true,strict:'error'})}catch(e){b.push(t+': '+e.message)}}console.log(JSON.stringify(b))"
        r = subprocess.run(["node", "-e", js], input=json.dumps(sorted(atoms)), capture_output=True, text=True, cwd=kdir)
        if r.returncode:
            fails.append("KaTeX check could not run: " + r.stderr.strip()[:300])
        else:
            fails += [f"KaTeX: {x}" for x in json.loads(r.stdout)]

    for x in fails[:60]:
        print("FAIL", x)
    print(f"{n} statements, {len(atoms)} distinct typeset atoms, {len(CASES)} notation cases: {len(fails)} problems")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
