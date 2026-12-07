#!/usr/bin/env python3
"""Align the printed Volume 4 Fascicles 6 and 7 to their alpha-test drafts and write printed units.

Inputs (all in the repository except the two renderings, which stay out of it):
  inventory/units/pf6a/, inventory/units/pf7a/        draft unit records and exercise sidecars
  inventory/errata/err4f6.textxt/, err4f7.textxt/     resolved errata rows, keyed to printed pages
  RENDER6, RENDER7                                    pdftotext -layout renderings of the pinned
                                                      fasc6a.ps.gz / fasc7a.ps.gz (glyph-repaired)

Outputs:
  research/inventory/v4f6-v4f7-printed-units/data/anchors-<work>.tsv
      one row per erratum whose item is a numbered item of the draft section: the printed page
      Knuth keys it to, the draft page of that item, and the verdict (same-page, continuation,
      differs, not-in-draft, not-tested)
  research/inventory/v4f6-v4f7-printed-units/data/summary.tsv
  inventory/units/v4f6/*.toml, inventory/units/v4f7/*.toml and the two exercise sidecars

    python3 -I research/inventory/v4f6-v4f7-printed-units/tools/build.py RENDER6 RENDER7

Draft page p is form-feed page p+7 of RENDER6 and p+13 of RENDER7 (tools/heads.py checks every
running head). Nothing from the drafts' wording is copied beyond item labels and titles, which
the draft records already carry.
"""
from __future__ import annotations

import csv
import json
import re
import sys
import tomllib
from collections import Counter, defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
INV = REPO / "inventory"
HERE = REPO / "research/inventory/v4f6-v4f7-printed-units"
DATA = HERE / "data"
INVEST = "research/inventory/v4f6-v4f7-printed-units"

ROMAN = {"i": 1, "ii": 2, "iii": 3, "iv": 4, "v": 5, "vi": 6, "vii": 7, "viii": 8, "ix": 9,
         "x": 10, "xi": 11, "xii": 12, "xiii": 13, "xiv": 14}

CFG = {
    "v4f6": dict(draft="pf6a", sections=["7.2.2.2"], errata="err4f6.textxt", ff_offset=7,
                 source="fasc6a.ps.gz"),
    "v4f7": dict(draft="pf7a", sections=["7.2.2.3", "7.4.1.2", "7.5.1"], errata="err4f7.textxt",
                 ff_offset=13, source="fasc7a.ps.gz"),
}


def pnum(p: str) -> int | None:
    """Arabic pages as themselves; roman front-matter pages as negative numbers (ordered)."""
    p = str(p).strip()
    if p.isdigit():
        return int(p)
    if p in ROMAN:
        return -100 + ROMAN[p]
    return None


def span(p: str) -> tuple[int, int] | None:
    parts = re.split(r"[-–]", str(p))
    a = pnum(parts[0])
    b = pnum(parts[-1])
    if a is None or b is None:
        return None
    return a, b


def q(s) -> str:
    return json.dumps(s, ensure_ascii=False)


def read_errata(name: str) -> list[dict]:
    rows = []
    for f in sorted((INV / "errata" / name).glob("*.tsv")):
        with f.open(encoding="utf-8") as fh:
            rows.extend(csv.DictReader(fh, delimiter="\t"))
    rows.sort(key=lambda r: int(r["id"].split(":")[1]))
    return rows


