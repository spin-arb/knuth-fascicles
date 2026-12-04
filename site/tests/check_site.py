#!/usr/bin/env python3
"""Check the built site (site/_build/public) as GitHub Pages will serve it.

    python3 site/tests/check_site.py

- Every internal link, image, script and stylesheet of every built page resolves to a built
  file under the site_url's base path (/knuth-fascicles/), with its #anchor present; this
  includes the link-preview URLs (og:url, og:image).
- Every page has a non-empty, unique meta description and a canonical URL under site_url.
- llms.txt lists every generated page once, each link resolving to a Markdown copy that
  exists beside the page's HTML; llms-full.txt exists.
- sitemap.xml lists every generated page, robots.txt names the sitemap.
- The JSON exports parse, and every concept and section in them has a page.
- No page is a redirect stub (no meta refresh).

Exits 1 listing every problem. Adapted by meaning from lmmx/mibz2's docs/scripts/check_site.py.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import tomllib
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlparse

ROOT = Path(__file__).resolve().parents[2]
BUILD = ROOT / "site/_build"
PUBLIC = BUILD / "public"
PREVIEW = {"og:image", "og:url", "twitter:image"}


class Parse(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.ids, self.meta, self.canonical, self.refresh = [], set(), {}, None, False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.add(a["id"])
        if tag == "a" and a.get("name"):
            self.ids.add(a["name"])
        if tag == "meta":
            k = a.get("property") or a.get("name")
            if k:
                self.meta[k] = a.get("content", "")
                if k in PREVIEW and a.get("content"):
                    self.links.append(a["content"])
            if (a.get("http-equiv") or "").lower() == "refresh":
                self.refresh = True
        if tag == "link" and a.get("rel") == "canonical":
            self.canonical = a.get("href")
        for key in ("href", "src"):
            v = a.get(key)
            if v and not (tag == "link" and a.get("rel") in ("preconnect", "dns-prefetch")):
                self.links.append(v)


def main():
    cfg = tomllib.loads((BUILD / "zensical.toml").read_text())
    site_url = cfg["project"]["site_url"]
    base = urlparse(site_url).path  # /knuth-fascicles/
    host = urlparse(site_url).netloc
    problems = []
    pages = {}
    for f in sorted(PUBLIC.rglob("*.html")):
        rel = f.relative_to(PUBLIC).as_posix()
        p = Parse()
        p.feed(f.read_text(encoding="utf-8"))
        pages[rel] = p

    def target(url_path: str) -> Path | None:
        if not url_path.startswith(base):
            return None
        local = unquote(url_path[len(base):])
        f = PUBLIC / local
        if url_path.endswith("/") or local == "":
            f = f / "index.html"
        return f

    descs = {}
    for rel, p in pages.items():
        page_url = urljoin(f"https://{host}{base}", rel.replace("index.html", ""))
        if rel == "404.html":
            continue
        if p.refresh:
            problems.append(f"{rel}: a redirect page")
        d = p.meta.get("description", "").strip()
        if not d:
            problems.append(f"{rel}: no meta description")
        else:
            descs.setdefault(d, []).append(rel)
        if not p.canonical or not p.canonical.startswith(site_url):
            problems.append(f"{rel}: canonical {p.canonical!r} is not under {site_url}")
        for link in p.links:
            if link.startswith(("mailto:", "javascript:", "data:")):
                continue
            u = urlparse(urljoin(page_url, link))
            if u.scheme in ("http", "https") and u.netloc != host:
                continue  # external
            f = target(u.path)
            if f is None:
                problems.append(f"{rel}: link outside the site's base path: {link}")
                continue
            if not f.exists():
                problems.append(f"{rel}: broken link {link}")
                continue
            if u.fragment and f.suffix == ".html":
                tgt = pages.get(f.relative_to(PUBLIC).as_posix())
                if tgt is not None and unquote(u.fragment) not in tgt.ids:
                    problems.append(f"{rel}: missing anchor {link}")
    for d, rels in descs.items():
        if len(rels) > 1:
            problems.append(f"duplicate description on {len(rels)} pages: {rels[:3]}")

    # llms.txt and Markdown copies
    md_pages = sorted(p.relative_to(BUILD / "docs").as_posix() for p in (BUILD / "docs").rglob("index.md"))
    llms = (PUBLIC / "llms.txt").read_text(encoding="utf-8") if (PUBLIC / "llms.txt").exists() else ""
    if not llms:
        problems.append("no llms.txt")
    if not (PUBLIC / "llms-full.txt").exists():
        problems.append("no llms-full.txt")
    listed = re.findall(r"\]\((https?://[^)]+)\)", llms)
    listed_md = [u for u in listed if u.endswith("/index.md") or u.endswith("index.md")]
    seen = set()
    for u in listed_md:
        path = urlparse(u).path
        if path in seen:
            problems.append(f"llms.txt lists {u} twice")
        seen.add(path)
        f = target(path)
        if f is None or not f.exists():
            problems.append(f"llms.txt links a missing Markdown copy: {u}")
        elif not f.with_name("index.html").exists():
            problems.append(f"llms.txt links a Markdown copy with no page: {u}")
    if len(seen) != len(md_pages):
        problems.append(f"llms.txt lists {len(seen)} pages, the site has {len(md_pages)}")

    # sitemap and robots
    sm = (PUBLIC / "sitemap.xml").read_text(encoding="utf-8") if (PUBLIC / "sitemap.xml").exists() else ""
    locs = set(re.findall(r"<loc>([^<]+)</loc>", sm))
    for m in md_pages:
        u = site_url + m[: -len("index.md")]
        if u not in locs:
            problems.append(f"sitemap.xml lacks {u}")
    robots = (PUBLIC / "robots.txt").read_text() if (PUBLIC / "robots.txt").exists() else ""
    if "/pr-preview/" not in site_url and f"Sitemap: {site_url}sitemap.xml" not in robots:
        problems.append("robots.txt does not name the sitemap")

    # exports
    inv = json.loads((PUBLIC / "data/inventory.json").read_text(encoding="utf-8"))
    json.loads((PUBLIC / "data/concepts.jsonld").read_text(encoding="utf-8"))
    loc = json.loads((PUBLIC / "data/locators.json").read_text(encoding="utf-8"))
    for c in inv["concepts"]:
        if not (PUBLIC / "concepts" / c["id"] / "index.html").exists():
            problems.append(f"concept {c['id']} has no page")
    for u in inv["units"]:
        f = target(urlparse(u["_url"]).path) if u["_url"].startswith(site_url) else PUBLIC / urlparse(u["_url"]).path.split(base, 1)[-1] / "index.html"
        if f is None or not f.exists():
            problems.append(f"section {u['id']} has no page at {u['_url']}")
    for r in loc["records"]:
        f = PUBLIC / r["u"].split("#")[0].split("?")[0]
        if not (f / "index.html").exists() and not f.exists():
            problems.append(f"locator record {r['id']} points to a missing page {r['u']}")

    # concept content statements: notation, page, Markdown copy and exports (statements.test.py)
    st = subprocess.run([sys.executable, str(Path(__file__).with_name("statements.test.py"))], capture_output=True, text=True)
    print(st.stdout.strip().splitlines()[-1] if st.stdout.strip() else st.stderr.strip()[:300])
    if st.returncode:
        problems += [l for l in st.stdout.splitlines() if l.startswith("FAIL")] or ["statements.test.py failed: " + st.stderr.strip()[:300]]

    print(f"checked {len(pages)} HTML pages, {len(listed_md)} llms.txt entries, {len(locs)} sitemap URLs, {len(loc['records'])} locator records")
    if problems:
        print(f"{len(problems)} problems:")
        for p in problems[:300]:
            print("  " + p)
        sys.exit(1)
    print("no problems")


if __name__ == "__main__":
    main()
