# Self-dual Boolean functions

> Functions with f(NOT x1, ..., NOT xn) = NOT f(x1, ..., xn); a monotone formula is self-dual iff AND and OR can be exchanged in it, and every monotone self-dual function is a composition of medians.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/self-dual-boolean-function/

Concept `self-dual-boolean-function`, type mathematical-object.

# Self-dual Boolean functions

Functions with f(NOT x1, ..., NOT xn) = NOT f(x1, ..., xn); a monotone formula is self-dual iff AND and OR can be exchanged in it, and every monotone self-dual function is a composition of medians.

- **Record**: `self-dual-boolean-function` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/self-dual-boolean-function.toml))
- **Type**: mathematical-object
- **Aliases**: self-dual function, dual of a Boolean function

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0b/7.1.1/), p. 17 (draft pagination); observed): f is self-dual when f(NOT x1, ..., NOT xn) = NOT f(x1, ..., xn) (46); by De Morgan a monotone formula is self-dual iff exchanging AND and OR leaves its value unchanged.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0b-ps-gz) p.17

### Results

- **theorem** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0b/7.1.1/), p. 17 (draft pagination); observed): The median \<xyz\> is the simplest nontrivial monotone self-dual function: among the binary operations of Table 1 only the two projections are both monotone and self-dual; any median-only expression without constants is monotone and self-dual.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0b-ps-gz) p.17
- **formula** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0b/7.1.1/), p. 18 (draft pagination); observed): A self-dual function is 1 in exactly half of the 2^n cases; the last half of its truth table is the first half complemented and reversed (p.25), so there are 2^(2^(n-1)) of them (Table 3: 0, 2, 4, 16, 256, 65536, 4294967296).
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0b-ps-gz) p.18

### Cost and measurements

- **data** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0b/7.1.1/), p. 33 (draft pagination); observed): Monotone self-dual functions (Table 3 'both'): 0, 1, 2, 4, 12, 81, 2646 for n = 0..6; up to permutation (Table 4 'both'): 0, 1, 1, 2, 3, 7, 30.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0b-ps-gz) p.33
- **data** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0b/7.1.1/), p. 33 (draft pagination); observed): Recomputed: self-dual counts and their permutation and complementation classes (Tables 4, 5: 1088 and 83 at n = 5; 6385408 and 109950 at n = 6) by Burnside's lemma with parity union-find; the monotone self-dual 2646 at n = 6 by counting monotone 5-variable f0 with f0 \<= dual(f0).
  Evidence: [`research/inventory/pf0b-boolean-basics/data/burnside-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/data/burnside-output.txt); second reading 2026-12-08: 1088, 83, 6385408, 109950 and 2646 re-read on p.33 and reproduced by Burnside with a signed union-find and by f0 <= dual(f0) ([`research/verify/pf0b-content-second-reader/data/tables-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0b-content-second-reader/data/tables-output.txt))

## Where it is treated

