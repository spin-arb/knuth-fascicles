# 2^m-way multiplexer M_m

> M_m(x1..xm, x(m+1)..xn) = x_{m+1+(x1..xm)_2}, n = m + 2^m: tiny BDD (2^(m+1) + 1 nodes) when the address bits come first, nearly worst-possible (2^(n-m+1) - 1) when they come last, the standard example of order sensitivity.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/multiplexer-function/

Concept `multiplexer-function`, type mathematical-object.

# 2^m-way multiplexer M_m

M_m(x1..xm, x(m+1)..xn) = x_{m+1+(x1..xm)_2}, n = m + 2^m: tiny BDD (2^(m+1) + 1 nodes) when the address bits come first, nearly worst-possible (2^(n-m+1) - 1) when they come last, the standard example of order sensitivity.

- **Record**: `multiplexer-function` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/multiplexer-function.toml))
- **Type**: mathematical-object
- **Aliases**: M_m, multiplexer, storage access function

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf1b/7.1.4/), p. 12 (draft pagination); observed): M_m(x1..xm; x(m+1)..xn) = x_{m+1+(x1...xm)_2} with n = m + 2^m (eq. (30); Eq. 7.1.2-(31)).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc1b-ps-gz) p.12

### Results

- **formula** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf1b/7.1.4/), p. 12 (draft pagination); observed): Address bits first: 2^(k-1) branch nodes on xk for 1 \<= k \<= m (a complete binary tree), then one node for each data variable: B(M_m) = 1 + 2 + ... + 2^(m-1) + 2^m + 2 = 2^(m+1) + 1 \< 2n.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc1b-ps-gz) p.12; recomputed by [`research/inventory/pf1b-bdd/tools/verify_numbers.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/tools/verify_numbers.py) (line 'B(M_3)')
- **formula** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf1b/7.1.4/), p. 33 (draft pagination); observed): Address bits last: M3(x9, x10, x11, x1..x8) has truth table (78) and B = 511, the worst case U_11; in general B jumps from 2n - 2m + 1 to 2^(n-m+1) - 1. Thus Bmin(M_m) ~ 2n and Bmax(M_m) ~ 2^n/n (p.37).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc1b-ps-gz) p.33; recomputed by [`research/inventory/pf1b-bdd/tools/verify_numbers.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/tools/verify_numbers.py) (line 'M3 with perverse order has truth table (78)')

## Where it is treated

| How | Section |
|---|---|
| defined | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf1b/7.1.4/) |
| defined | v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4f1/7.1.4/) |
| defined | v4a [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4a/7.1.4/) |
| occurs | pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf0c/7.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → exemplifies | [Theorem U (worst-case BDD size)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/theorem-7-1-4u/) | (observed) | pf1b p.33 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc1b-ps-gz)) |
| ← approached by | [n-to-2^n binary decoder (all minterms)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/binary-decoder/) | (observed) | pf0c p.13 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc0c-ps-gz)) |
| ← has variant | [Hidden weighted bit function h_n](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/hidden-weighted-bit-function/) | (observed) | pf1b p.33 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc1b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [pf1b-bdd](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/research/inventory/pf1b-bdd/) | `research/inventory/pf1b-bdd/` | 9 observation, 4 next, 1 obstruction | 5 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | related | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/msc2020/) | [`94C11`](https://zbmath.org/classification/?q=cc%3A94C11) Switching theory, applications of Boolean algebras to circuits and networks | related | (observed) | code and label 'Switching theory, applications of Boolean algebras to circuits and networks' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/wikidata/) | [`Q189434`](https://www.wikidata.org/wiki/Q189434) | related | (observed) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Multiplexer' is about Q189434 ('multiplexer') ([`research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'multiplexer' (electronic circuit that selects one of its several input signals and forwards it into a single output line), enwiki sitelink Multiplexer, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/wikipedia/) | [`en:Multiplexer`](https://en.wikipedia.org/wiki/Multiplexer) | related | (observed) | article title confirmed to exist by the same query ([`research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Multiplexer' is an article, not a redirect, with wikibase_item=Q189434 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
