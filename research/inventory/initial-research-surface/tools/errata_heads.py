#!/usr/bin/env python3
r"""Index the heads of Knuth's errata TeX files and the TAOCP references in their bodies.

Reads the vendored, unmodified files in sources/knuth/errata/*.textxt (never writes them).
Outputs two TSVs:

  heads: id, file, ordinal, printed_key, macro, kind, date, work_code, page, location,
         new_exercise (number and rating of any \\ex the body adds), anomaly
  refs:  id, kind (exercise|algorithm|section|theorem|program-name), target

`id` is `<file>:<ordinal>` in file order, as inventory/README.md specifies; the first FOUR heads
of each file (page 0.666, one per macro) are Knuth's worked examples and are flagged `example`,
not errata (their dates use a locally redefined century). In the new_exercise column a trailing
`*` marks an exercise added with \EX (Knuth's recommended-exercise triangle). A head whose work code differs from the file's own is flagged `anomaly` (a probable
typo in Knuth's key, or a cross-file entry): it is reported, never corrected.

This is a locating aid for errata-resolution, not a resolution: `unit` and `item` stay
for that programme. Usage: errata_heads.py ERRATA_DIR OUT_PREFIX
"""

import pathlib
import re
import sys

HEAD = re.compile(r"^\\(bugonpage|amendpage|improvepage|planforpage|bugoverall)\s+"
                  r"(\S+?)\.(\S+)\s+(.*?)\s*\((\d{1,3})\.(\d{1,2})\.(\d{1,2})\)\s*$", re.S)
START = re.compile(r"^\\(bugonpage|amendpage|improvepage|planforpage|bugoverall)\b")
KIND = {"bugonpage": "bug", "amendpage": "amendment", "improvepage": "improvement",
        "planforpage": "plan", "bugoverall": "bug"}
FILE_WORK = {"err1": "1", "err1f1": "1f1", "err2": "2", "err3": "3", "err4a": "4a",
             "err4b": "4b", "err4f0": "4f0", "err4f1": "4f1", "err4f2": "4f2", "err4f3": "4f3",
             "err4f4": "4f4", "err4f5": "4f5", "err4f6": "4f6", "err4f7": "4f7"}
# \ex adds an exercise; \EX adds one marked with Knuth's recommended-exercise triangle.
NEWEX = re.compile(r"\\(ex|EX)\s*(\d+)\.\s*\[\\?(HM|M)?(\d\d)\]")
REFS = [
    ("exercise", re.compile(r"exercises?~?\s*\$?(\d+(?:\.\d+)*)\$?\s*-{1,3}\s*\$?(\d+)")),
    ("algorithm", re.compile(r"Algorithms?~?\s*(\d+(?:\.\d+)+)([A-Z])")),
    ("section", re.compile(r"Sections?~?\s*(\d+(?:\.\d+)+)")),
    ("theorem", re.compile(r"(?:Theorem|Lemma|Corollary)~?\s*(\d+(?:\.\d+)+)([A-Z])")),
]


def year(yy):
    # Knuth's own \date macro: years below 97 print with \hundred (20 in every file's
    # preamble; the page-0.666 examples redefine it locally), the rest with 19.
    if len(yy) != 2:
        return "?" + yy  # malformed in the source; reported as an anomaly
    return ("20" if int(yy) < 97 else "19") + yy


def parse_file(path):
    name = path.name.replace(".textxt", "")
    heads, refs = [], []
    cur = None
    body = []

    def close():
        if cur is None:
            return
        text = "\n".join(body)
        ex = NEWEX.findall(text)
        cur["new_exercise"] = ";".join(f"{n}[{m}{r}]" + ("*" if mac == "EX" else "")
                                       for mac, n, m, r in ex)
        for kind, rx in REFS:
            for m in rx.finditer(text):
                tgt = (f"{m.group(1)}-{m.group(2)}" if kind == "exercise"
                       else "".join(m.groups()))
                refs.append((cur["id"], kind, tgt))

    ordinal = 0
    src = path.read_text(encoding="latin-1").splitlines()
    for i, line in enumerate(src):
        m = HEAD.match(line)
        joined = False
        if not m and START.match(line):
            # a head whose date sits on a following line (multi-line location)
            for k in range(1, 4):
                cand = " ".join(x.strip() for x in src[i:i + k + 1])
                m = HEAD.match(cand)
                if m:
                    line, joined = cand, True
                    break
            if not m:
                print(f"unparsed head {path.name}:{i + 1}: {line[:80]}", file=sys.stderr)
        if m:
            close()
            ordinal += 1
            macro, wcode, page, loc, yy, mm, dd = m.groups()
            anomaly = ""
            if wcode != FILE_WORK.get(name) and not (wcode == "0" and page == "666"):
                anomaly = f"work code {wcode!r} differs from file's {FILE_WORK.get(name)!r}"
            if wcode == "0" and page == "666":
                anomaly = "example"
            if len(yy) != 2 or len(mm) != 2 or len(dd) != 2:
                anomaly = (anomaly + "; " if anomaly else "") + f"nonstandard date {yy}.{mm}.{dd}"
            if joined:
                anomaly = (anomaly + "; " if anomaly else "") + "head spans several lines"
            cur = {"id": f"{path.name}:{ordinal}", "file": path.name, "ordinal": ordinal,
                   "printed_key": line.split(" ", 1)[1].strip(), "macro": macro,
                   "kind": KIND[macro], "date": f"{year(yy)}-{int(mm):02d}-{int(dd):02d}", "work_code": wcode,
                   "page": page, "location": loc.replace("$", ""), "anomaly": anomaly}
            heads.append(cur)
            body = []
        elif cur is not None:
            body.append(line)
    close()
    return heads, refs


def main(errata_dir, out_prefix):
    cols = ["id", "file", "ordinal", "printed_key", "macro", "kind", "date", "work_code", "page",
            "location", "new_exercise", "anomaly"]
    allh, allr = [], []
    for p in sorted(pathlib.Path(errata_dir).glob("*.textxt")):
        h, r = parse_file(p)
        allh += h
        allr += r
    with open(out_prefix + "heads.tsv", "w", encoding="utf-8") as fh:
        fh.write("\t".join(cols) + "\n")
        for h in allh:
            fh.write("\t".join(str(h.get(c, "")).replace("\t", " ") for c in cols) + "\n")
    with open(out_prefix + "refs.tsv", "w", encoding="utf-8") as fh:
        fh.write("id\tkind\ttarget\n")
        for r in allr:
            fh.write("\t".join(r) + "\n")
    print(f"{len(allh)} heads, {len(allr)} references", file=sys.stderr)


if __name__ == "__main__":
    main(*sys.argv[1:3])