def read_sidecar(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


class Draft:
    def __init__(self, work: str, cfg: dict, render: Path):
        self.work, self.cfg = work, cfg
        self.d = cfg["draft"]
        self.units = {s: tomllib.loads((INV / "units" / self.d / f"{s}.toml").read_text("utf-8"))
                      for s in cfg["sections"]}
        self.ex = {}
        for s in cfg["sections"]:
            side = INV / "units" / self.d / f"{s}.exercises.tsv"
            if side.exists():
                self.ex[s] = {int(r["n"]): r for r in read_sidecar(side)}
        self.pages = render.read_text(encoding="utf-8", errors="replace").split("\f")
        self.repairs = []  # (draft item, sidecar value, page found in the rendered text or '')
        for s, ex in self.ex.items():
            u = self.units[s]
            lo, hi = (int(x) for x in u["answer_pages"].split("-"))
            for n, r in ex.items():
                if r["answer_page"].isdigit():
                    continue
                found = ""
                for page in range(lo, hi + 1):
                    if re.search(r"(?m)^\s*%d\.\s" % n, self.text(page)):
                        found = str(page)
                        break
                self.repairs.append((r["item"], r["answer_page"], found))
                r["draft_answer_value"] = r["answer_page"]
                r["answer_page"] = found

    def text(self, page: int) -> str:
        i = page + self.cfg["ff_offset"]
        return self.pages[i] if 0 <= i < len(self.pages) else ""

    def items(self, s: str) -> dict[str, tuple[str, str]]:
        """suffix -> (draft page span, kind) for lettered/numbered items of a draft unit."""
        u = self.units[s]
        out = {}
        for group in ("algorithms", "programs", "theorems"):
            for e in u.get(group, []):
                out[e["id"].split(":")[-1]] = (e["page"], group)
        for e in u.get("figures", []):
            out[e["id"].split(":")[-1]] = (e["page"], "figures")
        for e in u.get("tables", []):
            out[e["id"].split(":")[-1]] = (e["page"], "tables")
        return out

    def ex_span(self, s: str, n: int, answer: bool) -> tuple[int, int] | None:
        ex = self.ex.get(s, {})
        if n not in ex:
            return None
        col = "answer_page" if answer else "page"
        start = ex[n][col]
        if not start or not start.isdigit():
            return None
        nxt = None
        for m in range(n + 1, max(ex) + 1):
            if m in ex and ex[m][col].isdigit():
                nxt = int(ex[m][col])
                break
        if nxt is None:
            nxt = int(start) + (6 if answer else 2)
        return int(start), max(int(start), nxt)


# Anchors read by hand in the rendered draft (verdict, note).
HAND = {
    "err4f7.textxt:156": ("adjacent-text", "Algorithm P's step list is on draft p.174; the top of draft p.175 "
                          "is the paragraph modifying its steps P3 and P5, which is what the head locates"),
}


def verdict(printed: int, sp: tuple[int, int] | None) -> str:
    if sp is None:
        return "not-in-draft"
    a, b = sp
    if printed == a:
        return "same-page"
    if a < printed <= b:
        return "continuation"
    return "differs"


def anchors(work: str, dr: Draft, rows: list[dict]) -> list[dict]:
    out = []
    for r in rows:
        item = r["item"]
        parts = item.split(":")
        if len(parts) != 3 or parts[0] != work:
            continue
        s, suf = parts[1], parts[2]
        if s not in dr.units:
            continue
        printed = pnum(r["page"])
        m = re.fullmatch(r"(ex|ans)-(\d+)", suf)
        draft_page, v = "", ""
        if m:
            sp = dr.ex_span(s, int(m.group(2)), m.group(1) == "ans")
            draft_page = "" if sp is None else str(sp[0])
            v = verdict(printed, sp)
        elif re.fullmatch(r"eq-\d+", suf):
            n = suf[3:]
            pat = re.compile(r"\(" + n + r"\)")
            hits = [p for p in (printed, printed - 1) if p is not None and p > 0 and pat.search(dr.text(p))]
            draft_page = str(hits[0]) if hits else ""
            v = "same-page" if hits and hits[0] == printed else ("continuation" if hits else "not-found-in-text")
        elif re.fullmatch(r"fig-A-\d+", suf):
            pat = re.compile(r"Fig\. A.?" + suf[6:] + r"\b")
            hits = [p for p in (printed, printed - 1) if p is not None and p > 0 and pat.search(dr.text(p))]
            draft_page = str(hits[0]) if hits else ""
            v = "same-page" if hits and hits[0] == printed else ("continuation" if hits else "not-found-in-text")
        else:
            items = dr.items(s)
            if suf in items:
                draft_page = items[suf][0]
                v = verdict(printed, span(draft_page))
            else:
                v = "not-tested"
        if r["id"] in HAND:
            v, note = HAND[r["id"]]
        else:
            note = ""
        out.append(dict(note=note, erratum=r["id"], printed_key=r["printed_key"], printed_page=r["page"],
                        item=item, draft_item=f"{dr.d}:{s}:{suf}", draft_page=draft_page,
                        verdict=v, errata_standing=r["standing"]))
    return out


def write_tsv(path: Path, rows: list[dict], cols: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, delimiter="\t", lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in cols})


