# prefascicles-8b-9c-12a-14a

> Investigation research/inventory/prefascicles-8b-9c-12a-14a/ of the knuth-fascicles inventory: 9 recorded findings, 3 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/research/inventory/prefascicles-8b-9c-12a-14a/

Investigation `research/inventory/prefascicles-8b-9c-12a-14a/`.

# prefascicles-8b-9c-12a-14a

- **Record**: [`research/inventory/prefascicles-8b-9c-12a-14a/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/prefascicles-8b-9c-12a-14a/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/prefascicles-8b-9c-12a-14a/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-8b-9c-12a-14a/LOG.md)
- **Data files**: 0

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Sections: pf8b [§7.2.2.5 Cliques](https://spin-arb.github.io/knuth-fascicles/works/pf8b/7.2.2.5/), pf9c [§7.2.2.9 Estimating backtrack costs](https://spin-arb.github.io/knuth-fascicles/works/pf9c/7.2.2.9/), pf12a [§7.4 Graph algorithms](https://spin-arb.github.io/knuth-fascicles/works/pf12a/7.4/), pf12a [§7.4.1 Components and traversal](https://spin-arb.github.io/knuth-fascicles/works/pf12a/7.4.1/), pf12a [§7.4.1.1 Union-find algorithms](https://spin-arb.github.io/knuth-fascicles/works/pf12a/7.4.1.1/), pf12a [§7.4.1.2 Depth-first search](https://spin-arb.github.io/knuth-fascicles/works/pf12a/7.4.1.2/), pf14a [§7.5 Graphs and optimization](https://spin-arb.github.io/knuth-fascicles/works/pf14a/7.5/), pf14a [§7.5.1 Bipartite matching](https://spin-arb.github.io/knuth-fascicles/works/pf14a/7.5.1/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/prefascicles-8b-9c-12a-14a/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-8b-9c-12a-14a/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | Knuth's site serves four current pre-fascicles not previously pinned: 8b (7.2.2.5 Cliques, revision -98, 26 Mar 2020), 9c (7.2.2.9 Estimating backtrack costs, revision -88, 31 Oct 2026), 12a (7.4 Graph algorithms, 7.4.1 Components and traversal, 7.4.1.1 Union-find algorithms, 7.4.1.2 Depth-first search; revision -76, 18 Sep 2026), 14a (7.5 Graphs and optimization, 7.5.1 Bipartite matching; revision -88, 18 Sep 2026) | sources/registry.tsv rows fasc8b, fasc9c, fasc12a, fasc14a — Assumes: retrieved 2026-12-04; Knuth revises these files |
| [2](#finding-2) | observation | Knuth's site still serves free full drafts of every section of Volume 4 Fascicles 0-4: pre-fascicles 0a (7), 0b (7.1.1), 0c (7.1.2), 1a (7.1.3), 1b (7.1.4), 2a (7.2.1.1), 2b (7.2.1.2), 3a (7.2.1.3), 3b (7.2.1.4-5), 4a (7.2.1.6), 4b (7.2.1.7), dated 2004-2008 by Last-Modified; the surface treated v4f0-v4f4 as having no free text | sources/registry.tsv rows fasc0a ... fasc4b; title pages read 2026-12-04 — Assumes: these are pre-publication drafts: pages and exercise numbers can differ from the printed fascicles and from Volume 4A; the errata (keyed to the printed fascicles) can test the alignment, as for v1f1 |
| [3](#finding-3) | operation | Pre-fascicle structure reader on pdftotext -raw cropped to the main column (x < 430pt): sections, exercises (rating, recommended mark), answers, algorithms with steps, figures, tables, running-head folios; finds exercise heads the bbox reader drops | [`research/inventory/prefascicles-8b-9c-12a-14a/tools/prefascicle2.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-8b-9c-12a-14a/tools/prefascicle2.py) — Assumes: modern dvips pre-fascicles on A4 with sidenotes right of 430pt |
| [4](#finding-4) | operation | Bold-head locator for compressed dvips pre-fascicles without font-name comments: the text-size bold font is calibrated as the font that sets "Algorithm" at a line start; its runs are Knuth's run-in heads, algorithm names, theorem/lemma/corollary heads and step labels | [`research/inventory/prefascicles-8b-9c-12a-14a/tools/psheads.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-8b-9c-12a-14a/tools/psheads.py) — Assumes: a draft with no algorithm head (pf8b) yields nothing; pass the font code by hand there |
| [5](#finding-5) | counterexample | The pf8a and pf9b exercise sidecars list Knuth's temporary dummy exercise 999 ("[M00] this is a temporary exercise (for dummies)") as an ordinary exercise row (pf8a 216 rows against count 215, pf9b 71 rows against count 70, so the counts appear to exclude it while the rows do not mark it); the new records leave 99 and 999 out of the sidecars and list them as dummies_not_counted | [`inventory/units/pf8a/7.2.2.4.exercises.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf8a/7.2.2.4.exercises.tsv) (ex-999); [`inventory/units/pf9b/7.2.2.8.exercises.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf9b/7.2.2.8.exercises.tsv) (ex-999); pf9c p.15 and pf8b p.2 show the dummy wording — Assumes: assumes a fascicle-inventory repair of pf8a/pf9b (their owner released the claim) |
| [6](#finding-6) | counterexample | The bbox pre-fascicle extractor used for pf8a and pf9b drops exercise heads whose baselines group with neighbouring lines (pf9c: 2, 3, 30, 31, 34 of 29) and the first exercise of some sets; pf8a's 215 and pf9b's 70 exercises may therefore be undercounts | [`research/inventory/prefascicles-8b-9c-12a-14a/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-8b-9c-12a-14a/LOG.md) (attempt 1 vs attempt 3) — Assumes: re-running tools/prefascicle2.py on pf8a/pf9b would settle it |
| [7](#finding-7) | observation | pf12a cites Algorithm 7.4.1.2B (for bicomponents) and pf14a's historical remarks name Theorems 7.5.1H, 7.5.1E and 7.5.1L as labels for classical results, none with a head in these drafts; pf14a's Theorem H head (p.5) is about Algorithm H's result | [`inventory/units/pf12a/7.4.1.2.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf12a/7.4.1.2.toml); [`inventory/units/pf14a/7.5.1.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf14a/7.5.1.toml) — Assumes: how the cited 7.5.1H relates to the p.5 head is unsettled |
| [8](#finding-8) | observation | The pf12a preface names CWEB programs TARJAN-STRONG and TARJAN-STRONG-AND-WEAK as experimental implementations of Algorithms 7.4.1.2T and 7.4.1.2W; pf14a exercise 6 calls Algorithm H "Hopcroft and Karp's", and Knuth's programs page lists HOPCROFT-KARP, which pf14a does not cite | [`inventory/units/pf12a/7.4.1.2.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf12a/7.4.1.2.toml); [`inventory/units/pf14a/7.5.1.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf14a/7.5.1.toml); [programs.html](https://spin-arb.github.io/knuth-fascicles/sources/#src-programs-html) |
| [9](#finding-9) | conjecture | Lead (not verified): concept candidates with defining locations: pi graph (pf8b 7.2.2.5 p.1), path sampling and Chen subset sampling, stratified tree (pf9c 7.2.2.9), union-find (pf12a 7.4.1.1; a union-find concept record exists), depth-first search, strong/weak/biconnected components (pf12a 7.4.1.2), bipartite matching, augmenting path, Hopcroft-Karp algorithm (pf14a 7.5.1) | [`inventory/units/pf8b`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf8b), pf9c, pf12a, pf14a — Assumes: assumes a concept-seed investigation |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/prefascicle2.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-8b-9c-12a-14a/tools/prefascicle2.py)
- [`tools/psheads.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-8b-9c-12a-14a/tools/psheads.py)
- [`tools/records_pf.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-8b-9c-12a-14a/tools/records_pf.py)
