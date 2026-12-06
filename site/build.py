#!/usr/bin/env python3
"""Generate the public reference site from the inventory.

    python3 site/build.py            # pages, data and config into site/_build/
    python3 site/build.py --post     # after `zensical build`: Markdown copies, llms*.txt
    python3 site/build.py --all      # generate, build with the pinned Zensical, post

Everything is derived from the canonical records (inventory/, sources/registry.tsv,
frontier/surface.tsv, research/*/data alignment tables); nothing here holds inventory content.
Standard library only (Python 3.11+); Zensical runs separately, pinned in ZENSICAL.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

from kfsite.load import load, work_sort_key  # noqa: E402
from kfsite.machine import concepts_jsonld, inventory_json, llms_txt, locator_index  # noqa: E402
from kfsite.pages import Site, clean_title  # noqa: E402

BUILD = HERE / "_build"
DOCS = BUILD / "docs"
MACHINE = BUILD / "machine"
PUBLIC = BUILD / "public"
ZENSICAL = "zensical==0.0.71"


def toml_str(s: str) -> str:
    return json.dumps(s, ensure_ascii=False)


def nav_toml(site: Site, pages) -> str:
    by_path = {p.path: p for p in pages}

    def entry(title, path):
        return "{ " + toml_str(title) + " = " + toml_str(path + "index.md") + " }"

    vol_names = {"1": "Volume 1", "2": "Volume 2", "3": "Volume 3", "4": "Volume 4"}
    lib = ['"index.md"']
    groups = {}
    for wid in site.work_order:
        w = site.inv.works[wid]
        groups.setdefault(w.volume, []).append(w)
    for vol, ws in sorted(groups.items()):
        items = []
        for w in ws:
            sec = [toml_str(w.url + "index.md")] + [entry(by_path[u.url].nav_title, u.url) for u in w.units]
            items.append("{ " + toml_str(f"{w.id} · {clean_title(w)}") + " = [" + ", ".join(sec) + "] }")
        lib.append("{ " + toml_str(vol_names.get(vol, vol)) + " = [" + ", ".join(items) + "] }")
    concepts = ['"concepts/index.md"'] + [entry(p.nav_title, p.path) for p in pages if p.kind == "concept"]
    classes = ['"classifications/index.md"'] + [entry(p.nav_title, p.path) for p in pages if p.kind == "scheme"]
    research = ['"research/index.md"'] + [entry(p.nav_title, p.path) for p in pages if p.kind == "investigation"]
    lineage = ['"lineage/index.md"'] + [entry(p.nav_title, p.path) for p in pages if p.kind == "alignment"]
    nav = [
        "{ \"Library\" = [" + ", ".join(lib) + "] }",
        "{ \"Concepts\" = [" + ", ".join(concepts) + "] }",
        "{ \"Classifications\" = [" + ", ".join(classes) + "] }",
        "{ \"Lineage\" = [" + ", ".join(lineage) + "] }",
        entry("Errata", "errata/"),
        "{ \"Research\" = [" + ", ".join(research) + "] }",
        entry("Coverage", "coverage/"),
        entry("Find", "find/"),
        "{ \"About\" = [" + ", ".join([toml_str("about/index.md"), entry("Sources", "sources/"), entry("Data", "data/")]) + "] }",
    ]
    return "nav = [\n  " + ",\n  ".join(nav) + ",\n]\n"


def asset_version() -> str:
    sha = os.environ.get("GITHUB_SHA")
    if not sha:
        try:
            sha = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
        except (OSError, subprocess.CalledProcessError):
            sha = "dev"
    return sha[:12]


def generate():
    inv = load()
    site = Site(inv)
    pages = site.build()
    paths = [p.path for p in pages]
    dup = {x for x in paths if paths.count(x) > 1}
    if dup:
        raise SystemExit(f"two pages share a path: {sorted(dup)}")
    if BUILD.exists():
        shutil.rmtree(BUILD)
    DOCS.mkdir(parents=True)
    MACHINE.mkdir(parents=True)
    for p in pages:
        f = DOCS / p.path / "index.md"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(p.site_markdown(), encoding="utf-8")
        m = MACHINE / p.path / "index.md"
        m.parent.mkdir(parents=True, exist_ok=True)
        m.write_text(p.machine_markdown(), encoding="utf-8")
    shutil.copytree(HERE / "assets", DOCS / "assets")
    shutil.copytree(HERE / "overrides", BUILD / "overrides")
    data = DOCS / "data"
    data.mkdir(exist_ok=True)
    (data / "locators.json").write_text(json.dumps(locator_index(site), ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    (data / "inventory.json").write_text(json.dumps(inventory_json(site), ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    (data / "concepts.jsonld").write_text(json.dumps(concepts_jsonld(site), ensure_ascii=False, indent=1), encoding="utf-8")
    llms, full = llms_txt(site, pages)
    (MACHINE / "llms.txt").write_text(llms, encoding="utf-8")
    (MACHINE / "llms-full.txt").write_text(full, encoding="utf-8")

    cfg = (ROOT / "zensical.toml").read_text(encoding="utf-8")
    v = asset_version()
    cfg = cfg.replace('?v=dev"', f'?v={v}"')
    url = os.environ.get("KF_SITE_URL")
    if url:
        cfg = re.sub(r'(?m)^site_url = ".*"$', f"site_url = {toml_str(url)}", cfg)
    cfg = cfg.replace("[project]\n", "[project]\n" + nav_toml(site, pages), 1)
    tomllib.loads(cfg)  # fail here, not inside Zensical, if the generated config is malformed
    (BUILD / "zensical.toml").write_text(cfg, encoding="utf-8")
    print(f"generated {len(pages)} pages from {len(inv.units)} section records, {len(inv.concepts)} concepts, {len(inv.items)} items into {BUILD.relative_to(ROOT)}")


def robots(site_url: str) -> str:
    return f"User-agent: *\nAllow: /\n\nSitemap: {site_url}sitemap.xml\n"


def post():
    if not PUBLIC.exists():
        raise SystemExit("no built site: run zensical build first")
    n = 0
    for m in MACHINE.rglob("index.md"):
        relp = m.relative_to(MACHINE)
        target = PUBLIC / relp
        if not target.with_name("index.html").exists():
            raise SystemExit(f"Markdown copy without a built page: {relp}")
        shutil.copyfile(m, target)
        n += 1
    shutil.copyfile(MACHINE / "llms.txt", PUBLIC / "llms.txt")
    shutil.copyfile(MACHINE / "llms-full.txt", PUBLIC / "llms-full.txt")
    cfg = tomllib.loads((BUILD / "zensical.toml").read_text(encoding="utf-8"))
    url = cfg["project"]["site_url"]
    preview = "/pr-preview/" in url
    (PUBLIC / "robots.txt").write_text("User-agent: *\nDisallow: /\n" if preview else robots(url), encoding="utf-8")
    (PUBLIC / ".nojekyll").write_text("", encoding="utf-8")
    print(f"post: {n} Markdown copies, llms.txt, llms-full.txt, robots.txt")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--post", action="store_true", help="after zensical build: Markdown copies and llms*.txt")
    ap.add_argument("--all", action="store_true", help="generate, build with the pinned Zensical (via uv), post")
    a = ap.parse_args()
    if a.post:
        post()
        return
    generate()
    if a.all:
        subprocess.run(["uv", "run", "--no-project", "-p", "3.13", "--with", ZENSICAL, "zensical", "build", "-f", str(BUILD / "zensical.toml"), "--clean", "--strict"], check=True)
        post()


if __name__ == "__main__":
    main()
