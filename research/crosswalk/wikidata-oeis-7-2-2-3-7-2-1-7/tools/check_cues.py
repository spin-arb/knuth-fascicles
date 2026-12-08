#!/usr/bin/env python3
"""Check that each 'new' placement's cue occurs in its record (label, aliases, summary, content, relations).

Usage: check_cues.py REPO_ROOT data/placements.tsv   (exits 1 on any miss)
"""
import csv
import sys
import tomllib


def main(root, path):
    bad = 0
    for r in csv.DictReader(open(path), delimiter="\t"):
        if r["basis"] != "new":
            continue
        d = tomllib.load(open(f"{root}/inventory/concepts/{r['concept']}.toml", "rb"))
        text = " ".join([d.get("label", ""), " ".join(d.get("aliases", [])), d.get("summary", "")]
                        + [c["text"] for c in d.get("content", [])]
                        + [x["rel"] + ":" + x["to"] for x in d.get("relations", [])])
        if r["cue"] not in text:
            print("MISS", r["concept"], r["qid"], repr(r["cue"]))
            bad += 1
    print("cue misses:", bad)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main(*sys.argv[1:])
