# The reference site

Generates <https://spin-arb.github.io/knuth-fascicles/> from the canonical records. Nothing in this
directory holds inventory content: every page, index, export and machine-readable copy is derived
at build time from `inventory/` (units, exercise sidecars, concepts, errata rows),
`sources/registry.tsv`, `frontier/surface.tsv` (titles and declared coverage) and the
investigations' alignment tables (`research/*/*/data/errata-*.tsv`, shown as provisional
evidence). A merged record appears on the site at the next deployment.

```sh
python3 site/build.py --all          # generate, build with the pinned Zensical (uv), post-process
node site/tests/find.test.mjs        # representative locator queries against the index
python3 site/tests/check_site.py     # links, anchors, descriptions, llms.txt, sitemap, exports, content statements
uv run --no-project -p 3.13 --with playwright==1.56.0 python site/tests/look.py   # rendered pages
```

`look.py` serves the build under `/knuth-fascicles/`, screenshots representative pages at desktop
and phone width in both themes into `site/_build/shots/`, and fails on console errors, failed
same-origin requests, phone overflow, unrendered maths, a formula KaTeX cannot parse (every
concept statement's notation is parsed once by the pages' own KaTeX) or an empty search. Set `KF_CHROMIUM` to
use a preinstalled Chromium. `site/_build/` is generated and ignored.

| path | what |
|---|---|
| `build.py` | driver: pages, data and generated config into `_build/`; `--post` adds Markdown copies, `llms.txt`, `llms-full.txt`, `robots.txt` |
| `kfsite/load.py` | reads the records (including trailing TOML comments, where records keep the basis of an assertion) |
| `kfsite/pages.py` | every page; the three layers (Knuth's text, concepts, classifications) stay separate |
| `kfsite/refs.py` | resolving cross-references by section number to every inventoried edition |
| `kfsite/mathtext.py` | typesets the plain notation of concept content statements (`x_{l-1}`, `2^(2^d)`, `mu_k`, `<=`) for the HTML without changing what it says; the Markdown copies and JSON keep the record's text |
| `kfsite/emit.py` | one content model rendered as site HTML-in-Markdown and as clean Markdown |
| `kfsite/machine.py` | locator index, `inventory.json`, `concepts.jsonld` (SKOS, mappings reified with standing), `llms.txt` |
| `assets/` | stylesheet, scripts (`find-core.js` is the locator parser and ranking, shared with the Node test), icons, social card |
| `overrides/main.html` | link-preview metadata, the controls' sans face, the page's work-family class |
| `design/` | cover-colour evidence behind the palette; the social card's source |

Concept pages show the records' `content` statements under **Content**, grouped by what they
answer (what it is; how it works; results; cost and measurements; examples; limitations; history),
each with a permalink (`concepts/<id>/#cost-2`, numbered within its kind), its page locator
resolved to the section whose recorded pages contain it, its standing and its evidence. The
statements are searchable on `find/` (as their own results, and their words find the concept),
carried verbatim in the per-page Markdown and `llms-full.txt`, as `kf:statement` in
`data/concepts.jsonld` and as `content` in `data/inventory.json`.

Rules the generator keeps: no invented content (a missing value shows as unknown, an unresolved
reference as "no record yet"); standing travels with every assertion; draft pagination is labelled;
a shared section number is offered as navigation, never as a correspondence; no copyrighted text
(locators, labels and our own summaries only; errata shown by head); stable URLs
(`works/<work>/<section>/#alg-X`, `…/exercises/#ex-12`, `concepts/<id>/`) and no redirects.

Directions not yet built, for later contributions: richer section-level edition comparison once
printed-fascicle units exist; errata overlays per item once `inventory/errata/` rows exist (the
section pages already render them); labels for MSC2020 and ACM CCS codes once a vocabulary is
pinned in `inventory/vocabularies/`; per-page social cards; whole-formula typesetting of concept
statements, which would need a notation convention in the records (`inventory/README.md`, Content)
rather than more inference in `kfsite/mathtext.py`.
