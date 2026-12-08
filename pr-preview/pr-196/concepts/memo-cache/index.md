# Memo cache (computed table) for BDD operations

> A direct-mapped, lossy hash table of results 'f op g = r' consulted by recursive BDD operations: each key is looked up in one slot only and collisions overwrite, which is safe because forgotten results can be recomputed while unique-table entries cannot be lost.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/memo-cache/

Concept `memo-cache`, type data-structure.

# Memo cache (computed table) for BDD operations

A direct-mapped, lossy hash table of results 'f op g = r' consulted by recursive BDD operations: each key is looked up in one slot only and collisions overwrite, which is safe because forgotten results can be recomputed while unique-table entries cannot be lost.

- **Record**: `memo-cache` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/memo-cache.toml))
- **Type**: data-structure
- **Aliases**: computed table, operation cache, memo cache

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1b/7.1.4/), p. 24 (draft pagination); observed): Hash the key (f, op, g) to a single position p and keep only the most recent memo there, ignoring collisions; adequate in practice when the table is large enough (named by analogy with hardware caches).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc1b-ps-gz) p.24
- **assumption** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1b/7.1.4/), p. 24 (draft pagination); observed): Memos are optional for correctness (a lost memo is recomputed) but needed for efficiency; exponential blowup is avoided as long as answers to subproblems are remembered with high probability.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc1b-ps-gz) p.24

### How it works

- **method** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1b/7.1.4/), p. 26 (draft pagination); observed): During garbage collection all memos mentioning a dead f, g or r are purged; a memo that leads to a dead r resurrects it.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc1b-ps-gz) p.26
- **construction** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1b/7.1.4/), p. 27 (draft pagination); observed): Ternary memos (op, f, g, h, r) fit in two octabytes when there are at most 2^31 distinct node addresses; composition memos store f\[G\] = r with G an identifier for the argument sequence (p.31, exercise 102); when BDDs and ZDDs share nodes the memos must say which kind of fact they record (p.54).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc1b-ps-gz) p.27

## Where it is treated

| How | Section |
|---|---|
| defined | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1b/7.1.4/) |
| defined | v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4f1/7.1.4/) |
| defined | v4a [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4a/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [BDD base (shared BDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/bdd-base/) | (observed) | pf1b p.24 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc1b-ps-gz)) |
| ← required by | [BDD base (shared BDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/bdd-base/) | (observed) | pf1b p.24 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc1b-ps-gz)) |
| ← required by | [Functional composition of BDDs (COMPOSE)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/bdd-functional-composition/) | (observed) | pf1b p.31 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc1b-ps-gz)) |
| ← required by | [Top-down BDD synthesis with memoization (AND(f, g) and its kin)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/bdd-synthesis-recursion/) | (observed) | pf1b p.24 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc1b-ps-gz)) |
| ← required by | [Ternary BDD operations (MUX, ANDAND)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/bdd-ternary-operations/) | (observed) | pf1b p.27 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc1b-ps-gz)) |
| ← required by | [Boolean quantifiers and the Boolean difference on BDDs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/boolean-quantification/) | (observed) | pf1b p.28 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc1b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [pf1b-bdd](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/inventory/pf1b-bdd/) | `research/inventory/pf1b-bdd/` | 9 observation, 4 next, 1 obstruction | 5 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | related | (observed) | code and label 'Data structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/wikidata/) | [`Q1376168`](https://www.wikidata.org/wiki/Q1376168) | broader external class | (observed) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Memoization' is about Q1376168 ('memoization') ([`research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'memoization' (software programming optimization technique), enwiki sitelink Memoization, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/wikipedia/) | [`en:Memoization`](https://en.wikipedia.org/wiki/Memoization) | broader external class | (observed) | article title confirmed to exist by the same query ([`research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Memoization' is an article, not a redirect, with wikibase_item=Q1376168 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
