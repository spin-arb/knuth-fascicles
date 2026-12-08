# Algorithm 7.2.1.1F (Prime and preprime string generation)

> Visits all m-ary preprime strings of length n in lexicographic order, identifying which are prime; discovered by Fredricksen and Maiorana while seeking de Bruijn cycles, and justified by Theorem Q. Heading at pf2a p.27 = v4f2 p.27.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/algorithm-7-2-1-1f/

Concept `algorithm-7-2-1-1f`, type algorithm.

# Algorithm 7.2.1.1F (Prime and preprime string generation)

Visits all m-ary preprime strings of length n in lexicographic order, identifying which are prime; discovered by Fredricksen and Maiorana while seeking de Bruijn cycles, and justified by Theorem Q. Heading at pf2a p.27 = v4f2 p.27.

- **Record**: `algorithm-7-2-1-1f` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-1f.toml))
- **Type**: algorithm
- **Aliases**: Fredricksen-Maiorana algorithm

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf2a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf2a/) [§7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf2a/7.2.1.1/), p. 27 (draft pagination); observed): Input m \>= 2 and n \>= 1. Visits every m-ary n-tuple a1...an that is preprime, in increasing lexicographic order, each with the index j such that a1...an is the n-extension of the prime a1...aj (Theorem Q); the primes a1...aj visited are exactly all m-ary primes of length \<= n, in increasing order. Count visited: P_m(n) = L_m(1) + ... + L_m(n) (answer 107).
  Evidence: [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc2a-ps-gz) p.27; answer 107 p.62

### How it works

- **method** ([pf2a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf2a/) [§7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf2a/7.2.1.1/), p. 27 (draft pagination); observed): Start from the all-zero n-tuple with j = 1 (a sentinel a0 below every digit stops the scan). After each visit: scan from the right for the last position j with a_j \< m-1; if none, stop; otherwise increase a_j by one (a1...aj is now prime, exercise 105(a)) and refill positions j+1..n periodically by a_k = a_(k-j), giving the n-extension of the new prime. Theorem Q guarantees the result is the next preprime.
  Evidence: [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc2a-ps-gz) p.27 steps F1-F5 (outline in own words); executed by [`research/inventory/debruijn-operative-readback/tools/readback.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/debruijn-operative-readback/tools/readback.py)
- **method** ([pf2a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf2a/) [§7.2.1.1, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf2a/7.2.1.1/exercises/), p. 62 (draft pagination); observed): Decreasing order (exercise 106, answer steps B1-B5; renamed E1-E5 by err4f2.textxt:110): start from (m-1)...(m-1) with j = 1; after each visit stop if a_j = 0, else decrease a_j by one, set every later position to m-1, and recompute j as the length of the first prime factor by Duval's scan (see prime-string). It visits Algorithm F's (string, j) pairs in exactly reverse order.
  Evidence: [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc2a-ps-gz) p.62 answer 106; reverse order checked for m=2..4, n=1..6 by [`research/inventory/debruijn-operative-readback/tools/readback.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/debruijn-operative-readback/tools/readback.py); reproduced 2026-12-08 (reproduce-and-verify--pf2a-debruijn-computed, independent code from the printed text; fasc2a.ps.gz fetched afresh, sha256 461aa5bc... checked): agrees: B1-B5 visit F's pairs in exact reverse for 19 (m, n) ([`research/verify/pf2a-debruijn-computed/data/misc-output.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf2a-debruijn-computed/data/misc-output.tsv))
