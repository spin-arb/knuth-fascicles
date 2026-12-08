# Monotone Boolean functions

> Boolean functions nondecreasing in every variable; along each Christmas-tree row such a function is a step function, so it is determined by one threshold per row, which Hansel's algorithm finds with at most two evaluations per row and which bounds their number by 3^{M_n}.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/monotone-boolean-function/

Concept `monotone-boolean-function`, type mathematical-object.

# Monotone Boolean functions

Boolean functions nondecreasing in every variable; along each Christmas-tree row such a function is a step function, so it is determined by one threshold per row, which Hansel's algorithm finds with at most two evaluations per row and which bounds their number by 3^{M_n}.

- **Record**: `monotone-boolean-function` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/monotone-boolean-function.toml))
- **Type**: mathematical-object
- **Aliases**: nondecreasing Boolean functions

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0b/7.1.1/), p. 9 (draft pagination); observed): Section 7.1.1: f(x) \<= f(y) whenever x \<= y bitwise; equivalently constant or expressible with AND and OR only (exercise 21); prime implicants then have no complemented literals (Theorem Q).
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0b-ps-gz) p.9

### Results

- **theorem** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf4a/7.2.1.6/), p. 20 (draft pagination); observed): On any chain sigma1 \<= ... \<= sigma_s of the Christmas tree pattern, 0 \<= f(sigma1) \<= ... \<= f(sigma_s) \<= 1, so each row m has a threshold t(m) with f(sigma) = 1 iff nu(sigma) \>= t(r(sigma)), r(sigma) the row of sigma.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc4a-ps-gz) p.20; eqs. (40), (43)
- **theorem** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf4a/) [§7.2.1.6, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf4a/7.2.1.6/exercises/), p. 40 (draft pagination); observed): Exercise 83 (G. Hansel): there are at most 3^{M_n} monotone Boolean functions of n variables, since step H4 has at most three outcomes per row (two for rows of size 1); the exact counts are the Dedekind numbers (answer 83 cites exercise 5.3.4-31).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc4a-ps-gz) p.40; exercise 83 p.40; answer 83

### Cost and measurements

- **data** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0b/7.1.1/), p. 33 (draft pagination); observed): Table 3: 2, 3, 6, 20, 168, 7581, 7828354 monotone functions for n = 0..6; Table 4: 2, 3, 5, 10, 30, 210, 16353 up to permutation.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0b-ps-gz) p.33
- **data** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0b/7.1.1/), p. 33 (draft pagination); observed): Recomputed: up to n = 5 exhaustively (7581 in 210 classes) and 7828354 at n = 6 as the number of pairs f0 \<= f1 of monotone 5-variable functions.
  Evidence: [`research/inventory/pf0b-boolean-basics/data/burnside-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/data/burnside-output.txt); data/boolcount-n5-output.txt; second reading 2026-12-08: 7581, 210 and 7828354 re-read on p.33 and reproduced ([`research/verify/pf0b-content-second-reader/data/tables-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0b-content-second-reader/data/tables-output.txt))

### Limitations

- **limitation** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf4a/7.2.1.6/), p. 21 (draft pagination); observed): Learning lower bound: for the majority-type threshold f(sigma) = \[nu(sigma) \> n/2\] any algorithm must evaluate f in column floor(n/2) of every row and column floor(n/2)+1 of every row longer than 1 (V. K. Korobkov 1965), which makes Algorithm H worst-case optimal.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc4a-ps-gz) p.21; eq. (45)

## Where it is treated

