# Linear Boolean programming problem

> Maximise w1x1 + ... + wnxn subject to f(x1..xn) = 1 for a Boolean constraint f; solved by Algorithm B in O(n + B(f)) once f's BDD is known, which realised the 1960s programme of Boolean methods in operations research.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/boolean-programming-problem/

Concept `boolean-programming-problem`, type problem.

# Linear Boolean programming problem

Maximise w1x1 + ... + wnxn subject to f(x1..xn) = 1 for a Boolean constraint f; solved by Algorithm B in O(n + B(f)) once f's BDD is known, which realised the 1960s programme of Boolean methods in operations research.

- **Record**: `boolean-programming-problem` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/boolean-programming-problem.toml))
- **Type**: problem
- **Aliases**: Boolean programming, 0-1 programming with a Boolean constraint

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf1b/7.1.4/), p. 4 (draft pagination); observed): Given integer weights (w1..wn) and a Boolean function f, find x maximising w1x1 + ... + wnxn subject to f(x) = 1 (eq. (7)).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc1b-ps-gz) p.4

### Examples

- **example** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf1b/7.1.4/), p. 8 (draft pagination); observed): Thue-Morse weights wj = (-1)^(nu j) (defined on p.7) on kernels of C100: an optimum kernel of 38 vertices containing only five odd-parity vertices {1, 25, 41, 73, 97} attains 28 (eq. (16)). USA kernels weighted by the letter sums of postal codes: minimum 155 (eq. (18)); the maximum-weight kernel can come from the smaller independent-set BDD (428 nodes) since all weights are positive.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc1b-ps-gz) p.8
- **example** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf1b/7.1.4/), p. 53 (draft pagination); observed): Minimum-length Hamiltonian path through the contiguous-state capitals: Algorithm B on the ZDD of all Hamiltonian paths from ME (exercise 230).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc1b-ps-gz) p.53

### History

- **history** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf1b/7.1.4/), p. 56 (draft pagination); observed): K. Maghout (1959) expressed maximal independent and minimal dominating sets as prime implicants of monotone functions; R. Fortet (1959) Boolean approaches including 2-bit 4-colouring; P. Camion (1960) integer programming as Boolean algebra; Hammer and Rudeanu, Boolean Methods in Operations Research (1968); the approach stalled until BDDs. Lin and Somenzi (ICCAD 1990) introduced the all-nonnegative-weights case of Algorithm B; Minato converted linear inequalities between integer variables to BDDs (the draft cites Formal Methods in System Design 10 (1999); Knuth's errata for the printed Fascicle 1 change the year to 1997).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc1b-ps-gz) p.56; sources/knuth/errata/err4f1.textxt line 524 (page 4f1.126)

## Where it is treated

| How | Section |
|---|---|
| defined | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf1b/7.1.4/) |
| defined | v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f1/7.1.4/) |
| defined | v4a [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4a/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Binary decision diagram (BDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/binary-decision-diagram/) | (observed) | pf1b p.7 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc1b-ps-gz)) |
| ← solved by | [Algorithm B (Solutions of maximum weight)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/algorithm-7-1-4b/) | (observed) | pf1b p.7 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc1b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/msc2020/) | [`90C09`](https://zbmath.org/classification/?q=cc%3A90C09) Boolean programming | close match | (observed) | code and label 'Boolean programming' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/msc2020/) | [`90C10`](https://zbmath.org/classification/?q=cc%3A90C10) Integer programming | broader external class | (observed) | code and label 'Integer programming' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/acm-ccs-2012/) | `10002950.10003714.10003716.10011141.10010045` | related | (observed) | concept 'Mathematics of computing → Mathematical analysis → Mathematical optimization → Mixed discrete-continuous optimization → Integer programming' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): concept and path 'Mathematics of computing → Mathematical analysis → Mathematical optimization → Mixed discrete-continuous optimization → Integer programming' re-read in the pinned acm_ccs2012-1626988337597.xml (sha256 49f791172553…, digest checked); match judged agree with a note: linear Boolean programming is 0-1 integer programming, so broadMatch would also be defensible ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikidata/) | [`Q6042592`](https://www.wikidata.org/wiki/Q6042592) | related | (observed) | Wikidata item 'integer programming' (mathematical optimization problem in which variables are restricted to be integers), enwiki sitelink en:Integer_programming, fetched from Special:EntityData rev 2433850618 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: the record's alias names 0-1 programming, a case of integer programming; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q6042592 label 'integer programming' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1b p.4 (data/probe.txt); match judged agree (note: linear Boolean programming (pf1b p.4) allows an arbitrary Boolean constraint f rather than linear inequalities, so integer programming is associated rather than a stated superclass); match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikipedia/) | [`en:Integer_programming`](https://en.wikipedia.org/wiki/Integer_programming) | related | (observed) | enwiki sitelink of Wikidata Q6042592 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: the record's alias names 0-1 programming, a case of integer programming; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Integer_programming re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1b p.4 (data/probe.txt); match judged agree (note: linear Boolean programming (pf1b p.4) allows an arbitrary Boolean constraint f rather than linear inequalities, so integer programming is associated rather than a stated superclass); match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
