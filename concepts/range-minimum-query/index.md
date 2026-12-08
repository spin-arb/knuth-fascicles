# Range minimum query problem

> Find the position of the minimum of any subarray A_i..A_j; solvable with nearest-common-ancestor queries on a Cartesian tree after O(n) preprocessing.

Source page: https://spin-arb.github.io/knuth-fascicles/concepts/range-minimum-query/

Concept `range-minimum-query`, type problem.

# Range minimum query problem

Find the position of the minimum of any subarray A_i..A_j; solvable with nearest-common-ancestor queries on a Cartesian tree after O(n) preprocessing.

- **Record**: `range-minimum-query` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/range-minimum-query.toml))
- **Type**: problem
- **Aliases**: RMQ

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/works/pf1a/) [§7.1.3, exercises](https://spin-arb.github.io/knuth-fascicles/works/pf1a/7.1.3/exercises/), p. 64 (draft pagination); observed): Given A_1..A_n, determine k(i, j) with A_{k(i,j)} = min(A_i, ..., A_j) for any 1 \<= i \<= j \<= n (pf1a exercise 150 \[25\], p.64). Algorithm 7.1.3V answers it after O(n) preprocessing: build the binary search tree of the keys in order of increasing value (a Cartesian tree, Vuillemin 1980); then k(i, j) is the nearest common ancestor of i and j (answer 150, treating equal elements as pairs (A_j, j)). Conversely any RMQ algorithm solves NCA (exercise 151).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.64

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/works/pf1a/7.1.3/) |
| defined | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/) |
| defined | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/works/v4a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → reduces-to | [Nearest common ancestor problem](https://spin-arb.github.io/knuth-fascicles/concepts/nearest-common-ancestor-problem/) | (observed) | pf1a answer 150 (via Cartesian tree) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz)) |
| ← solved by | [Algorithm 7.1.3V (Nearest common ancestors, Schieber-Vishkin)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-1-3v/) | (observed) | pf1a exercise 150 p.64; answer 150 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz)) |
| ← reduced from | [Nearest common ancestor problem](https://spin-arb.github.io/knuth-fascicles/concepts/nearest-common-ancestor-problem/) | (observed) | pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.64, p.95: exercise 151 (p.64) asks to show that any range-minimum algorithm finds nearest common ancestors, and answer 151 (p.95) gives the encoding: the node sequence S(u_1)...S(u_k) with depths A_j, the ancestor of V_i and V_j being V_k(i,j); an encoding of NCA as RMQ is given (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: pf1a exercise 151 p.64 (conversely RMQ solves NCA) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf1a-facets-second-reader: log](https://spin-arb.github.io/knuth-fascicles/research/crosswalk/pf1a-facets-second-reader/) | `research/crosswalk/pf1a-facets-second-reader/` | 5 observation | 5 |
| [pf1a-bitwise](https://spin-arb.github.io/knuth-fascicles/research/inventory/pf1a-bitwise/) | `research/inventory/pf1a-bitwise/` | 6 observation, 3 next, 1 obstruction | 9 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | related | (observed) | code and label 'Data structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.64: exercise 150 defines the range minimum query problem and shows that Algorithm V solves it after O(n) preprocessing (answer p.95 via a Cartesian-tree construction); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Data structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/classifications/msc2020/) | [`68P10`](https://zbmath.org/classification/?q=cc%3A68P10) Searching and sorting | related | (observed) | code and label 'Searching and sorting' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.64: exercise 150 defines the range minimum query problem and shows that Algorithm V solves it after O(n) preprocessing (answer p.95 via a Cartesian-tree construction); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Searching and sorting' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/classifications/wikidata/) | [`Q2130898`](https://www.wikidata.org/wiki/Q2130898) | exact match | (observed) | item Q2130898 'Range Minimum Query', enwiki sitelink 'Range minimum query', read in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.64: exercise 150 defines the range minimum query problem and shows that Algorithm V solves it after O(n) preprocessing (answer p.95 via a Cartesian-tree construction); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: Wikidata Query Service 2026-12-04: the English Wikipedia article 'Range minimum query' is about Q2130898 ('Range Minimum Query') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/classifications/wikipedia/) | [`en:Range_minimum_query`](https://en.wikipedia.org/wiki/Range_minimum_query) | exact match | (observed) | 'Range minimum query' is the enwiki sitelink of Q2130898 in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)) (the Wikipedia API refused this run); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.64: exercise 150 defines the range minimum query problem and shows that Algorithm V solves it after O(n) preprocessing (answer p.95 via a Cartesian-tree construction); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/classifications/wikidata/) | [`Q5047286`](https://www.wikidata.org/wiki/Q5047286) | related | (observed) | item Q5047286 'Cartesian tree', enwiki sitelink 'Cartesian tree', read in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.95: answer 150 reduces RMQ to nearest common ancestors in the binary search tree built from the keys sorted by value, i.e. the Cartesian tree; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: Wikidata Query Service 2026-12-04: the English Wikipedia article 'Cartesian tree' is about Q5047286 ('Cartesian tree') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/classifications/wikipedia/) | [`en:Cartesian_tree`](https://en.wikipedia.org/wiki/Cartesian_tree) | related | (observed) | 'Cartesian tree' is the enwiki sitelink of Q5047286 in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)) (the Wikipedia API refused this run); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.95: answer 150's tree is the Cartesian tree of the array; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
