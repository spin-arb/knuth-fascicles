# facetless-placements-second-reader: log

> Investigation research/verify/facetless-placements-second-reader/ of the knuth-fascicles inventory: 3 recorded findings, 4 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/research/verify/facetless-placements-second-reader/

Investigation `research/verify/facetless-placements-second-reader/`.

# facetless-placements-second-reader: log

- **Record**: [`research/verify/facetless-placements-second-reader/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/verify/facetless-placements-second-reader/)
- **Programme**: `reproduce-and-verify`
- **Log**: [`research/verify/facetless-placements-second-reader/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/facetless-placements-second-reader/LOG.md)
- **Data files**: 4

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Concepts: [Cycle cover](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/concepts/cycle-cover/), [Dancing cells](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/concepts/dancing-cells/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/verify/facetless-placements-second-reader/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/facetless-placements-second-reader/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | All 115 facets placed on the 22 formerly facet-less concepts (#88) name codes that exist in the pinned MSC2020 and ACM CCS 2012 files and in Wikidata (re-fetched through Special:EntityData), with the labels, CCS paths and enwiki sitelinks their evidence quotes | [`research/verify/facetless-placements-second-reader/data/check-a.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/facetless-placements-second-reader/data/check-a.tsv); data/wikidata-entitydata-2026-12-07.json — Assumes: authority files equal the pinned digests; Wikidata as of 2026-12-07T22:16Z |
| [2](#finding-2) | observation | Wikidata Q17090992 and enwiki 'Vertex cycle cover' define a cycle cover whose cycles may share vertices (vertex-disjoint is a named special case); pf8a 7.2.2.4 p.37 defines Knuth's cycle cover as cycles in which every vertex appears exactly once, so the item is broader than the concept (broadMatch, not exactMatch) | [`research/verify/facetless-placements-second-reader/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/facetless-placements-second-reader/data/verdicts.tsv); LOG.md reading; sources/registry.tsv fasc8a.ps.gz — Assumes: enwiki revision 1336677582 |
| [3](#finding-3) | observation | The facetless-first-placements README, LOG and delta misstate the per-scheme facet counts (MSC2020 46, ACM CCS 21, Wikidata 26, Wikipedia 20); the written facets and proposals.tsv have 45, 20, 27, 21 (total 115 correct) | [`research/verify/facetless-placements-second-reader/data/facets.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/facetless-placements-second-reader/data/facets.tsv); [`research/crosswalk/facetless-first-placements/data/proposals.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/proposals.tsv) |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/facetless-placements-second-reader/tools/check.py)
- [`tools/extract.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/facetless-placements-second-reader/tools/extract.py)
- [`tools/fetch_wikidata.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/facetless-placements-second-reader/tools/fetch_wikidata.py)
- [`tools/verdicts.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/facetless-placements-second-reader/tools/verdicts.py)
