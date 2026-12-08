# Algorithm 7.1.3V (Nearest common ancestors, Schieber-Vishkin)

> Schieber and Vishkin's constant-time nearest-common-ancestor queries after O(n) preprocessing, by mapping the forest into a sideways heap and combining a few bitwise operations on precomputed codes.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/algorithm-7-1-3v/

Concept `algorithm-7-1-3v`, type algorithm.

# Algorithm 7.1.3V (Nearest common ancestors, Schieber-Vishkin)

Schieber and Vishkin's constant-time nearest-common-ancestor queries after O(n) preprocessing, by mapping the forest into a sideways heap and combining a few bitwise operations on precomputed codes.

- **Record**: `algorithm-7-1-3v` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-1-3v.toml))
- **Type**: algorithm
- **Aliases**: Algorithm V (7.1.3), Schieber-Vishkin algorithm

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf1a/7.1.3/), p. 34 (draft pagination); observed): Contract (pf1a p.34-35): after preprocessing an oriented forest of n vertices, return the nearest common ancestor z of any two vertices x, y in O(1) bitwise steps, or the dummy Lambda if they lie in different trees.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc1a-ps-gz) p.34-35

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf1a/7.1.3/), p. 33 (draft pagination); observed): Steps: V1 common height h = lambda(beta y & -beta x) (or with x, y exchanged), by (138). V2 true height: k = alpha x & alpha y & -(1 \<\< h), h = rho k. V3 j = ((beta x \>\> h) | 1) \<\< h, which is beta z. V4 find x^, y^, the lowest ancestors of x and y lying in heap node j, using alpha and tau (x^ = x if beta x = j). V5 z = whichever of x^, y^ has the smaller preorder rank. Correctness in exercise 152; also answers range minimum queries via a Cartesian tree (exercise 150).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc1a-ps-gz) p.33
- **construction** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf1a/7.1.3/), p. 33 (draft pagination); observed): Preprocessed tables (p.33-34, exercise 149 / Algorithm S in answer 149, O(n) time): pi v = preorder rank (1..n); beta v = the sideways-heap node that is the nearest common ancestor in S of {pi u : u a descendant of v}; alpha v = sum of 2^(rho beta w) over the ancestors w of v (eq. (140)); tau j = the vertex at the tail end of the forest path that maps into heap node j; lambda j for j \<= n. Key facts: u -\> v implies beta u is a descendant of beta v in S; vertices with equal beta form a path.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc1a-ps-gz) p.33-34

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf1a/7.1.3/) |
| defined | `v4f1:7.1.3:alg-V` (no unit record yet) |
| defined | `v4a:7.1.3:alg-V` (no unit record yet) |
| defines (unit record) | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/v4a/7.1.3/) |
| defines (unit record) | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/v4f1/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Nearest common ancestor problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/nearest-common-ancestor-problem/) | (observed) | pf1a p.34 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc1a-ps-gz)) |
| → implements | [Sideways heap](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/sideways-heap/) | (observed) | pf1a p.33-35 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc1a-ps-gz)) |
| → implements | [Ruler function rho x](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/ruler-function/) | (observed) | pf1a p.35 step V2 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc1a-ps-gz)) |
| → implements | [Binary logarithm lambda x = floor(lg x)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/binary-logarithm-function/) | (observed) | pf1a p.35 step V1 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc1a-ps-gz)) |
| → solves | [Range minimum query problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/range-minimum-query/) | (observed) | pf1a exercise 150 p.64; answer 150 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf1a-facets-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/research/crosswalk/pf1a-facets-second-reader/) | `research/crosswalk/pf1a-facets-second-reader/` | 5 observation | 5 |
| [pf1a-bitwise](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/research/inventory/pf1a-bitwise/) | `research/inventory/pf1a-bitwise/` | 6 observation, 3 next, 1 obstruction | 9 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/msc2020/) | [`05C85`](https://zbmath.org/classification/?q=cc%3A05C85) Graph algorithms (graph-theoretic aspects) | related | (observed) | code and label 'Graph algorithms (graph-theoretic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.34: Algorithm V computes the nearest common ancestor of two vertices of an oriented forest from precomputed tables, a constant-time query on a preprocessed tree structure; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Graph algorithms (graph-theoretic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/acm-ccs-2012/) | `10003752.10003809.10010031` | related | (observed) | concept 'Theory of computation → Design and analysis of algorithms → Data structures design and analysis' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.34: Algorithm V computes the nearest common ancestor of two vertices of an oriented forest from precomputed tables, a constant-time query on a preprocessed tree structure; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: concept 'Theory of computation → Design and analysis of algorithms → Data structures design and analysis' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/wikidata/) | [`Q4312352`](https://www.wikidata.org/wiki/Q4312352) | broader external class | (observed) | item Q4312352 'lowest common ancestor', enwiki sitelink 'Lowest common ancestor', read in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.34: the item is the nearest (lowest) common ancestor concept, whose article covers the problem and its algorithms including Schieber-Vishkin; broader than Algorithm V; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: Wikidata Query Service 2026-12-04: the English Wikipedia article 'Lowest common ancestor' is about Q4312352 ('lowest common ancestor') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/wikipedia/) | [`en:Lowest_common_ancestor`](https://en.wikipedia.org/wiki/Lowest_common_ancestor) | broader external class | (observed) | 'Lowest common ancestor' is the enwiki sitelink of Q4312352 in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)) (the Wikipedia API refused this run); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.34: article on the nearest (lowest) common ancestor problem and its algorithms; broader than Algorithm V; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
