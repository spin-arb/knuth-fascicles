# Gosper's hack

> Seven operations giving the next larger integer with the same number of 1 bits, used to step through all m-element subsets of an n-set.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/gospers-hack/

Concept `gospers-hack`, type algorithm.

# Gosper's hack

Seven operations giving the next larger integer with the same number of 1 bits, used to step through all m-element subsets of an n-set.

- **Record**: `gospers-hack` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/gospers-hack.toml))
- **Type**: algorithm
- **Aliases**: HAKMEM 175, snoob, next combination bit trick

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf1a/) [§7.1.3, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf1a/7.1.3/exercises/), p. 54 (draft pagination); observed): Seven operations u = x & -x; v = x + u; y = v + (((v ^ x) / u) \>\> 2) map a positive integer x to the least y \> x with nu y = nu x (pf1a exercise 20 \[21\], p.54; answer 20, p.75). Use: generate all m-element subsets of an n-set (combinations), as bit patterns in increasing order. HAKMEM item 175 (MIT AI Memo 239, 1972); the text (p.4) credits it with opening eyes to fast nontrivial bitwise functions. Exercise 21 inverts it; exercise 22 asks for MMIX code without division.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1a-ps-gz) p.54, p.75, p.4

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf1a/7.1.3/) |
| defined | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v4f1/7.1.3/) |
| defined | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v4a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Rightmost-bit operations (x & (x-1), x & -x and relatives)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/rightmost-bit-operations/) | (observed) | pf1a exercise 20 (u = x & -x) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1a-ps-gz)) |
| → requires | [Sideways addition nu x (population count)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/sideways-addition/) | (observed) | pf1a answer 20 p.75 (nu y = nu x) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003627` | related | (observed) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Permutations and combinations' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.54: Gosper's hack: the next larger integer with the same number of 1 bits, stepping through combinations; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Permutations and combinations' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/msc2020/) | [`05A05`](https://zbmath.org/classification/?q=cc%3A05A05) Permutations, words, matrices | related | (observed) | code and label 'Permutations, words, matrices' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.54: Gosper's hack: the next larger integer with the same number of 1 bits, stepping through combinations; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Permutations, words, matrices' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/wikidata/) | [`Q5628905`](https://www.wikidata.org/wiki/Q5628905) | related | (observed) | Wikidata item 'HAKMEM' (technical report), enwiki sitelink en:HAKMEM, fetched from Special:EntityData rev 1702525914 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: the record's alias names HAKMEM 175; the item is the report; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q5628905 label 'HAKMEM' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1a p.26, pf1a p.4 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/wikipedia/) | [`en:HAKMEM`](https://en.wikipedia.org/wiki/HAKMEM) | related | (observed) | enwiki sitelink of Wikidata Q5628905 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: the record's alias names HAKMEM 175; the item is the report; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:HAKMEM re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1a p.26, pf1a p.4 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
