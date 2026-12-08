# Symmetric Boolean functions

> Functions of the sideways sum nu x alone, written S_{k1,...,kr}; they are threshold functions of threshold functions, with two-level majority formulas (Minnick) and Sasaki's median formula for parity.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/symmetric-boolean-function/

Concept `symmetric-boolean-function`, type mathematical-object.

# Symmetric Boolean functions

Functions of the sideways sum nu x alone, written S_{k1,...,kr}; they are threshold functions of threshold functions, with two-level majority formulas (Minnick) and Sasaki's median formula for parity.

- **Record**: `symmetric-boolean-function` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/symmetric-boolean-function.toml))
- **Type**: mathematical-object
- **Aliases**: S_{k1,...,kr}, sideways-sum functions, Sasaki's parity formula

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0b/7.1.1/), p. 31 (draft pagination); observed): f is symmetric iff invariant under all permutations of its arguments, i.e. a function of nu x = x1 + ... + xn; S_{k1,...,kr} is true iff nu x is one of the kj; e.g. S_{1,3,5}(v..z) is parity, S_{3,4,5}(v..z) = \<vwxyz\>, S_{4,5} = \<00vwxyz\>; S_k = S_{\>=k} AND NOT S_{\>=k+1}, and S_{\>=k} = \[x1 + ... + xn \>= k\] is a threshold function. There are 2^(n+1) symmetric functions (Table 3: 2, 4, 8, ..., 128).
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0b-ps-gz) p.31-33

### Results

- **formula** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0b/7.1.1/), p. 31 (draft pagination); observed): Two levels of thresholds: S_{2,3,6,8,9}(x1..x12) = \[nu x \>= 2 + 4\[nu x \>= 4\] + 2\[nu x \>= 7\] + 5\[nu x \>= 10\]\] = a majority of 25 inputs (91), whose count of 1s for nu x = 0..12 is 11, 12, 13, 14, 11, 12, 13, 12, 13, 14, 10, 11, 12; the scheme is general (Minnick 1961) and more levels need fewer thresholds (exercise 113).
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0b-ps-gz) p.31
- **formula** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0b/7.1.1/), p. 31 (draft pagination); observed): Sasaki (via Muroga): x0 XOR x1 XOR ... XOR x2m = \<NOT x0 s1 s2 ... s2m\> with sj = \<x0 xj ... x(j+m-1) NOT x(j+m) ... NOT x(j+2m-1)\>, indices of x beyond 2m wrapping to 1 (92); (93) and (94) are m = 1, 2.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0b-ps-gz) p.31-32
- **formula** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 6 (draft pagination); observed): S1(y1..yp) = \[y1+...+yp = 1\] as 1 + C(p,2) clauses (eq. (13)), or 3p - 5 clauses with floor((p-3)/2) auxiliary variables (exercise 12).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.6

### Cost and measurements

- **data** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0b/7.1.1/), p. 31 (draft pagination); observed): Executed: (91) for all 13 weights with the printed counts; (92) for m = 1..4 on all inputs.
  Evidence: [`research/inventory/pf0b-boolean-basics/data/readback-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/data/readback-output.txt) (tools/readback.py); second reading 2026-12-08: (91) and (92) read on 300 dpi renders of pp.31-32; (91) on all 4096 inputs with the printed 13 counts, (92) for m = 1..4 ([`research/verify/pf0b-content-second-reader/data/readback2-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0b-content-second-reader/data/readback2-output.txt))

## Where it is treated

| How | Section |
|---|---|
| defined | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0b/7.1.1/) |
| defined | v4f0 [§7.1.1 Boolean basics (with the opening of Section 7.1)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f0/7.1.1/) |
| defined | v4a [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.1.1/) |
| occurs | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/) |
| occurs | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Threshold functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/threshold-function/) | (observed) | pf0b p.31 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0b-ps-gz)) |
| → requires | [Sideways addition nu x (population count)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/sideways-addition/) | (observed) | pf0b p.31 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0b-ps-gz)) |
| ← required by | [Counting Boolean functions by class (Tables 3-5)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/boolean-function-classification/) | (observed) | pf0b p.33 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0b-ps-gz)) |
| ← required by | [Cardinality constraints as clauses (Sinz and Bailleux-Boufkhad encodings)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/cardinality-constraint-clauses/) | (observed) | pf6a p.8: S_r threshold functions ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Langford clauses langford(n) and langford'(n)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/langford-clauses/) | (observed) | pf6a p.6: S1 is the symmetric function (y1+...+yp = 1) ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:290`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all4a-pre-ps-gz-290) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/) | p. 565, line 4 of answer 23 | math | In answer 23, S_1 is corrected to S_5. | (observed) |
| [`err4f1.textxt:91`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f1-textxt-91) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f1/) | p. 192, lines 3 and $-2$ of answer 44 | notation | Writes the symmetric function S_n in the new typeface in two places. | (observed) |
| [`err4f1.textxt:54`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f1-textxt-54) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f1/) | p. 129, line 1 of exercise 44 | notation | Writes the symmetric function S_n in a different typeface (Sigma-italic). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [pf0b-boolean-basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/pf0b-boolean-basics/) | `research/inventory/pf0b-boolean-basics/` | 6 observation, 4 next, 2 operation | 12 |
| [pf6a-sat-applications](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/pf6a-sat-applications/) | `research/inventory/pf6a-sat-applications/` | 5  | 3 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [pf0b-content-second-reader](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/verify/pf0b-content-second-reader/) | `research/verify/pf0b-content-second-reader/` | 3 observation | 5 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | broader external class | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Boolean functions' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`94C11`](https://zbmath.org/classification/?q=cc%3A94C11) Switching theory, applications of Boolean algebras to circuits and networks | related | (observed) | code and label 'Switching theory, applications of Boolean algebras to circuits and networks' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Switching theory, applications of Boolean algebras to circuits and networks' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q2343145`](https://www.wikidata.org/wiki/Q2343145) | exact match | (observed) | Wikidata item 'Symmetric Boolean function' (no English description), enwiki sitelink en:Symmetric_Boolean_function, fetched from Special:EntityData rev 2573643337 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: the item is symmetric Boolean functions; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q2343145 label 'Symmetric Boolean function' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf0b p.31 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Symmetric_Boolean_function`](https://en.wikipedia.org/wiki/Symmetric_Boolean_function) | exact match | (observed) | enwiki sitelink of Wikidata Q2343145 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: the item is symmetric Boolean functions; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Symmetric_Boolean_function re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf0b p.31 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
