#!/usr/bin/env python3
"""Font-tagged text runs from the dvips PostScript of Knuth's 2004 MMIX fascicle draft.

The PDF rendering loses font identity (Type 3 bitmap fonts), but dvips writes every text string
after an explicit font switch (`FR(` ... ) and declares each font as
`%DVIPSBitmapFont: <Fx> <tfm name> <size> <count>`. This reader follows those switches so that
headings set in bold (cmbx*, cmbxti*, cmssbx*) can be located by page. It is a reading aid only:
output (to stdout, JSON) holds per sheet the bold runs, i.e. Knuth's own section and paragraph
heads, which identify items; it never emits body text.

Usage: psfonts.py fasc1.ps > bold-runs.json
"""
import json
import re
import sys

FONT_DECL = re.compile(r"^%DVIPSBitmapFont: (F\S+) (\S+) ([\d.]+)")
BOLD = re.compile(r"^(cmbx|cmbxti|cmssbx)")


def tokens(body):
    i, n = 0, len(body)
    while i < n:
        c = body[i]
        if c == "(":
            depth, j, s = 1, i + 1, []
            while j < n and depth:
                d = body[j]
                if d == "\\":
                    e = body[j + 1]
                    if e in "01234567":
                        k = j + 1
                        while k < n and k < j + 4 and body[k] in "01234567":
                            k += 1
                        s.append(chr(int(body[j + 1:k], 8)))
                        j = k
                        continue
                    s.append({"n": "\n", "t": "\t"}.get(e, e))
                    j += 2
                    continue
                if d == "(":
                    depth += 1
                elif d == ")":
                    depth -= 1
                    if not depth:
                        break
                s.append(d)
                j += 1
            yield ("str", "".join(s))
            i = j + 1
        elif c.isspace():
            i += 1
        else:
            j = i
            while j < n and not body[j].isspace() and body[j] != "(":
                j += 1
            yield ("tok", body[i:j])
            i = j


def main(path):
    text = open(path, encoding="latin-1").read()
    fonts = {}
    for line in text.splitlines():
        m = FONT_DECL.match(line)
        if m:
            fonts[m.group(1)] = (m.group(2), float(m.group(3)))
    pages = re.split(r"(?m)^%%Page: ", text)[1:]
    out = []
    for pg in pages:
        label = pg.split("\n", 1)[0]
        body = pg.split("\n", 1)[1].split("eop", 1)[0]
        cur, runs, buf, lastnum = None, [], [], 0
        def flush():
            if buf and cur and BOLD.match(fonts.get(cur, ("",))[0]):
                runs.append({"font": fonts[cur][0], "size": fonts[cur][1],
                             "text": "".join(buf).strip()})
        for kind, v in tokens(body):
            if kind == "tok":
                if v in fonts:
                    flush()
                    cur, buf = v, []
                elif re.fullmatch(r"-?\d+", v):
                    lastnum = int(v)
                elif v in ("y", "a", "x", "w", "z") and buf:
                    buf.append(" ")
                elif v in ("b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n",
                           "o", "p", "q", "r", "s", "t") and buf and abs(lastnum) > 25:
                    buf.append(" ")
            else:
                buf.append(v)
        flush()
        out.append({"sheet": label, "bold": [r for r in runs if r["text"]]})
    json.dump(out, sys.stdout, ensure_ascii=False, indent=0)


if __name__ == "__main__":
    main(sys.argv[1])
