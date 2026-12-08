# wikidata-7-2-1-second-reader: second reading of the #89 Wikidata facets

> Investigation research/verify/wikidata-7-2-1-second-reader/ of the knuth-fascicles inventory: 3 recorded findings, 1 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/research/verify/wikidata-7-2-1-second-reader/

Investigation `research/verify/wikidata-7-2-1-second-reader/`.

# wikidata-7-2-1-second-reader: second reading of the #89 Wikidata facets

- **Record**: [`research/verify/wikidata-7-2-1-second-reader/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/verify/wikidata-7-2-1-second-reader/)
- **Programme**: `reproduce-and-verify`
- **Log**: [`research/verify/wikidata-7-2-1-second-reader/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/wikidata-7-2-1-second-reader/README.md)
- **Data files**: 53

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/verify/wikidata-7-2-1-second-reader/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/wikidata-7-2-1-second-reader/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | All 44 Wikidata placements of #89 (40 Section 7.2.1 concepts) re-fetched by EntityData agree with their facet evidence on QID, English label, description and enwiki sitelink; none is a redirect | [`research/verify/wikidata-7-2-1-second-reader/data/mechanical.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/wikidata-7-2-1-second-reader/data/mechanical.tsv); data/entities/ — Assumes: items as of 2026-12-07T22:14Z |
| [2](#finding-2) | observation | A second reader's judgement of the 44 match strengths: 37 agree, 7 defensible with a note (2v topological sorting broadMatch reads as a topic not a class; multiset-combination's item Q2985052 is arguably narrower), 0 disagree | [`research/verify/wikidata-7-2-1-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/wikidata-7-2-1-second-reader/data/judgements.tsv); README.md — Assumes: match strengths remain provisional classification judgements |
| [3](#finding-3) | observation | Wikidata rate-limits (HTTP 429) this environment's traffic heavily when several peers query at once; EntityData and wbsearchentities both refused bursts, and 13 of 34 single searches failed after three tries with 20 s backoff | [`research/verify/wikidata-7-2-1-second-reader/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/wikidata-7-2-1-second-reader/README.md) (Secondary) — Assumes: shared egress with concurrent peers on 2026-12-07 22:09-22:34Z |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/fetch.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/wikidata-7-2-1-second-reader/tools/fetch.py)
