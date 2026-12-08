# Algorithm 7.2.1.2P (Plain changes)

> Visits all permutations of n distinct elements by single adjacent interchanges, tracking direction o_j and offset s; the classic bell-ringers' order (Steinhaus-Johnson-Trotter). Heading at pf2b p.4 = v4f2 p.42.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/concepts/algorithm-7-2-1-2p/

Concept `algorithm-7-2-1-2p`, type algorithm.

# Algorithm 7.2.1.2P (Plain changes)

Visits all permutations of n distinct elements by single adjacent interchanges, tracking direction o_j and offset s; the classic bell-ringers' order (Steinhaus-Johnson-Trotter). Heading at pf2b p.4 = v4f2 p.42.

- **Record**: `algorithm-7-2-1-2p` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-2p.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `v4f2:7.2.1.2:alg-P` (no unit record yet) |
| defined | `pf2b:7.2.1.2:alg-P` (no unit record yet) |
| defined | v4a [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/v4a/7.2.1.2/) |
| occurs | `v4f2:7.2.1.2:ex-69` (no unit record yet) |
| occurs | `v4f2:7.2.1.2:ans-11` (no unit record yet) |
| occurs | `v4f2:7.2.1.2:ans-15` (no unit record yet) |
| occurs | `v4f2:7.2.1.2:ans-17` (no unit record yet) |
| defines (unit record) | pf2b [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf2b/7.2.1.2/) |
| defines (unit record) | v4f2 [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/v4f2/7.2.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [Plain changes](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/concepts/plain-changes/) | (observed) | pf2b p.4 = v4f2 p.42 ([fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/sources/#src-fasc2b-ps-gz); page zone offset +38, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): algorithm titled Plain changes |
| ← has variant | [Algorithm 7.2.1.2T (Plain change transitions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/concepts/algorithm-7-2-1-2t/) | (provisional) | pf2b p.5 = v4f2 p.43 ([fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/sources/#src-fasc2b-ps-gz); page zone offset +38, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f2.textxt:121`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/errata/#err4f2-textxt-121) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/v4f2/) | p. 103, line 1 of answer 11 | math | Answer 11 (step counts of Algorithm P): one count is n! - 1, not n!. | (observed) |
| [`err4f2.textxt:122`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/errata/#err4f2-textxt-122) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/v4f2/) | p. 103, in answer 15 | math | Answer 15 (Johnson: offset s <= 2 in Algorithm P): b_k becomes b_{n-k}, and the bound k <= m becomes k <= n. | (observed) |
| [`err4f2.textxt:123`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/errata/#err4f2-textxt-123) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/v4f2/) | p. 103, line 6 of answer 17 | math | Answer 17 (Algorithm P with inverses): the direction variable is o_j, not d_j. | (observed) |
| [`err4f2.textxt:124`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/errata/#err4f2-textxt-124) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/v4f2/) | p. 104, in step Q3 of answer 17 | algorithm | Step Q3 of answer 17 restated as a while loop. | (observed) |
| [`err4f2.textxt:138`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/errata/#err4f2-textxt-138) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/v4f2/) | p. 111, in leftmost column of the display | math | Answer 69: one permutation in the left column of the display is 15432, not 15342. | (observed) |
| [`err4f2.textxt:139`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/errata/#err4f2-textxt-139) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/v4f2/) | p. 111, replacement for bottom line of answer 69 | bibliography | Answer 69's closing reference is replaced by Discrete Mathematics 309 (2009). | (observed) |
| [`err4f2.textxt:47`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/errata/#err4f2-textxt-47) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/v4f2/) | p. 43, line $-21$ | wording | Algorithm P is viewed from a "musical" standpoint only (dropping "or mathematical"). | (observed) |
| [`err4f2.textxt:59`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/errata/#err4f2-textxt-59) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/v4f2/) | p. 70, lines $-3$ and $-2$ | math | Step Z1 of exercise 69's three-involution generator restricts the initial a_j assignments to j >= 1. | (observed) |
| [`err4f2.textxt:60`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/errata/#err4f2-textxt-60) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/v4f2/) | p. 71, replacement for line 8 | math | Step Z2 of exercise 69: the formulas recovering the two elements just swapped by Algorithm P's step P5 exchange their bracketed o_j conditions. | (observed) |
| [`err4f2.textxt:61`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/errata/#err4f2-textxt-61) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/v4f2/) | p. 71, last line of exercise 69 | algorithm | Exercise 69: step Z4 must terminate when A_1..A_n reaches n..1. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [err4f2: every entry of Knuth's Volume 4 Fascicle 2 errata, resolved](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/research/errata/err4f2/) | `research/errata/err4f2/` | 4 observation, 3 counterexample, 1 operation, 1 unknown | 3 |
| [prefascicles-2a-2b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/research/inventory/prefascicles-2a-2b/) | `research/inventory/prefascicles-2a-2b/` | 4 observation, 1 operation, 1 conjecture | 3 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/classifications/wikipedia/) | [`en:Steinhaus–Johnson–Trotter_algorithm`](https://en.wikipedia.org/wiki/Steinhaus–Johnson–Trotter_algorithm) | close match | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) (article exists, Wikidata Q4925248); title and scope judgement; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikipedia pageprops 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/classifications/wikidata/) | [`Q4925248`](https://www.wikidata.org/wiki/Q4925248) | close match | (observed) | [`research/errata/err4f2/authorities/authorities.tsv:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv:) wikibase_item of en:Steinhaus–Johnson–Trotter_algorithm; title and scope judgement; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 68R05 'Combinatorics in computer science'; the match is a classification judgement; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