| How | Section |
|---|---|
| defined | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0b/7.1.1/) |
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf4a/7.2.1.6/) |
| defined | v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f4/7.2.1.6/) |
| defined | v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/7.2.1.6/) |
| occurs | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf7a/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Christmas tree pattern](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/christmas-tree-pattern/) | (observed) | pf4a p.20 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc4a-ps-gz)) |
| → requires | [Sideways addition nu x (population count)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/sideways-addition/) | (observed) | pf4a p.20 eq. (43): nu(sigma) ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc4a-ps-gz)) |
| ← solved by | [Algorithm 7.2.1.6H (Learning a monotone Boolean function)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/algorithm-7-2-1-6h/) | (observed) | pf4a p.20 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc4a-ps-gz)) |
| ← required by | [Counting Boolean functions by class (Tables 3-5)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/boolean-function-classification/) | (observed) | pf0b p.33 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0b-ps-gz)) |
| ← required by | [Polymorphism of a relation (or of a CSP)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/csp-polymorphism/) | (observed) | pf7a p.87: polymorphisms of x <= y ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc7a-ps-gz)) |
| ← required by | [Monotone-function function mu_n](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/monotone-function-function/) | (provisional) | derived from this record's observed definition at pf1b p.21 eq. (48) ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1b-ps-gz)), not re-read here: mu_n is true exactly when its 2^n arguments form the truth table of a monotone Boolean function of n variables (this record's located definition); its solution count is the Dedekind number both records' OEIS A000372 facets name |
| ← required by | [Self-dual Boolean functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/self-dual-boolean-function/) | (observed) | pf0b p.17 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0b-ps-gz)) |
| ← required by | [Theorem Q (shortest DNF of a monotone function)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/theorem-7-1-1q/) | (observed) | pf0b p.9 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0b-ps-gz)) |
| ← specialised by | [Threshold functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/threshold-function/) | (provisional) | positive threshold functions are monotone (pf0b p.29); the relation holds for the positive ones only |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all3-prepre.ps.gz:425`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#all3-prepre-ps-gz-425) | [v3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v3/) | p. 669, last three lines of answer 31 | answer | Answer 31's ending is replaced by the asymptotic formula of Korshunov and Sapozhenko for the number of monotone Boolean functions (Russian Math. Surveys 2003). | (provisional) |
| [`all4a-pre.ps.gz:464`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#all4a-pre-ps-gz-464) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/) | p. 831, line 3 of the paragraph for Covering | new-text | The Covering paragraph of Appendix D adds an equivalent formulation: find an implicant of a monotone Boolean function given its clauses. | (observed) |
| [`err4f0.textxt:65`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f0-textxt-65) | [v4f0](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f0/) | p. 169, replacement for answer 83 | answer | Answer 83 is replaced by a new construction of an optimum recursive function that is self-dual and monotone, so Theorem P applies to median graphs. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [pf0b-boolean-basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/pf0b-boolean-basics/) | `research/inventory/pf0b-boolean-basics/` | 6 observation, 4 next, 2 operation | 12 |
| [pf4a-trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/pf4a-trees/) | `research/inventory/pf4a-trees/` | 9 observation, 4 next, 2 gap | 6 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |
| [pf0b-content-second-reader](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/verify/pf0b-content-second-reader/) | `research/verify/pf0b-content-second-reader/` | 3 observation | 5 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | broader external class | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Boolean functions' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`68Q32`](https://zbmath.org/classification/?q=cc%3A68Q32) Computational learning theory | related | (observed) | code and label 'Computational learning theory' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Computational learning theory' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/acm-ccs-2012/) | `10003752.10010070.10010071.10010073` | related | (observed) | concept 'Theory of computation → Theory and algorithms for application domains → Machine learning theory → Boolean function learning' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): concept and path 'Theory of computation → Theory and algorithms for application domains → Machine learning theory → Boolean function learning' re-read in the pinned acm_ccs2012-1626988337597.xml (sha256 49f791172553…, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/oeis/) | [`A000372`](https://oeis.org/A000372) | related | (observed) | entry name 'Dedekind numbers or Dedekind's problem: number of monotone Boolean functions of n variables, number of antichains of sub' read at oeis.org (JSON, 2026-12-04); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): entry name 'Dedekind numbers or Dedekind's problem: number of monotone Boolean functions of n variables, number of antichains of subsets of an n-set, number of elements in a free distributive lattice on n generators, number of Sperner families.' re-read in the OEIS JSON fetched 2026-12-08 (digest in [`research/crosswalk/prefascicle-facets-second-reader/data/pins.sha256`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/pins.sha256)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q5249753`](https://www.wikidata.org/wiki/Q5249753) | related | (observed) | Wikidata item for the English Wikipedia article 'Dedekind number' (Wikidata Query Service, [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json)); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'Dedekind number' (combinatorial sequence of numbers), enwiki sitelink Dedekind number, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | `en:Dedekind number` | related | (observed) | article title confirmed as a sitelink of Q5249753 in [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Dedekind number' is an article, not a redirect, with wikibase_item=Q5249753 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
