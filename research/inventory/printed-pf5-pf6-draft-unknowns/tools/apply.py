#!/usr/bin/env python3
"""Add the draft readings of data/readings.tsv to the concept records, then carry them to print.

Step 1 appends each reading as a content item (`at = "<draft>:p<page>"`, standing observed) to the
end of its record's `content` array (skipped if an item with the same text exists). Step 2 runs the
frozen #178 rule (research/inventory/printed-pf5-pf6-concept-locators/tools/locate.py, imported
unchanged; only its note and output path differ) over the same records, writing data/locators.tsv.
Usage (repository root): apply.py [--apply]
"""
import csv, importlib.util, sys

HERE = "research/inventory/printed-pf5-pf6-draft-unknowns"
spec = importlib.util.spec_from_file_location("locate", "research/inventory/printed-pf5-pf6-concept-locators/tools/locate.py")
locate = importlib.util.module_from_spec(spec); spec.loader.exec_module(locate)
locate.NOTE = ("# draft content in pf5b/pf5c/pf6a read 2026-12-08 and carried to v4f5/v4f6/v4b by the #178 rule; "
               f"readings and per-locator standing: {HERE}/data/readings.tsv, {HERE}/data/locators.tsv\n")


def q(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def add_readings(apply):
    rows = list(csv.DictReader(open(f"{HERE}/data/readings.tsv"), delimiter="\t"))
    by = {}
    for r in rows:
        by.setdefault(r["concept"], []).append(r)
    for c, rs in by.items():
        p = f"inventory/concepts/{c}.toml"
        txt = open(p, encoding="utf-8").read()
        start = txt.index("\ncontent = [")
        end = txt.index("\n]", start)
        new = [r for r in rs if q(r["text"]) not in txt]
        lines = "".join(f'\n  {{ kind = {q(r["kind"])}, text = {q(r["text"])}, at = "{r["draft"]}:p{r["page"]}", '
                        f'standing = "observed", evidence = {q(r["evidence"])} }},' for r in new)
        body = txt[start:end].rstrip()
        if body.endswith("}"):
            body += ","
        txt = txt[:start] + body + lines + txt[end:]
        print(c, len(new), "items")
        if apply:
            open(p, "w", encoding="utf-8").write(txt)
    return list(by)


if __name__ == "__main__":
    apply = "--apply" in sys.argv
    cs = add_readings(apply)
    open(f"{HERE}/data/concepts.txt", "w").write("\n".join(cs) + "\n")
    sys.argv = ["locate.py", f"{HERE}/data/concepts.txt", f"{HERE}/data/locators.tsv"] + (["--apply"] if apply else [])
    locate.main()
