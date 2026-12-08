# Theorem S (Schaefer: 2CNF functions are median-closed)

> A Boolean function is a conjunction of Krom clauses iff its true points are closed under componentwise median.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/theorem-7-1-1s/

Concept `theorem-7-1-1s`, type theorem.

# Theorem S (Schaefer: 2CNF functions are median-closed)

A Boolean function is a conjunction of Krom clauses iff its true points are closed under componentwise median.

- **Record**: `theorem-7-1-1s` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-1-1s.toml))
- **Type**: theorem
- **Aliases**: Schaefer's characterisation of 2SAT

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf0b/7.1.1/), p. 26 (draft pagination); observed): f is a conjunction of Krom clauses iff f(x) = f(y) = f(z) = 1 implies f(\<x1y1z1\>, ..., \<xnynzn\>) = 1 (68).
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc0b-ps-gz) p.26
- **proof** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf0b/7.1.1/), p. 26 (draft pagination); observed): Necessity by checking a clause x1 OR x2 at sorted x1 \<= y1 \<= z1; sufficiency: a prime clause u1 OR ... OR uk with k \>= 3 has witnesses x(j) true for f with only uj true, and the median of three of them falsifies the clause. Schaefer, STOC 10 (1978), Lemma 3.1B.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc0b-ps-gz) p.26

### Cost and measurements

- **data** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf0b/7.1.1/), p. 26 (draft pagination); observed): Checked: median-closed sets equal 2-clause-definable sets for n \<= 3 and the median-closure counts reproduce Table 3's Krom row for n \<= 5.
  Evidence: [`research/inventory/pf0b-boolean-basics/data/tables_small-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/data/tables_small-output.txt); data/boolcount-n5-output.txt; second reading 2026-12-08: reproduced (2CNF-definable = median-closed for n <= 3; the Krom row for n <= 5 by top-variable splitting; [`research/verify/pf0b-content-second-reader/data/extras-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0b-content-second-reader/data/extras-output.txt), tables-output.txt)

## Where it is treated

| How | Section |
|---|---|
| defined | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf0b/7.1.1/) |
| defined | v4f0 [§7.1.1 Boolean basics (with the opening of Section 7.1)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f0/7.1.1/) |
| defined | `v4a:7.1.1:thm-S` (no unit record yet) |
| defines (unit record) | v4a [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4a/7.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → proves | [Krom clauses and Krom functions (2CNF)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/krom-function/) | (observed) | pf0b p.26 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc0b-ps-gz)) |
| → requires | [Median algebras and the median operation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/median-algebra/) | (observed) | pf0b p.26 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc0b-ps-gz)) |
| ← required by | [Krom clauses and Krom functions (2CNF)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/krom-function/) | (observed) | pf0b p.26 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc0b-ps-gz)) |
| ← required by | [Theorem F (median labels are retracts by comparator-inverter networks)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/theorem-7-1-1f/) | (observed) | pf0b p.28 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc0b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [pf0b-boolean-basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/inventory/pf0b-boolean-basics/) | `research/inventory/pf0b-boolean-basics/` | 6 observation, 4 next, 2 operation | 12 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [pf0b-content-second-reader](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/verify/pf0b-content-second-reader/) | `research/verify/pf0b-content-second-reader/` | 3 observation | 5 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | related | (observed) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Computational aspects of satisfiability' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | broader external class | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Boolean functions' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/wikidata/) | [`Q7430892`](https://www.wikidata.org/wiki/Q7430892) | related | (observed) | Wikidata item 'Schaefer's dichotomy theorem' (theorem about the theory of NP-completeness by Thomas J. Schaefer), enwiki sitelink en:Schaefer's_dichotomy_theorem, fetched from Special:EntityData rev 2217366491 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: the record attributes the characterisation to Schaefer; the item is Schaefer's dichotomy theorem, which builds on it; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q7430892 label 'Schaefer's dichotomy theorem' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf0b p.26, pf0b p.83 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/wikipedia/) | [`en:Schaefer's_dichotomy_theorem`](https://en.wikipedia.org/wiki/Schaefer's_dichotomy_theorem) | related | (observed) | enwiki sitelink of Wikidata Q7430892 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: the record attributes the characterisation to Schaefer; the item is Schaefer's dichotomy theorem, which builds on it; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Schaefer's_dichotomy_theorem re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf0b p.26, pf0b p.83 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