# ------------------------------------------------------------------ unit writing -----------
def toml_list_of_tables(name: str, entries: list[dict]) -> str:
    if not entries:
        return f"{name} = []\n"
    lines = [f"{name} = ["]
    for i, e in enumerate(entries):
        body = ", ".join(f"{k} = {q(v)}" for k, v in e.items())
        lines.append("  { " + body + " }" + ("," if i < len(entries) - 1 else ""))
    lines.append("]")
    return "\n".join(lines) + "\n"


def unit_toml(f: dict) -> str:
    """f: ordered fields; values str/list[str]/list[dict]/dict; '#comment' keys append comments."""
    out = []
    for k, v in f.items():
        if k.startswith("#"):
            continue
        comment = f.get("#" + k)
        tail = f"  # {comment}" if comment else ""
        if isinstance(v, str) and k == "notes":
            out.append(f'notes = """{v}"""')
        elif isinstance(v, str) or isinstance(v, int):
            out.append(f"{k} = {q(v)}{tail}")
        elif isinstance(v, dict):
            out.append(f"{k} = {{ " + ", ".join(f"{a} = {q(b)}" for a, b in v.items()) + f" }}{tail}")
        elif v and isinstance(v[0], dict):
            out.append(toml_list_of_tables(k, v).rstrip("\n") + tail)
        else:
            out.append(f"{k} = [" + ", ".join(q(x) for x in v) + f"]{tail}")
    return "\n".join(out) + "\n"


def attested(anch: list[dict]) -> dict[str, list[str]]:
    """printed item suffix key -> errata ids that name it on a page consistent with the draft."""
    att = defaultdict(list)
    for a in anch:
        if a["verdict"] in ("same-page", "continuation", "adjacent-text"):
            att[a["item"]].append(a["erratum"])
    return att


def printed_items(work: str, dr: Draft, s: str, att: dict, anchor_file: str) -> dict[str, list]:
    u = dr.units[s]
    res = {}
    for group in ("algorithms", "programs", "theorems"):
        lst = []
        for e in u.get(group, []):
            suf = e["id"].split(":")[-1]
            pid = f"{work}:{s}:{suf}"
            ne = {"id": pid}
            for k in ("label", "page", "steps", "region", "note"):
                if k in e:
                    ne[k] = e[k]
            ne["draft_item"] = e["id"]
            if att.get(pid):
                ne["standing"] = "observed"
                ne["evidence"] = (f"sources/registry.tsv:{CFG[work]['errata']} keys {', '.join(att[pid])} "
                                  f"name it on this printed page; {anchor_file}")
            else:
                ne["standing"] = "provisional"
                ne["evidence"] = f"draft page of {e['id']} under the page identity of {anchor_file}"
            lst.append(ne)
        res[group] = lst
    for group in ("figures", "tables"):
        lst = []
        for e in u.get(group, []):
            suf = e["id"].split(":")[-1]
            pid = f"{work}:{s}:{suf}"
            ne = {"id": pid, "page": e["page"]}
            if "region" in e:
                ne["region"] = e["region"]
            ne["standing"] = "observed" if att.get(pid) else "provisional"
            if att.get(pid):
                ne["evidence"] = f"sources/registry.tsv:{CFG[work]['errata']} keys {', '.join(att[pid])}"
            lst.append(ne)
        res[group] = lst
    return res


