# Krom clauses and Krom functions (2CNF)

> A Krom clause is an OR of exactly two literals; a function is a conjunction of Krom clauses iff its true points are closed under bitwise median, so median sets and 2SAT solution sets coincide.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/krom-function/

Concept `krom-function`, type mathematical-object.

# Krom clauses and Krom functions (2CNF)

A Krom clause is an OR of exactly two literals; a function is a conjunction of Krom clauses iff its true points are closed under bitwise median, so median sets and 2SAT solution sets coincide.

- **Record**: `krom-function` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/krom-function.toml))
- **Type**: mathematical-object
- **Aliases**: Krom clause, 2CNF, 2SAT instance, median set

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf0b/7.1.1/), p. 11 (draft pagination); observed): A Krom clause is an OR of exactly two literals (x OR x = x allowed); conjunctions of Krom clauses are the 2SAT problem, decidable in linear time.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc0b-ps-gz) p.11
- **definition** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf0b/7.1.1/), p. 26 (draft pagination); observed): A median set is reduced if for each coordinate k it has two vectors that differ only in coordinate k; median labels are reduced median sets, and every reduced median set is the label set of a median graph (adjacency = all-but-one equality).
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc0b-ps-gz) p.26

### Results

- **theorem** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf0b/7.1.1/), p. 26 (draft pagination); observed): Theorem S (Schaefer 1978): f is a conjunction of Krom clauses iff f(x) = f(y) = f(z) = 1 implies f(\<x1y1z1\>, ..., \<xnynzn\>) = 1 (68). Hence median sets (sets of vectors closed under componentwise median) are exactly the solution sets of 2CNF formulas.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc0b-ps-gz) p.26

### Cost and measurements

- **data** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf0b/7.1.1/), p. 33 (draft pagination); observed): Table 3 counts Krom functions: 2, 4, 16, 166, 4170, 224716, 24445368 for n = 0..6; Table 4 up to permutation: 2, 4, 12, 48, 308, 3028, 49490.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc0b-ps-gz) p.33
- **data** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf0b/7.1.1/), p. 33 (draft pagination); observed): Recomputed exhaustively from the median-closure test for n \<= 5 (all 2^32 functions at n = 5): 224716 functions in 3028 permutation classes, as printed; for n \<= 3 the median-closed sets coincide with the sets definable by conjunctions of clauses of at most two literals.
  Evidence: [`research/inventory/pf0b-boolean-basics/data/tables_small-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/data/tables_small-output.txt), data/boolcount-n5-output.txt, data/burnside-output.txt; second reading 2026-12-08: 224716 and 3028 re-read on p.33 and reproduced by top-variable splitting (not by testing all 2^32 functions); 2CNF-definable = median-closed for n <= 3 reproduced ([`research/verify/pf0b-content-second-reader/data/tables-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0b-content-second-reader/data/tables-output.txt), extras-output.txt)

## Where it is treated

| How | Section |
|---|---|
| defined | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf0b/7.1.1/) |
| defined | v4f0 [§7.1.1 Boolean basics (with the opening of Section 7.1)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f0/7.1.1/) |
| defined | v4a [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4a/7.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Theorem S (Schaefer: 2CNF functions are median-closed)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/theorem-7-1-1s/) | (observed) | pf0b p.26 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc0b-ps-gz)) |
| → specialises | [Disjunctive and conjunctive normal forms](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/boolean-normal-forms/) | (observed) | pf0b p.11 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc0b-ps-gz)) |
| → applied-to | [2SAT](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/two-sat/) | (observed) | pf0b p.11 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc0b-ps-gz)) |
| ← required by | [Counting Boolean functions by class (Tables 3-5)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/boolean-function-classification/) | (observed) | pf0b p.33 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc0b-ps-gz)) |
| ← proved by | [Theorem S (Schaefer: 2CNF functions are median-closed)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/theorem-7-1-1s/) | (observed) | pf0b p.26 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc0b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [oeis-named-sequences](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/crosswalk/oeis-named-sequences/) | `research/crosswalk/oeis-named-sequences/` | 5 gap, 1 observation, 1 lead | 4 |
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
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/msc2020/) | [`03B05`](https://zbmath.org/classification/?q=cc%3A03B05) Classical propositional logic | related | (observed) | code and label 'Classical propositional logic' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Classical propositional logic' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | broader external class | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Boolean functions' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/oeis/) | [`A109457`](https://oeis.org/A109457) | close match | (observed) | entry name 'Number of Krom functions on n variables (or 2SAT instances): conjunctions of clauses wi...'; quoted terms compared with the entry data in [`research/crosswalk/oeis-named-sequences/data/oeis/s-krom.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/oeis-named-sequences/data/oeis/s-krom.json) (oeis.org JSON, sha256 63fe27403db8…, 2026-12-07): entry counts Krom functions on n variables, n = 0..6 as in the record (pf0b p.33 Table 3); entry cites TAOCP 7.1.1; concept is the function class, entry its count; match strength is a classification judgement |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/oeis/) | [`A109458`](https://oeis.org/A109458) | related | (observed) | entry name 'Number of inequivalent Krom functions on n variables (or 2SAT instances) under permutat...'; quoted terms compared with the entry data in [`research/crosswalk/oeis-named-sequences/data/oeis/s-krom-perm.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/oeis-named-sequences/data/oeis/s-krom-perm.json) (oeis.org JSON, sha256 4cba7234bdf8…, 2026-12-07): entry counts Krom functions up to permutation of variables (pf0b p.33 Table 4); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/wikidata/) | [`Q4596967`](https://www.wikidata.org/wiki/Q4596967) | related | (observed) | Wikidata item '2-satisfiability' (theoretical computer science problem), enwiki sitelink en:2-satisfiability, fetched from Special:EntityData rev 2565954515 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: the record names 2SAT; Krom functions are the functions 2-satisfiability instances define; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q4596967 label '2-satisfiability' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf0b p.14 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/wikipedia/) | [`en:2-satisfiability`](https://en.wikipedia.org/wiki/2-satisfiability) | related | (observed) | enwiki sitelink of Wikidata Q4596967 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: the record names 2SAT; Krom functions are the functions 2-satisfiability instances define; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:2-satisfiability re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf0b p.14 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
