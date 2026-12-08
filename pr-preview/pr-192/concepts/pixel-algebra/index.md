# Pixel algebra on bitmaps (one-pixel shifts and custering)

> Whole-bitmap Boolean algebra with one-pixel shifts X^N, X^W, X^E, X^S, in which local pixel predicates such as edge detection ('custering') are single expressions.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/pixel-algebra/

Concept `pixel-algebra`, type technique.

# Pixel algebra on bitmaps (one-pixel shifts and custering)

Whole-bitmap Boolean algebra with one-pixel shifts X^N, X^W, X^E, X^S, in which local pixel predicates such as edge detection ('custering') are single expressions.

- **Record**: `pixel-algebra` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/pixel-algebra.toml))
- **Type**: technique
- **Aliases**: custering, bitmap shifts X^N X^W X^E X^S, king-neighbors, rook-neighbors

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf1a/7.1.3/), p. 40 (draft pagination); observed): Treat a raster as a bit matrix and operate on whole bitmaps: X^N, X^W, X^E, X^S are X shifted by one pixel so that each pixel sees its north, west, east, south neighbour (pf1a p.40, eq. (156)); shifts compose and commute (X^NE = (X^N)^E = (X^E)^N). Each pixel has four rook-neighbours (shared edge) and eight king-neighbours (shared corner).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc1a-ps-gz) p.40

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf1a/7.1.3/), p. 40 (draft pagination); observed): Symbolic expressions like X^N & (X^S | ~X^E) evaluate a local predicate at every pixel in parallel; the basis of 3x3 cellular automata.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc1a-ps-gz) p.40

### Results

- **formula** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf1a/7.1.3/), p. 40 (draft pagination); observed): Custering (Kirsch, Cahn, Ray and Urban 1957): custer(X) = X & ~(X^N & X^W & X^E & X^S) = X & (~X^N | ~X^W | ~X^E | ~X^S) keeps exactly the black pixels with a white rook-neighbour, i.e. the outline (eqs. (155)-(157), Fig. 15).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc1a-ps-gz) p.40

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf1a/7.1.3/) |
| defined | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4f1/7.1.3/) |
| defined | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [3x3 cellular automaton on a bitmap](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/cellular-automaton-3x3/) | (observed) | pf1a p.40 eq. (158) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc1a-ps-gz)) |
| → requires | [Bitwise Boolean operations on integers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/bitwise-boolean-operations/) | (observed) | pf1a p.40 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc1a-ps-gz)) |
| ← required by | [3x3 cellular automaton on a bitmap](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/cellular-automaton-3x3/) | (observed) | pf1a p.40 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:332`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/errata/#all4a-pre-ps-gz-332) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4a/) | p. 611, end of answer 173 | bibliography | Answer 173 adds a reference to J. Serra, Image Analysis and Mathematical Morphology (1982). | (observed) |
| [`all4a-pre.ps.gz:116`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/errata/#all4a-pre-ps-gz-116) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4a/) | p. 197, replacement for line 6 of exercise 173 | exercise | Line 6 of exercise 173 is replaced by definitions of two closure-type operators on a set X, via the closed supersets and the open subsets. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/msc2020/) | [`68U10`](https://zbmath.org/classification/?q=cc%3A68U10) Computing methodologies for image processing | related | (observed) | code and label 'Computing methodologies for image processing' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.39, p.40: Boolean algebra on bitmaps with one-pixel shifts X^N, X^W, X^E, X^S, expressing local image operations such as 'custering'; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Computing methodologies for image processing' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/acm-ccs-2012/) | `10010147.10010371.10010382.10010383` | related | (observed) | concept 'Computing methodologies → Computer graphics → Image manipulation → Image processing' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.39, p.40: Boolean algebra on bitmaps with one-pixel shifts X^N, X^W, X^E, X^S, expressing local image operations such as 'custering'; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: concept 'Computing methodologies → Computer graphics → Image manipulation → Image processing' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/wikidata/) | [`Q1992074`](https://www.wikidata.org/wiki/Q1992074) | related | (observed) | Wikidata item 'bit array' (array data structure that compactly stores bits), enwiki sitelink en:Bit_array, fetched from Special:EntityData rev 2574363751 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: operations on whole bitmaps; the item is bit arrays (bitmaps); second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q1992074 label 'bit array' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1a p.39, pf1a p.40 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/wikipedia/) | [`en:Bit_array`](https://en.wikipedia.org/wiki/Bit_array) | related | (observed) | enwiki sitelink of Wikidata Q1992074 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: operations on whole bitmaps; the item is bit arrays (bitmaps); second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Bit_array re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1a p.39, pf1a p.40 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
