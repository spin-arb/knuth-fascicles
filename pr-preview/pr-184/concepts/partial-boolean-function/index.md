# Partial Boolean function (don't-cares)

> A truth table with asterisks where the output does not matter; its cost is the least cost over all completions. For n = 4 the full table of costs by number of don't-cares (Table 3) shows large but bounded savings.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/concepts/partial-boolean-function/

Concept `partial-boolean-function`, type mathematical-object.

# Partial Boolean function (don't-cares)

A truth table with asterisks where the output does not matter; its cost is the least cost over all completions. For n = 4 the full table of costs by number of don't-cares (Table 3) shows large but bounded savings.

- **Record**: `partial-boolean-function` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/partial-boolean-function.toml))
- **Type**: mathematical-object
- **Aliases**: don't-care, incompletely specified function

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf0c/) [§7.1.2, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf0c/7.1.2/exercises/), p. 33 (draft pagination); observed): Sholomov (1969): a random partial function with 2^n c cares has cost about 2^n c/n: almost all exceed it (exercise 62) and all are at most (2^n c/n)(1 + O(n^-1 log n)) (exercise 63, using Nechiporuk's covering lemma, with Stein's random bound). So 30% don't-cares save only about 30%.
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc0c-ps-gz) p.33; answers 62-63 p.49

### Cost and measurements

- **data** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf0c/7.1.2/), p. 18 (draft pagination); observed): Table 3: numbers of 4-variable truth tables with d don't-cares and cost c, d = 0..16, c = 0..7; e.g. d = 3 has C(16,3) 2^13 = 4587520 tables, 69% of cost \<= 4 against 21% without don't-cares; every table with \>= 14 don't-cares costs 0 (a constant or a variable or its complement, exercise 56).
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc0c-ps-gz) p.18-19; all 17 rows recomputed by [`research/inventory/pf0c-boolean-evaluation/tools/table3.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/table3.c) from the exact costs (equal entry for entry)

### Examples

- **example** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf0c/7.1.2/), p. 18 (draft pagination); observed): Seven-segment display restricted to decimal inputs (44): separate costs fall from 37 to 21 and one 13-step chain (45) computes all seven (the digits shown for inputs 10-15 are those of answer 57, whose last line the Fascicle 0 errata replace).
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc0c-ps-gz) p.18; answer 57 p.48 truth tables of x5..x17 recomputed by [`research/inventory/pf0c-boolean-evaluation/tools/checks_text.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/checks_text.py); sources/knuth/errata/err4f0.textxt line 828 (4f0.191, 09.08.17)

## Where it is treated

| How | Section |
|---|---|
| defined | pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf0c/7.1.2/) |
| defined | v4f0 [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/v4f0/7.1.2/) |
| defined | v4a [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/v4a/7.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Boolean chain (straight-line Boolean computation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/concepts/boolean-chain/) | (observed) | pf0c p.17 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc0c-ps-gz)) |
| ← exemplified by | [Tic-tac-toe as a Boolean chain](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/concepts/tic-tac-toe-boolean-player/) | (observed) | pf0c p.19 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc0c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf0c-boolean-evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/research/inventory/pf0c-boolean-evaluation/) | `research/inventory/pf0c-boolean-evaluation/` | 5 observation, 3 next, 1 finding, 1 disagreement | 14 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | related | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0c ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc0c-ps-gz), sha256 413e1f3b…) p.18: truth tables with asterisks for inputs that never arise; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0c-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/classifications/msc2020/) | [`94C11`](https://zbmath.org/classification/?q=cc%3A94C11) Switching theory, applications of Boolean algebras to circuits and networks | related | (observed) | code and label 'Switching theory, applications of Boolean algebras to circuits and networks' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0c ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc0c-ps-gz), sha256 413e1f3b…) p.18: 'a quaint term that could only have been invented by an electrical engineer'; seven-segment logic with don't-cares; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0c-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/classifications/wikidata/) | [`Q849185`](https://www.wikidata.org/wiki/Q849185) | close match | (observed) | item Q849185 labelled don't-care term (enwiki 'Don't-care term'; [`research/inventory/pf0c-boolean-evaluation/data/wikidata-enwiki-titles-2026-12-06.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/data/wikidata-enwiki-titles-2026-12-06.json)) in the saved Wikidata Query Service answer; basis read on pf0c ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc0c-ps-gz), sha256 413e1f3b…) p.18: 'Asterisks in truth tables are generally known as don't-cares'; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0c-facets-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/classifications/wikipedia/) | [`en:Don't-care_term`](https://en.wikipedia.org/wiki/Don't-care_term) | close match | (observed) | article title is the enwiki sitelink of Q849185 ([`research/inventory/pf0c-boolean-evaluation/data/wikidata-enwiki-titles-2026-12-06.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/data/wikidata-enwiki-titles-2026-12-06.json)); basis read on pf0c ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc0c-ps-gz), sha256 413e1f3b…) p.18: 'Asterisks in truth tables are generally known as don't-cares'; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0c-facets-second-reader)) |
