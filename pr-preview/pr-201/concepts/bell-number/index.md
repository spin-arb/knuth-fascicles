# Bell numbers

> The number of partitions of an n-element set, written varpi_n (pf3b p.28); computed by C. S. Peirce's triangle (12) and its recurrence (13), satisfying Matsunaga's recurrence (14) and W. A. Whitworth's exponential generating function exp(e^z - 1) (15) (pp.28-29), Dobinski's series (16) (p.29), and e

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/bell-number/

Concept `bell-number`, type sequence.

# Bell numbers

The number of partitions of an n-element set, written varpi_n (pf3b p.28); computed by C. S. Peirce's triangle (12) and its recurrence (13), satisfying Matsunaga's recurrence (14) and W. A. Whitworth's exponential generating function exp(e^z - 1) (15) (pp.28-29), Dobinski's series (16) (p.29), and estimated by the saddle point method (pp.29-33). Kramp's 1796 table erred at the coefficient 115975 (p.29).

- **Record**: `bell-number` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/bell-number.toml))
- **Type**: sequence
- **Aliases**: varpi_n (Knuth's notation, after Comtet), exponential numbers, Peirce's triangle

## Where it is treated

| How | Section |
|---|---|
| defined | v4f3 [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4f3/7.2.1.5/) |
| defined | pf3b [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf3b/7.2.1.5/) |
| defined | v4a [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4a/7.2.1.5/) |
| occurs | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5c/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← counted by | [Genji-ko diagrams (set partitions of five)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/genji-ko/) | (provisional) | pf4b:7.2.1.7 p.17: 52 = Bell(5) outcomes ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc4b-ps-gz)) |
| ← required by | [Indecomposable set partition (complete rhyme scheme)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/indecomposable-set-partition/) | (observed) | pf4b:7.2.1.7 p.32: its generating function is 1 - 1/B(z) ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc4b-ps-gz)) |
| ← required by | [Random set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/random-set-partition/) | (observed) | pf3b p.38: Stam's urn probabilities sum to 1 by Dobinski's formula |
| ← counted by | [Partition of a set](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/set-partition/) | (observed) | pf3b p.28 |
| ← specialised by | [Stirling numbers of the second kind (set partitions into m blocks)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/stirling-subset-number/) | (observed) | pf3b p.34: summing over m gives varpi_n |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:197`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/errata/#all4a-pre-ps-gz-197) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4a/) | p. 418, line -3 | math | An asymptotic Theta(n/log n) is corrected to Theta(n/ln n). | (observed) |
| [`err4f3.textxt:86`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/errata/#err4f3-textxt-86) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4f3/) | p. 67, lines 6 and 7 | math | The approximation criterion is restated with absolute-value sums over B and C and the sum over A union C. | (observed) |
| [`err4f3.textxt:87`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/errata/#err4f3-textxt-87) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4f3/) | p. 67, line 14 | math | The sign of an exponent in an error term is corrected. | (observed) |
| [`err4f3.textxt:88`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/errata/#err4f3-textxt-88) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4f3/) | p. 67, line $-3$ | math | A big-O exponent is tightened to 9epsilon-2. | (observed) |
| [`err4f3.textxt:89`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/errata/#err4f3-textxt-89) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4f3/) | p. 68, on the line following {\eq(23)} | wording | Clarifies that the saddle point is for the new integrand. | (observed) |
| [`err4f3.textxt:90`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/errata/#err4f3-textxt-90) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4f3/) | p. 69, line $-2$ | math | A list of coefficients is replaced by scaled forms b_k/n^k. | (observed) |
| [`err4f3.textxt:91`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/errata/#err4f3-textxt-91) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4f3/) | p. 72, line $-20$ | cross-ref | Cross-reference moves from equation (47) to (46). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |
| [printed-7-2-1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/inventory/printed-7-2-1-concept-locators/) | `research/inventory/printed-7-2-1-concept-locators/` | 5  | 4 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |
| [v4f3-concepts-printed: Fascicle 3 concepts located in print, facets second-read](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/inventory/v4f3-concepts-printed/) | `research/inventory/v4f3-concepts-printed/` | 3 observation | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/oeis/) | [`A000110`](https://oeis.org/A000110) | exact match | (observed) | oeis.org A000110 JSON ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); data 1,1,2,5,15,52,203,877,4140,21147,115975,...; the 15 partitions of a 4-set and Kramp's 115975 agree with pf3b pp.26-29 |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/wikidata/) | [`Q816063`](https://www.wikidata.org/wiki/Q816063) | exact match | (observed) | Wikidata SPARQL ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); item 'Bell number' with OEIS ID (P829) A000110 |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/wikipedia/) | [`en:Bell_number`](https://en.wikipedia.org/wiki/Bell_number) | exact match | (observed) | enwiki sitelink of the Wikidata item (Wikidata SPARQL, [`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); same sequence |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/msc2020/) | [`11B73`](https://zbmath.org/classification/?q=cc%3A11B73) Bell and Stirling numbers | broader external class | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; label names Bell and Stirling numbers |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/oeis/) | [`A011971`](https://oeis.org/A011971) | related | (observed) | oeis.org A011971 JSON ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); Aitken's array (Peirce's or the Bell triangle), citing Section 7.2.1.5; Knuth's triangle (12) on pf3b p.28 |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/wikidata/) | [`Q3998567`](https://www.wikidata.org/wiki/Q3998567) | related | (observed) | Wikidata SPARQL ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); Bell triangle, the same array as Peirce's triangle (12) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003632` | broader external class | (observed) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Enumeration' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); first placement ([`research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv)): a counting sequence; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
