#!/usr/bin/env python3
"""Resolve enwiki titles to Wikidata items one by one through Wikidata's page endpoints.

Used because on 2026-12-08 the Wikidata Query Service (HTTP 429, '1 req / min during an outage')
and the Action APIs of Wikidata and enwiki (HTTP 429) refused this host, while the page endpoints
answered. Usage: lookup_pages.py TITLES.txt [QIDS...] > data/wikidata-pages-lookup.json
Title -> QID: the redirect of https://www.wikidata.org/wiki/Special:ItemByTitle/enwiki/<title>.
QID -> record: https://www.wikidata.org/wiki/Special:EntityData/<QID>.json (label, description,
aliases in English, enwiki sitelink, lastrevid, modified). At most one request per 3 s, backing off on HTTP 429.
"""
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

UA = "kf-crosswalk/0.1 (research inventory; low volume)"
BASE = "https://www.wikidata.org/wiki/"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


opener = urllib.request.build_opener(NoRedirect)


def retry(f, *a):
    """Retry on HTTP 429 with backoff (5 s doubling, at most 6 tries)."""
    for k in range(6):
        try:
            return f(*a)
        except urllib.error.HTTPError as e:
            if e.code != 429 or k == 5:
                raise
            time.sleep(5 * 2 ** k)


def item_by_title(title):
    url = BASE + "Special:ItemByTitle/enwiki/" + urllib.parse.quote(title.replace(" ", "_"))
    try:
        opener.open(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=30)
    except urllib.error.HTTPError as e:
        if e.code in (301, 302, 303):
            loc = e.headers.get("Location", "")
            tail = loc.rsplit("/", 1)[-1]
            return tail if tail.startswith("Q") else None
        if e.code == 404:
            return None
        raise
    return None


def entity(qid):
    url = BASE + "Special:EntityData/" + qid + ".json"
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=30) as r:
        data = json.load(r)
    e = next(iter(data["entities"].values()))
    return {"id": e["id"], "label": e.get("labels", {}).get("en", {}).get("value", ""),
            "description": e.get("descriptions", {}).get("en", {}).get("value", ""),
            "aliases": [a["value"] for a in e.get("aliases", {}).get("en", [])],
            "enwiki": e.get("sitelinks", {}).get("enwiki", {}).get("title", ""),
            "lastrevid": e.get("lastrevid"), "modified": e.get("modified")}


def main(tpath, *qids):
    titles = [t.strip() for t in open(tpath) if t.strip()] if tpath != "-" else []
    by_title, items = {}, {}
    for t in titles:
        by_title[t] = retry(item_by_title, t)
        time.sleep(3)
    want = sorted({q for q in by_title.values() if q} | set(qids))
    for q in want:
        items[q] = retry(entity, q)
        time.sleep(3)
    json.dump({"fetched": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
               "endpoints": [BASE + "Special:ItemByTitle/enwiki/", BASE + "Special:EntityData/"],
               "by_title": by_title, "items": items}, sys.stdout, indent=1, ensure_ascii=False, sort_keys=True)


if __name__ == "__main__":
    main(*sys.argv[1:])
