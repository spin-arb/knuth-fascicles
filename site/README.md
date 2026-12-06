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
python3 site/tests/exposure.test.py  # every canonical record reaches its page, search index and exports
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
| `kfsite/load.py` investigations | `research/<root>/<slug>/` logs, `findings.tsv` and `tools/`, read as working records (never as canonical records) |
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

Exercise pages carry, where a unit has an exercise-semantics sidecar, what each exercise asks and
what its answer establishes (`…/exercises/#ex-12-about`), with typed links to concepts and items,
credits and errata; concept pages list the exercises linked to them and the structured errata rows
that name them; the errata page carries every row with its summary under a permalink
(`errata/#err4f2-textxt-114`). Codes labelled in a pinned vocabulary (`inventory/vocabularies/`)
show their label. `research/` shows each investigation directory (`research/<root>/<slug>/`) as
independent research, apart from Knuth's text and the canonical records: its findings as recorded
(`#finding-3`), its tools, and the concepts and sections whose records cite it by path; concept
pages link back under **Research**, and findings are searchable. `exposure.test.py` reads the records directly and fails if any unit, item,
exercise, semantics row, errata row, concept relation, vocabulary label, investigation, finding or
tool is missing from its page,
or any record from the locator index and JSON export; extend it when the generator learns to show a
new record kind.

Rules the generator keeps: no invented content (a missing value shows as unknown, an unresolved
reference as "no record yet"); standing travels with every assertion; draft pagination is labelled;
a shared section number is offered as navigation, never as a correspondence; no copyrighted text
(locators, labels and our own summaries only; errata shown by head); stable URLs
(`works/<work>/<section>/#alg-X`, `…/exercises/#ex-12`, `concepts/<id>/`) and no redirects.

Directions not yet built, for later contributions: richer section-level edition comparison once
printed-fascicle units exist; errata overlays on item anchors once the errata's printed works have
section records (rows now show on the errata page, section pages and the concepts they name);
labels for ACM CCS and other schemes once their vocabularies are pinned in `inventory/vocabularies/`;
typesetting of investigation findings, which are shown as plain text; per-page social cards; whole-formula typesetting of concept
statements, which would need a notation convention in the records (`inventory/README.md`, Content)
rather than more inference in `kfsite/mathtext.py`.
