# Bottom-up BDD evaluation over a distributive algebra (fully elaborated truth table)

> Knuth's 'sweeping generalization': any algebra with two associative operators o and * where * distributes over o assigns a value to the fully elaborated truth table of f, and that value is computed bottom-up on the BDD; counting (+, x), maximum weight (max, +) and reliability are instances.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/bdd-semiring-evaluation/

Concept `bdd-semiring-evaluation`, type technique.

# Bottom-up BDD evaluation over a distributive algebra (fully elaborated truth table)

Knuth's 'sweeping generalization': any algebra with two associative operators o and * where * distributes over o assigns a value to the fully elaborated truth table of f, and that value is computed bottom-up on the BDD; counting (+, x), maximum weight (max, +) and reliability are instances.

- **Record**: `bdd-semiring-evaluation` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/bdd-semiring-evaluation.toml))
- **Type**: technique
- **Aliases**: sweeping generalization, fully elaborated truth table, semiring evaluation on a BDD

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/7.1.4/), p. 10 (draft pagination); observed): Fully elaborated truth table: the o-combination over all 2^n inputs of the \*-product of literals (x-bar j or xj by input bit) and the value (bottom or top); for truth table 0010 it is (x1' \* x2' \* bot) o (x1' \* x2 \* bot) o (x1 \* x2' \* top) o (x1 \* x2 \* bot) (eq. (23), primes for the overbars read on the page image).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc1b-ps-gz) p.10
- **assumption** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/7.1.4/), p. 10 (draft pagination); observed): Two associative binary operators o and \* with both distributive laws alpha \* (beta o gamma) = (alpha \* beta) o (alpha \* gamma) and (beta o gamma) \* alpha = (beta \* alpha) o (gamma \* alpha) (eq. (22)).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc1b-ps-gz) p.10

### How it works

- **method** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/7.1.4/), p. 10 (draft pagination); observed): Elaborate the sinks as themselves; elaborate a node branching on xv from its children's elaborations, inserting (x-bar j o xj) factors for every variable skipped by an arc; expanding by (22) reproduces the 2^n-term elaboration (eq. (24); exercise 31 gives the general procedure).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc1b-ps-gz) p.10

### Results

- **theorem** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/7.1.4/), p. 11 (draft pagination); observed): Algorithm C is the instance o = +, \* = x, bottom = 0, top = 1, both literals = 1. Algorithm B is o = max, \* = +, bottom = minus infinity, top = 0, x-bar j = 0, xj = wj; then the elaboration equals max{w1x1 + ... + wnxn : f(x) = 1} (eq. (25)).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc1b-ps-gz) p.11

## Where it is treated

| How | Section |
|---|---|
| defined | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/7.1.4/) |
| defined | v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4f1/7.1.4/) |
| defined | v4a [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4a/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Binary decision diagram (BDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/binary-decision-diagram/) | (observed) | pf1b p.10 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc1b-ps-gz)) |
| → generalises | [Algorithm C (Count solutions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/algorithm-7-1-4c/) | (observed) | pf1b p.11 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc1b-ps-gz)) |
| → generalises | [Algorithm B (Solutions of maximum weight)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/algorithm-7-1-4b/) | (observed) | pf1b p.11 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc1b-ps-gz)) |
| ← specialised by | [Algorithm B (Solutions of maximum weight)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/algorithm-7-1-4b/) | (observed) | pf1b p.11 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc1b-ps-gz)) |
| ← specialised by | [Algorithm C (Count solutions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/algorithm-7-1-4c/) | (observed) | pf1b p.11 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc1b-ps-gz)) |
| ← specialised by | [Reliability polynomial (multilinear representation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/reliability-polynomial/) | (observed) | pf1b p.11 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc1b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [pf1b-bdd](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/inventory/pf1b-bdd/) | `research/inventory/pf1b-bdd/` | 9 observation, 4 next, 1 obstruction | 5 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | related | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/msc2020/) | [`16Y60`](https://zbmath.org/classification/?q=cc%3A16Y60) Semirings | related | (observed) | code and label 'Semirings' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/wikidata/) | [`Q1333055`](https://www.wikidata.org/wiki/Q1333055) | related | (observed) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Semiring' is about Q1333055 ('semiring') ([`research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'semiring' (algebraic structure similar to a ring, but not necessarily with additive inverses), enwiki sitelink Semiring, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/wikipedia/) | [`en:Semiring`](https://en.wikipedia.org/wiki/Semiring) | related | (observed) | article title confirmed to exist by the same query ([`research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Semiring' is an article, not a redirect, with wikibase_item=Q1333055 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
