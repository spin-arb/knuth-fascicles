#!/usr/bin/env python3
"""Knuth's bold run-in heads from a compressed dvips PostScript pre-fascicle.

Modern pre-fascicles use dvips bitmap fonts without name comments, so the text-size bold font is
identified by calibration: the font code that sets the word "Algorithm" at the start of a line
(Knuth's algorithm heads, e.g. `y Fu(Algorithm)`). Every run in that font is then a head: section
run-in heads ("Path sampling."), algorithm names and step labels. Output (JSON to stdout): per
PostScript sheet its TeX page number (the first number of the %%Page comment) and bold runs.
Reading aid only; emits Knuth's head words, never running text.

Usage: psheads.py FILE.ps [FONTCODE] > heads.json
(FONTCODE overrides calibration, e.g. for a draft with no algorithm.)
"""
import collections
import json
import re
import sys

sys.path.insert(0, __import__("os").path.dirname(__file__) + "/../../v1f1-mmix-draft/tools")
from psfonts import tokens  # noqa: E402  (same PostScript string tokenizer)


def main(path, code=None):
    text = open(path, encoding="latin-1").read()
    if code is None:
        c = collections.Counter(re.findall(r" y (F[A-Za-z0-9]{1,2})\(Algorithm\)", text))
        if not c:
            json.dump({"bold_font": None, "sheets": []}, sys.stdout)
            return
        code = c.most_common(1)[0][0]
    fonts = set(re.findall(r"^/(F[A-Za-z0-9]{1,2}) ", text, re.M))
    out = []
    for pg in re.split(r"(?m)^%%Page: ", text)[1:]:
        label = pg.split("\n", 1)[0].split()[0]
        body = pg.split("\n", 1)[1].split("eop", 1)[0]
        cur, runs, buf, lastnum = None, [], [], 0

        def flush():
            if buf and cur == code:
                s = "".join(buf).strip()
                if s:
                    runs.append(s)

        for kind, v in tokens(body):
            if kind == "tok":
                if v in fonts:
                    flush()
                    cur, buf = v, []
                elif re.fullmatch(r"-?\d+", v):
                    lastnum = int(v)
                elif v in ("y", "a", "x", "w", "z") and buf:
                    buf.append(" ")
                elif len(v) == 1 and v in "bcdefghijklmnopqrst" and buf and abs(lastnum) > 25:
                    buf.append(" ")
            else:
                buf.append(v)
        flush()
        out.append({"tex_page": label, "bold": runs})
    json.dump({"bold_font": code, "sheets": out}, sys.stdout, ensure_ascii=False, indent=0)


if __name__ == "__main__":
    main(*sys.argv[1:3])
