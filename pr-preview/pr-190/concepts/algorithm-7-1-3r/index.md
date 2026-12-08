# Algorithm 7.1.3R (Reachability via bit sets)

> Reachability with vertex sets as words: repeatedly take an unexamined reached vertex (the ruler function of R - X picks it) and OR in its successor set; time (mu+9)|R|+7 on MMIX for up to 64 vertices.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/algorithm-7-1-3r/

Concept `algorithm-7-1-3r`, type algorithm.

# Algorithm 7.1.3R (Reachability via bit sets)

Reachability with vertex sets as words: repeatedly take an unexamined reached vertex (the ruler function of R - X picks it) and OR in its successor set; time (mu+9)|R|+7 on MMIX for up to 64 vertices.

- **Record**: `algorithm-7-1-3r` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-1-3r.toml))
- **Type**: algorithm
- **Aliases**: Algorithm R (7.1.3), Program R (7.1.3)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf1a/7.1.3/), p. 27 (draft pagination); observed): Contract (pf1a p.27): given successor sets S\[u\] of a simple digraph, compute the set R of vertices reachable from Q.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc1a-ps-gz) p.27

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf1a/7.1.3/), p. 27 (draft pagination); observed): Steps: R1 R = Q, X = empty (X = vertices whose successors were examined). R2 if X = R, stop. R3 pick u in R \\ X, X = X U {u}, R = R U S\[u\], go to R2. Correct because every element added is reachable, every vertex on a path from Q enters R by induction along the path, and |X| grows each time.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc1a-ps-gz) p.27
- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf1a/7.1.3/), p. 28 (draft pagination); observed): Bitwise implementation (Program R, MMIX, p.28): sets as 64-bit words; u = rho(R - X) chosen by SUBU/SADD (since X is contained in R, R - X is the set difference); running time (mu + 9)|R| + 7, against a linked-list version (exercise 131) that is much slower but scales to millions of vertices.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc1a-ps-gz) p.28

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf1a/7.1.3/) |
| defined | `v4f1:7.1.3:alg-R` (no unit record yet) |
| defined | `v4a:7.1.3:alg-R` (no unit record yet) |
| defines (unit record) | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4a/7.1.3/) |
| defines (unit record) | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4f1/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Reachability problem in a digraph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/reachability-problem/) | (observed) | pf1a p.27 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc1a-ps-gz)) |
| → implements | [Ruler function rho x](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/ruler-function/) | (observed) | pf1a p.28 Program R (u = rho t via SADD) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc1a-ps-gz)) |
| → implements | [Bitwise Boolean operations on integers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/bitwise-boolean-operations/) | (observed) | pf1a p.28 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/msc2020/) | [`05C85`](https://zbmath.org/classification/?q=cc%3A05C85) Graph algorithms (graph-theoretic aspects) | related | (observed) | code and label 'Graph algorithms (graph-theoretic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.27: Algorithm R computes the set of vertices reachable from Q in a simple digraph given by successor sets, a graph algorithm; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Graph algorithms (graph-theoretic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/acm-ccs-2012/) | `10002950.10003624.10003633.10010917` | related | (observed) | concept 'Mathematics of computing → Discrete mathematics → Graph theory → Graph algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.27: Algorithm R computes the set of vertices reachable from Q in a simple digraph given by successor sets, a graph algorithm; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: concept 'Mathematics of computing → Discrete mathematics → Graph theory → Graph algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/wikidata/) | [`Q1361526`](https://www.wikidata.org/wiki/Q1361526) | related | (observed) | Wikidata item 'reachability' (whether one vertex can be reached from another in a graph), enwiki sitelink en:Reachability, fetched from Special:EntityData rev 2534816986 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: computes reachability in a digraph with bit-set words; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q1361526 label 'reachability' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1a p.27 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/wikipedia/) | [`en:Reachability`](https://en.wikipedia.org/wiki/Reachability) | related | (observed) | enwiki sitelink of Wikidata Q1361526 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: computes reachability in a digraph with bit-set words; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Reachability re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1a p.27 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
