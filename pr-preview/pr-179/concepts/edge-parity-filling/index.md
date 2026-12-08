# Filling contours from horizontal edge vectors

> Representing a digitized region by its horizontal edges, one bit vector per row, and recovering the filled bitmap as running XORs of those vectors.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/edge-parity-filling/

Concept `edge-parity-filling`, type technique.

# Filling contours from horizontal edge vectors

Representing a digitized region by its horizontal edges, one bit vector per row, and recovering the filled bitmap as running XORs of those vectors.

- **Record**: `edge-parity-filling` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/edge-parity-filling.toml))
- **Type**: technique
- **Aliases**: even-odd fill, H vectors, edge-transition filling

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1a/7.1.3/), p. 44 (draft pagination); observed): Work with pixel edges rather than pixels (pf1a p.44-45). Digitize a closed curve z(t) by round(z(t)) = (floor(x(t) + 1/2), floor(y(t) + 1/2)) (eq. (164)); after a slight perturbation the path runs along pixel edges and a pixel is inside iff its centre is inside the curve (Jordan curve theorem).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz) p.44-45

### Results

- **formula** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1a/7.1.3/), p. 45 (draft pagination); observed): Store only horizontal edges as bit vectors H(y), one per row. Then H = B ^ B' where B' is the bitmap shifted by one row (eq. (166)), and conversely each row of the filled bitmap is a running XOR: B(y) = H(ymax) ^ H(ymax - 1) ^ ... ^ H(y+1) = H(ymin) ^ ... ^ H(y) (eq. (167)); the XOR of all H vectors is zero. Vertical edge vectors are redundant. Several contours superimposed toggle pixels at each crossing, giving even-odd fill (Fig. 18). Example: the ellipse (x/20)^2 + (y/10)^2 = 1 (eq. (165)).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz) p.45, p.44

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1a/7.1.3/) |
| defined | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/v4f1/7.1.3/) |
| defined | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/v4a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Algorithm 7.1.3T (Three-register algorithm for conics)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/algorithm-7-1-3t/) | (observed) | pf1a p.47 (moves of Algorithm T toggle H bits) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz)) |
| ← implemented by | [Algorithm 7.1.3T (Three-register algorithm for conics)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/algorithm-7-1-3t/) | (observed) | pf1a p.47 (H(y) update on horizontal moves) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz)) |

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
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/classifications/msc2020/) | [`68U05`](https://zbmath.org/classification/?q=cc%3A68U05) Computer graphics; computational geometry (digital and algorithmic aspects) | related | (observed) | code and label 'Computer graphics; computational geometry (digital and algorithmic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.44, p.45: filling contours by working with the edges between pixels rather than the pixels, with the Jordan curve theorem cited for inside and outside; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Computer graphics; computational geometry (digital and algorithmic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/classifications/acm-ccs-2012/) | `10010147.10010371.10010372.10010373` | related | (observed) | concept 'Computing methodologies → Computer graphics → Rendering → Rasterization' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.44, p.45: filling contours by working with the edges between pixels rather than the pixels, with the Jordan curve theorem cited for inside and outside; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: concept 'Computing methodologies → Computer graphics → Rendering → Rasterization' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/classifications/wikidata/) | [`Q260928`](https://www.wikidata.org/wiki/Q260928) | related | (observed) | item Q260928 'Jordan curve theorem', enwiki sitelink 'Jordan curve theorem', read in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.44: the Jordan curve theorem is cited where pixel edges and inside/outside are introduced; association only; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: Wikidata Query Service 2026-12-04: the English Wikipedia article 'Jordan curve theorem' is about Q260928 ('Jordan curve theorem') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/classifications/wikipedia/) | [`en:Jordan_curve_theorem`](https://en.wikipedia.org/wiki/Jordan_curve_theorem) | related | (observed) | 'Jordan curve theorem' is the enwiki sitelink of Q260928 in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)) (the Wikipedia API refused this run); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.44: the Jordan curve theorem is cited where pixel edges and inside/outside are introduced; association only; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
