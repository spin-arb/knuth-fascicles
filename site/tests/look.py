#!/usr/bin/env python3
"""Render representative pages of the built site in Chromium and check them.

    python3 site/tests/look.py [--out DIR] [--pages path/ ...] [--base /knuth-fascicles/]

Serves site/_build/public under the GitHub Pages project path, opens each page at desktop
and phone widths in the light (paper) and dark (boxed-set) schemes, writes screenshots and a
report, and fails on objective defects: console errors, failed requests to the site itself,
horizontal page overflow on a phone, unrendered maths, a missing H1, or locator search
returning nothing for a known query. The screenshots are for a person to read.
"""

from __future__ import annotations

import argparse
import os
import functools
import http.server
import socketserver
import sys
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PUBLIC = ROOT / "site/_build/public"

DEFAULT_PAGES = [
    "",
    "works/pf5c/",
    "works/v1f1/",
    "works/v4f2/",
    "works/pf6a/7.2.2.2/",
    "works/pf5c/7.2.2.1/",
    "works/pf5c/7.2.2.1/exercises/",
    "works/pf3b/7.2.1.4/exercises/",
    "concepts/algorithm-7-2-1-4h/",
    "works/v1/2.3.1/",
    "concepts/dancing-links/",
    "concepts/algorithm-7-2-2-1x/",
    "concepts/bit-mapping-by-cyclic-delta-shifts/",
    "concepts/",
    "classifications/",
    "classifications/msc2020/",
    "lineage/",
    "lineage/v4f2/",
    "errata/",
    "research/",
    "research/inventory/swar-byte-comparison/",
    "coverage/",
    "find/?q=7.2.2.1X",
    "find/?q=Gompertz",
    "about/",
]


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def serve(base: str):
    # serve PUBLIC at <base> by translating paths
    class H(Quiet):
        def translate_path(self, path):
            p = path.split("?", 1)[0].split("#", 1)[0]
            if p.startswith(base):
                p = "/" + p[len(base):]
            else:
                p = "/__outside__" + p
            return str(PUBLIC) + p if not p.endswith("/") else str(PUBLIC) + p + "index.html"

    httpd = socketserver.ThreadingTCPServer(("127.0.0.1", 0), H)
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()
    return httpd, httpd.server_address[1]


def katex_parses(browser, url) -> list[str]:
    """Every notation atom of every concept content statement, parsed by the KaTeX the pages load
    (strict mode, errors thrown), so that no statement anywhere shows a KaTeX error."""
    sys.path.insert(0, str(ROOT / "site"))
    import tomllib

    from kfsite.mathtext import segments

    atoms = set()
    for f in (ROOT / "inventory/concepts").glob("*.toml"):
        for e in tomllib.loads(f.read_text()).get("content") or []:
            atoms |= {tex for kind, _, tex in segments(e.get("text", "")) if kind == "tex"}
    page = browser.new_page()
    page.goto(url, wait_until="networkidle")
    bad = page.evaluate("(a) => a.filter(t => { try { katex.renderToString(t, {throwOnError: true, strict: 'error'}); return false } catch (e) { return true } })", sorted(atoms))
    page.close()
    print(f"KaTeX parsed {len(atoms) - len(bad)} of {len(atoms)} statement notation atoms")
    return [f"KaTeX cannot parse statement notation {t!r}" for t in bad]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "site/_build/shots"))
    ap.add_argument("--base", default="/knuth-fascicles/")
    ap.add_argument("--pages", nargs="*", default=DEFAULT_PAGES)
    ap.add_argument("--schemes", nargs="*", default=["light", "dark"])
    ap.add_argument("--full", action="store_true", help="full-page screenshots")
    a = ap.parse_args()
    from playwright.sync_api import sync_playwright

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    httpd, port = serve(a.base)
    origin = f"http://127.0.0.1:{port}"
    problems, report = [], ["| page | view | notes |", "|---|---|---|"]
    with sync_playwright() as pw:
        exe = os.environ.get("KF_CHROMIUM")  # a preinstalled Chromium, if the pinned one is absent
        browser = pw.chromium.launch(executable_path=exe) if exe else pw.chromium.launch()
        problems += katex_parses(browser, f"{origin}{a.base}about/")
        for scheme in a.schemes:
            for view, vp in (("desktop", {"width": 1366, "height": 900}), ("phone", {"width": 390, "height": 844})):
                ctx = browser.new_context(viewport=vp, color_scheme=scheme, device_scale_factor=1)
                page = ctx.new_page()
                errors = []
                page.on("console", lambda m, errors=errors: errors.append(m.text) if m.type == "error" and not m.text.startswith("Failed to load resource") else None)
                page.on("requestfailed", lambda r, errors=errors: errors.append(f"request failed: {r.url}") if r.url.startswith(origin) else None)
                page.on("response", lambda r, errors=errors: errors.append(f"{r.status}: {r.url}") if r.url.startswith(origin) and r.status >= 400 else None)
                for path in a.pages:
                    errors.clear()
                    url = f"{origin}{a.base}{path}"
                    page.goto(url, wait_until="networkidle")
                    if path.startswith("find/"):
                        page.wait_for_selector(".kf-find__results li", timeout=5000)
                    notes = []
                    overflow = page.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
                    if overflow > 2:
                        notes.append(f"horizontal overflow {overflow}px")
                    if not page.query_selector("h1"):
                        notes.append("no h1")
                    raw_math = page.evaluate("[...document.querySelectorAll('.arithmatex')].filter(e => !e.dataset.katex).length")
                    if raw_math:
                        notes.append(f"{raw_math} unrendered formulas")
                    bad_math = page.evaluate("document.querySelectorAll('.katex-error').length")
                    if bad_math:
                        notes.append(f"{bad_math} formulas KaTeX could not parse")
                    if path.startswith("about/") and not page.evaluate("document.querySelectorAll('.arithmatex .katex').length"):
                        notes.append("KaTeX did not typeset the About page's formulas")
                    if path.startswith("find/"):
                        n = page.evaluate("document.querySelectorAll('.kf-find__results li').length")
                        top = page.evaluate("(document.querySelector('.kf-find__results li a')||{}).textContent")
                        if not n:
                            notes.append("search returned nothing")
                        report.append(f"| {path} | {scheme} {view} | search: {n} results, first “{top}” |")
                    notes += errors
                    name = (path.split("?")[0].strip("/").replace("/", "_") or "home") + f"--{view}-{scheme}.png"
                    page.screenshot(path=str(out / name), full_page=a.full)
                    if notes:
                        problems.append(f"{path} ({scheme} {view}): " + "; ".join(notes))
                    report.append(f"| {path} | {scheme} {view} | {'; '.join(notes) or 'ok'} |")
                ctx.close()
        browser.close()
    httpd.shutdown()
    (out / "report.md").write_text("\n".join(report) + "\n")
    print("\n".join(report))
    if problems:
        print("\nPROBLEMS:\n" + "\n".join(problems))
        sys.exit(1)


if __name__ == "__main__":
    main()