def printed_sidecar(work: str, dr: Draft, s: str, att: dict, anchor_file: str) -> list[dict]:
    rows = []
    for n, r in sorted(dr.ex[s].items()):
        ex_id, ans_id = f"{work}:{s}:ex-{n}", f"{work}:{s}:ans-{n}"
        pe, pa = att.get(ex_id, []), att.get(ans_id, [])
        rows.append(dict(
            item=ex_id, n=str(n), page=r["page"], rating=r["rating"], answer_page=r["answer_page"],
            page_basis=("errata " + " ".join(x.split(":")[1] for x in pe)) if pe else "draft page",
            answer_basis=("errata " + " ".join(x.split(":")[1] for x in pa)) if pa else (
                ("draft text (sidecar value " + r["draft_answer_value"] + ")" if "draft_answer_value" in r else "draft page")
                if r["answer_page"] else "no answer in the draft"),
            draft_item=r["item"],
            standing="observed" if (pe or pa) and not (r["answer_page"] and not pa and not pe) else "provisional",
            evidence=f"{dr.d} sidecar row {r['item']}; {anchor_file}"
                     + (f"; sources/registry.tsv:{CFG[work]['errata']}" if pe or pa else ""),
        ))
    # observed only where Knuth's printed-page key names the exercise or its answer; the other
    # column's page then still rests on the draft (page_basis/answer_basis say which)
    for row in rows:
        row["standing"] = "observed" if row["page_basis"] != "draft page" or row["answer_basis"].startswith("errata") else "provisional"
    return rows


SIDE_COLS = ["item", "n", "page", "rating", "answer_page", "page_basis", "answer_basis", "draft_item",
             "standing", "evidence"]
ANCHOR_COLS = ["erratum", "printed_key", "printed_page", "item", "draft_item", "draft_page", "verdict",
               "errata_standing", "note"]


def main(render6: str, render7: str) -> None:
    renders = {"v4f6": Path(render6), "v4f7": Path(render7)}
    summary = []
    for work, cfg in CFG.items():
        dr = Draft(work, cfg, renders[work])
        rows = read_errata(cfg["errata"])
        anch = anchors(work, dr, rows)
        anchor_file = f"{INVEST}/data/anchors-{work}.tsv"
        write_tsv(DATA / f"anchors-{work}.tsv", anch, ANCHOR_COLS)
        c = Counter(a["verdict"] for a in anch)
        summary.append(dict(work=work, draft=dr.d, errata_rows=str(len(rows)), item_anchors=str(len(anch)),
                            **{k: str(c.get(k, 0)) for k in
                               ("same-page", "continuation", "adjacent-text", "differs", "not-in-draft", "not-found-in-text",
                                "not-tested")}))
        att = attested(anch)
        write_tsv(DATA / f"draft-sidecar-repairs-{work}.tsv",
                  [dict(draft_item=a, sidecar_answer_page=b, answer_found_on_draft_page=c) for a, b, c in dr.repairs],
                  ["draft_item", "sidecar_answer_page", "answer_found_on_draft_page"])
        for s in cfg["sections"]:
            if s in dr.ex:
                side = printed_sidecar(work, dr, s, att, anchor_file)
                write_tsv(INV / "units" / work / f"{s}.exercises.tsv", side, SIDE_COLS)
                obs = sum(1 for r in side if r["standing"] == "observed")
                summary[-1][f"ex_rows_{s}"] = f"{len(side)} ({obs} observed)"
            items = printed_items(work, dr, s, att, anchor_file)
            for g, lst in items.items():
                summary[-1][f"{s}_{g}"] = f"{len(lst)} ({sum(1 for e in lst if e['standing'] == 'observed')} observed)"
            (HERE / "data" / f"items-{work}-{s}.json").write_text(
                json.dumps(items, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    cols = sorted({k for r in summary for k in r}, key=lambda k: (k not in ("work", "draft"), k))
    write_tsv(DATA / "summary.tsv", summary, cols)


if __name__ == "__main__":
    main(*sys.argv[1:3])