- **invariant** ([pf2a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf2a/) [§7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf2a/7.2.1.1/), p. 27 (draft pagination); observed): At every visit a1...aj is prime and a1...an is its n-extension; the visited strings increase strictly. After a1 rises from 0 to 1 the remainder of the run is the (m-1)-ary run shifted up by 1 in every position.
  Evidence: [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc2a-ps-gz) p.27; reproduced 2026-12-08 (reproduce-and-verify--pf2a-debruijn-computed, independent code from the printed text; fasc2a.ps.gz fetched afresh, sha256 461aa5bc... checked): agrees: invariant, increase and shift property at every visit for 19 (m, n) ([`research/verify/pf2a-debruijn-computed/data/misc-output.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf2a-debruijn-computed/data/misc-output.tsv))

### Cost and measurements

- **cost** ([pf2a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf2a/) [§7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf2a/7.2.1.1/), p. 28 (draft pagination); observed): Ruskey-Savage-Wang (1992), exercise 107: P_m(n) ~ m^(n+1)/((m-1)n); the work is dominated by the scans in F3 and the refill in F5, n-j per visit, average about 1/(m-1); total about m^(n+1)/((m-1)^2 n), so producing the de Bruijn cycle (62) costs O(m^n), less than outputting its m^n digits.
  Evidence: [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc2a-ps-gz) p.28; answer 107 p.62; reproduced 2026-12-08 (reproduce-and-verify--pf2a-debruijn-computed, independent code from the printed text; fasc2a.ps.gz fetched afresh, sha256 461aa5bc... checked): agrees: ratios to the asymptotics fall towards 1 up to n = 256 (observed, not a proof); each of F3 and F5 costs n - j, so the simulated total is twice the printed sum plus O(n) ([`research/verify/pf2a-debruijn-computed/data/misc-output.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf2a-debruijn-computed/data/misc-output.tsv))

### Examples

- **example** ([pf2a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf2a/) [§7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf2a/7.2.1.1/), p. 27 (draft pagination); observed): m = 3, n = 4: 32 preprimes are visited (61), starting 0000 (j=1), 0001 (j=4), 0002 (j=4), 0010 (j=3), 0011 (j=4), 0012 (j=4), ...; the table in (61) is printed column-major, with the prime prefix marked.
  Evidence: [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc2a-ps-gz) p.27 (61); reproduced by [`research/inventory/debruijn-operative-readback/tools/readback.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/debruijn-operative-readback/tools/readback.py)

## Where it is treated

| How | Section |
|---|---|
| defined | `v4f2:7.2.1.1:alg-F` (no unit record yet) |
| defined | `pf2a:7.2.1.1:alg-F` (no unit record yet) |
| defined | v4a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/7.2.1.1/) |
| occurs | `v4f2:7.2.1.1:ex-107` (no unit record yet) |
| occurs | `v4f2:7.2.1.1:ans-106` (no unit record yet) |
| defines (unit record) | pf2a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf2a/7.2.1.1/) |
| defines (unit record) | v4f2 [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f2/7.2.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Prime string](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/prime-string/) | (observed) | pf2a p.27 = v4f2 p.27 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): Theorem Q explains why the algorithm is correct |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f2.textxt:110`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f2-textxt-110) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f2/) | p. 98, in answer 106 | notation | The decreasing-order prime/preprime algorithm in answer 106 has steps renamed B1-B5 to E1-E5. | (observed) |
| [`err4f2.textxt:43`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f2-textxt-43) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f2/) | p. 38, in exercise 107 | exercise | Exercise 107 asks for Algorithm F's running time for fixed m as n grows. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [wikidata-7-2-1-generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/wikidata-7-2-1-generation/) | `research/crosswalk/wikidata-7-2-1-generation/` | 3 observation | 4 |
| [err4f2: every entry of Knuth's Volume 4 Fascicle 2 errata, resolved](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/errata/err4f2/) | `research/errata/err4f2/` | 4 observation, 3 counterexample, 1 operation, 1 unknown | 3 |
| [debruijn-operative-readback](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/debruijn-operative-readback/) | `research/inventory/debruijn-operative-readback/` | 4 observation, 1 counterexample | 1 |
| [prefascicles-2a-2b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/prefascicles-2a-2b/) | `research/inventory/prefascicles-2a-2b/` | 4 observation, 1 operation, 1 conjecture | 3 |
| [pf2a-debruijn-computed](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/verify/pf2a-debruijn-computed/) | `research/verify/pf2a-debruijn-computed/` | 4 observation | 6 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 68R05 'Combinatorics in computer science'; the match is a classification judgement; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q1878827`](https://www.wikidata.org/wiki/Q1878827) | related | (observed) | Wikidata item 'Lyndon word' (String that is strictly smaller in lexicographic order than all of its rotations), enwiki sitelink en:Lyndon_word, fetched from the Wikidata Query Service 2026-12-07T21:21:15Z ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); match strength is a classification judgement: the record's summary names prime strings (the prime-string record is exactMatch to this item); second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Lyndon_word`](https://en.wikipedia.org/wiki/Lyndon_word) | related | (observed) | enwiki sitelink of Wikidata Q1878827 ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); same match as the item: the record's summary names prime strings (the prime-string record is exactMatch to this item); match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikipedia pageprops 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
