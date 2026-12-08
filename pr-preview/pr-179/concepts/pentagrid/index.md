# Pentagrid (right-angled pentagon tiling of the hyperbolic plane)

> The tiling of the hyperbolic plane by right-angled regular pentagons, whose five neighbours of each cell are reached by shifts and successor/predecessor steps on negaFibonacci codes.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/pentagrid/

Concept `pentagrid`, type mathematical-object.

# Pentagrid (right-angled pentagon tiling of the hyperbolic plane)

The tiling of the hyperbolic plane by right-angled regular pentagons, whose five neighbours of each cell are reached by shifts and successor/predecessor steps on negaFibonacci codes.

- **Record**: `pentagrid` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/pentagrid.toml))
- **Type**: mathematical-object
- **Aliases**: {5,4} tiling, hyperbolic pentagrid, cells in the hyperbolic plane

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1a/7.1.3/), p. 35 (draft pagination); observed): The hyperbolic plane (Poincare disk view: lines are arcs meeting the rim at right angles; distance d(z, z') = ln(|1 - conj(z) z'| + |z - z'|) - ln(|1 - conj(z) z'| - |z - z'|)) is tiled by regular pentagons with 90-degree corners, each made of ten 36-45-90 triangles, four pentagons meeting at each vertex; the edge lines are pairwise ultraparallel or perpendicular, a grid in which each cell has five neighbours (pf1a p.35-37, Figs. 13-14).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz) p.35-37
- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1a/7.1.3/), p. 39 (draft pagination); observed): Codes are not unique (0^n = 0^s = 0, 1^w = 1^o = 1), so full names are pairs (alpha, y), each move adding to y a small increment delta(alpha) that depends only on the direction and on alpha (eq. (153), illustrated in (154)). Ignoring y gives a 'hyperbolic cylinder', a 5-regular multigraph on negaFibonacci codes (p.39).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz) p.39

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1a/7.1.3/), p. 38 (draft pagination); observed): Navigation (Margenstern; Herrmann and Margenstern 2003) with negaFibonacci codes: neighbours n, s, e, w, o of a cell with code alpha are alpha^n = alpha \>\> 2, alpha^s = alpha \<\< 2, alpha^e = (alpha^s)+ (successor), alpha^w = (alpha^s)- (predecessor) (eq. (150)); the 'other' neighbour is alpha^o = (alpha^n)+ if alpha is odd, (alpha^w)- if even (eq. (151)). Labelling any cell 0 with a clockwise n, e, s, w, o orientation gives consistent labels everywhere (exercise 160), e.g. the neighbourhood of 1000 (eq. (152)).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz) p.38

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1a/7.1.3/) |
| defined | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/v4f1/7.1.3/) |
| defined | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/v4a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [NegaFibonacci number system](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/negafibonacci-number-system/) | (observed) | pf1a p.38 eqs. (150)-(151) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz)) |
| ← approached by | [NegaFibonacci number system](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/negafibonacci-number-system/) | (observed) | pf1a p.38 eqs. (150)-(153) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf1a-facets-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/research/crosswalk/pf1a-facets-second-reader/) | `research/crosswalk/pf1a-facets-second-reader/` | 5 observation | 5 |
| [pf1a-bitwise](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/research/inventory/pf1a-bitwise/) | `research/inventory/pf1a-bitwise/` | 6 observation, 3 next, 1 obstruction | 9 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/classifications/msc2020/) | [`52C20`](https://zbmath.org/classification/?q=cc%3A52C20) Tilings in \(2\) dimensions (aspects of discrete geometry) | related | (observed) | code and label 'Tilings in \(2\) dimensions (aspects of discrete geometry)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.38: the pentagrid (right-angled regular pentagons tiling the hyperbolic plane), its cells coded by negaFibonacci codes; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Tilings in \(2\) dimensions (aspects of discrete geometry)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/classifications/msc2020/) | [`51M10`](https://zbmath.org/classification/?q=cc%3A51M10) Hyperbolic and elliptic geometries (general) and generalizations | related | (observed) | code and label 'Hyperbolic and elliptic geometries (general) and generalizations' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.38: the pentagrid (right-angled regular pentagons tiling the hyperbolic plane), its cells coded by negaFibonacci codes; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Hyperbolic and elliptic geometries (general) and generalizations' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/classifications/msc2020/) | [`05B45`](https://zbmath.org/classification/?q=cc%3A05B45) Combinatorial aspects of tessellation and tiling problems | related | (observed) | code and label 'Combinatorial aspects of tessellation and tiling problems' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.38: the pentagrid (right-angled regular pentagons tiling the hyperbolic plane), its cells coded by negaFibonacci codes; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Combinatorial aspects of tessellation and tiling problems' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/classifications/wikidata/) | [`Q7100400`](https://www.wikidata.org/wiki/Q7100400) | close match | (observed) | item Q7100400 'Order-4 pentagonal tiling', enwiki sitelink 'Order-4 pentagonal tiling', read in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.38: the pentagrid (right-angled regular pentagons tiling the hyperbolic plane), its cells coded by negaFibonacci codes; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: Wikidata Query Service 2026-12-04: the English Wikipedia article 'Order-4 pentagonal tiling' is about Q7100400 ('Order-4 pentagonal tiling') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/classifications/wikipedia/) | [`en:Order-4_pentagonal_tiling`](https://en.wikipedia.org/wiki/Order-4_pentagonal_tiling) | close match | (observed) | 'Order-4 pentagonal tiling' is the enwiki sitelink of Q7100400 in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)) (the Wikipedia API refused this run); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.38: the pentagrid (right-angled regular pentagons tiling the hyperbolic plane), its cells coded by negaFibonacci codes; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