| How | Section |
|---|---|
| defined | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0b/7.1.1/) |
| defined | v4f0 [§7.1.1 Boolean basics (with the opening of Section 7.1)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f0/7.1.1/) |
| defined | v4a [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Monotone Boolean functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/monotone-boolean-function/) | (observed) | pf0b p.17 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0b-ps-gz)) |
| ← required by | [Counting Boolean functions by class (Tables 3-5)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/boolean-function-classification/) | (observed) | pf0b p.33 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0b-ps-gz)) |
| ← proved by | [Theorem P (Post: monotone self-dual functions are median compositions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-1p/) | (observed) | pf0b p.17 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:278`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all4a-pre-ps-gz-278) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/) | p. 555, line -4 of answer 111 | answer | Near the end of answer 111 the justification becomes that f_k is self-dual. | (observed) |
| [`err4f0.textxt:65`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-65) | [v4f0](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f0/) | p. 169, replacement for answer 83 | answer | Answer 83 is replaced by a new construction of an optimum recursive function that is self-dual and monotone, so Theorem P applies to median graphs. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [pf0b-boolean-basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/pf0b-boolean-basics/) | `research/inventory/pf0b-boolean-basics/` | 6 observation, 4 next, 2 operation | 12 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [pf0b-content-second-reader](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/verify/pf0b-content-second-reader/) | `research/verify/pf0b-content-second-reader/` | 3 observation | 5 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | broader external class | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Boolean functions' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/oeis/) | [`A008840`](https://oeis.org/A008840) | related | (observed) | entry name 'Number of monotone self-dual Boolean functions of n variables that are inequivalent under ' read in the OEIS JSON response of 2026-12-06 ([`research/inventory/pf0b-boolean-basics/data/oeis/A008840.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/data/oeis/A008840.json)); terms compared in data/oeis_match-output.txt; match strength is a judgement; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): entry name 'Number of monotone self-dual Boolean functions of n variables that are inequivalent under the symmetric group.' re-read in the OEIS JSON fetched 2026-12-08 (digest in [`research/crosswalk/prefascicle-facets-second-reader/data/pins.sha256`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/pins.sha256)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q942353`](https://www.wikidata.org/wiki/Q942353) | broader external class | (observed) | Wikidata item 'Boolean function' (any mathematical function with Boolean arguments and result), enwiki sitelink en:Boolean_function, fetched from Special:EntityData rev 2547076852 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: self-dual functions are a class of Boolean functions; no item for self-dual Boolean functions was found; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q942353 label 'Boolean function' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf0b p.33 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Boolean_function`](https://en.wikipedia.org/wiki/Boolean_function) | broader external class | (observed) | enwiki sitelink of Wikidata Q942353 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: self-dual functions are a class of Boolean functions; no item for self-dual Boolean functions was found; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Boolean_function re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf0b p.33 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/oeis/) | [`A001206`](https://oeis.org/A001206) | related | (observed) | entry name 'Number of self-dual monotone Boolean functions of n variables.' (offset 0,3) read in the OEIS JSON fetched 2026-12-08T05:18:04Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/oeis-ids-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/oeis-ids-20261208.json)); terms compared mechanically by tools/oeis_compare.py (data/oeis-compare-output.txt): the record's Table 3 'both' counts of monotone self-dual functions, n = 0..6 (pf0b p.33), are A001206(0..6), 'Number of self-dual monotone Boolean functions of n variables'; counts a subclass of the concept; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): entry A001206 re-fetched 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/oeis/A001206.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/oeis/A001206.json), digest in data/pins.sha256) and its terms compared with the record's values by this reader's tools/check.py (data/check-a.tsv); pages read: pf0b p.33 (data/probe.txt); match judged agree (agree: this reader's fetch and own comparison match the terms printed in pf0b p.33 (Tables 3-5)); match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/oeis/) | [`A001146`](https://oeis.org/A001146) | related | (observed) | entry name 'a(n) = 2^(2^n).' (offset 0,1) read in the OEIS JSON fetched 2026-12-08T05:18:04Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/oeis-ids-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/oeis-ids-20261208.json)); terms compared mechanically by tools/oeis_compare.py (data/oeis-compare-output.txt): the record's count 2^(2^(n-1)) of self-dual functions of n variables (Table 3, n = 1..6: 2, 4, 16, 256, 65536, 4294967296; pf0b p.18) is A001146(n-1) = 2^(2^(n-1)); index shift by one (the record's n = 0 value 0 has no counterpart); counts instances of the concept; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): entry A001146 re-fetched 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/oeis/A001146.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/oeis/A001146.json), digest in data/pins.sha256) and its terms compared with the record's values by this reader's tools/check.py (data/check-a.tsv); pages read: pf0b p.33 (data/probe.txt); match judged agree (agree: this reader's fetch and own comparison match the terms printed in pf0b p.33 (Tables 3-5)); match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
