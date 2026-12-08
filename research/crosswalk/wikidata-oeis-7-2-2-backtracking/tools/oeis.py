#!/usr/bin/env python3
"""Search OEIS (fmt=json) for each query in QUERIES.tsv and keep number, name and first terms.

Usage: oeis.py QUERIES.tsv > data/oeis-YYYYMMDD.json
QUERIES.tsv: concept<TAB>query (an id:Annnnnn or comma-separated terms). At most 10 hits per query.
"""
import csv
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

UA = "kf-crosswalk/0.1 (research inventory; low volume)"


def search(q):
    """Retry on HTTP 429 with backoff (10 s doubling, at most 6 tries)."""
    for k in range(6):
        try:
            return _search(q)
        except urllib.error.HTTPError as e:
            if e.code != 429 or k == 5:
                raise
            time.sleep(10 * 2 ** k)


def _search(q):
    url = "https://oeis.org/search?" + urllib.parse.urlencode({"q": q, "fmt": "json"})
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60) as r:
        return json.load(r)


def main(path):
    out = []
    for row in csv.reader(open(path), delimiter="\t"):
        if not row or row[0].startswith("#"):
            continue
        concept, q = row
        res = search(q) or []
        if isinstance(res, dict):
            res = res.get("results") or []
        hits = [{"A": "A%06d" % h["number"], "name": h["name"], "data": h["data"][:200],
                 "offset": h.get("offset"), "revision": h.get("revision"), "time": h.get("time")} for h in res[:10]]
        out.append({"concept": concept, "query": q, "hits": hits})
        time.sleep(5)
    json.dump({"fetched": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "endpoint": "https://oeis.org/search?fmt=json",
               "queries": out}, sys.stdout, indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main(sys.argv[1])
