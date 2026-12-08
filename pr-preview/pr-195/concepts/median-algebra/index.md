# Median algebras and the median operation

> The ternary median <xyz> = (x AND y) OR (y AND z) OR (x AND z); a median algebra is any set with a ternary operation obeying the majority, commutative and associative laws, and then every identity true for bits is true in all median algebras.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/median-algebra/

Concept `median-algebra`, type mathematical-object.

# Median algebras and the median operation

The ternary median <xyz> = (x AND y) OR (y AND z) OR (x AND z); a median algebra is any set with a ternary operation obeying the majority, commutative and associative laws, and then every identity true for bits is true in all median algebras.

- **Record**: `median-algebra` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/median-algebra.toml))
- **Type**: mathematical-object
- **Aliases**: median, majority function, <xyz>, zero-one principle for medians, interval [u..v], ideal of a median algebra

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0b/7.1.1/), p. 16 (draft pagination); observed): \<xyz\> = (x AND y) OR (y AND z) OR (x AND z) = (x OR y) AND (y OR z) AND (x OR z) (43); for ordered values with AND = min and OR = max it is the middle value (44); x AND y = \<x0y\> and x OR y = \<x1y\> (45).
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0b-ps-gz) p.16-17
- **definition** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0b/7.1.1/), p. 19 (draft pagination); observed): A median algebra is a set with a ternary operation satisfying \<xxy\> = x (50), full commutativity (51) and \<xw\<ywz\>\> = \<\<xwy\>wz\> (52). These imply the distributive laws \<\<xyz\>uv\> = \<x\<yuv\>\<zuv\>\> (53) and \<\<xyz\>uv\> = \<\<xuv\>\<yuv\>\<zuv\>\> (54) (exercises 75, 76), of which (52) is a special case; (55) \<\<xyz\>yz\> = \<xyz\>.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0b-ps-gz) p.19
- **definition** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0b/7.1.1/), p. 19 (draft pagination); observed): An ideal C satisfies \<xyz\> in C for x, y in C and any z (56); the interval \[u..v\] is {\<xuv\> : x in M} (57).
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0b-ps-gz) p.19

### Results

- **theorem** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0b/7.1.1/), p. 22 (draft pagination); observed): Zero-one principle: every median algebra is represented by labels (bit vectors with componentwise median), so an identity in \<xyz\> follows from (50)-(52) iff it holds for bits; e.g. \<xw\<ywz\>\> = \<\<xwy\>wz\> = \<xwywz\> (64), a median of five.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0b-ps-gz) p.22
- **formula** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0b/7.1.1/), p. 21 (draft pagination); observed): If u-v is an edge, x -\> \<xuv\> is a homomorphism onto the two-element interval, f(\<xyz\>) = \<f(x)f(y)f(z)\> by (54) (62); projecting on every edge gives the labels.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0b-ps-gz) p.21

### Cost and measurements

- **data** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0b/7.1.1/), p. 19 (draft pagination); observed): Checked on bits exhaustively: (50)-(55), (64), (65) for s \<= 6 and (67) for m = 2, 3.
  Evidence: [`research/inventory/pf0b-boolean-basics/data/readback-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/data/readback-output.txt) (tools/readback.py); second reading 2026-12-08: (50)-(55), (64), (65) for s <= 6 and (67) for m <= 4 re-read on pp.19-22 and checked on bits ([`research/verify/pf0b-content-second-reader/data/readback2-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0b-content-second-reader/data/readback2-output.txt))

## Where it is treated

| How | Section |
|---|---|
| defined | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0b/7.1.1/) |
| defined | v4f0 [§7.1.1 Boolean basics (with the opening of Section 7.1)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f0/7.1.1/) |
| defined | v4a [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4a/7.1.1/) |
| occurs | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf7a/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Lemma M (intervals of a median algebra)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/lemma-7-1-1m/) | (observed) | pf0b p.19 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0b-ps-gz)) |
| ← required by | [Connected row convex (CRC) constraint](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/connected-row-convex-constraint/) | (observed) | pf7a p.85: closure under the median operation <xyz> ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc7a-ps-gz)) |
| ← required by | [Lemma M (intervals of a median algebra)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/lemma-7-1-1m/) | (observed) | pf0b p.19 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0b-ps-gz)) |
| ← required by | [Median graphs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/median-graph/) | (observed) | pf0b p.20 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0b-ps-gz)) |
| ← generalised by | [Near-unanimity (NU) operation and its weakenings](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/near-unanimity-operation/) | (provisional) | judgement: the median <xyz> is a ternary NU (majority) operation; pf7a p.103 contrasts NU's 'majority' with Maltsev's 'minority' |
| ← required by | [Theorem P (Post: monotone self-dual functions are median compositions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/theorem-7-1-1p/) | (observed) | pf0b p.17 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0b-ps-gz)) |
| ← required by | [Theorem S (Schaefer: 2CNF functions are median-closed)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/theorem-7-1-1s/) | (observed) | pf0b p.26 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0b-ps-gz)) |
| ← required by | [Threshold functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/threshold-function/) | (observed) | pf0b p.29 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f0.textxt:40`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/errata/#err4f0-textxt-40) | [v4f0](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f0/) | p. 62, {(not an error)} | wording | New bracketed note explaining the pun on co-medians that the index records as resisted on this page. | (observed) |
| [`err4f0.textxt:41`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/errata/#err4f0-textxt-41) | [v4f0](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f0/) | p. 63, lines 16 and 17 | wording | Rephrases a conditional clause ("if that was our preference" becomes "if we wanted to"). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [pf0b-boolean-basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/inventory/pf0b-boolean-basics/) | `research/inventory/pf0b-boolean-basics/` | 6 observation, 4 next, 2 operation | 12 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |
| [pf0b-content-second-reader](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/verify/pf0b-content-second-reader/) | `research/verify/pf0b-content-second-reader/` | 3 observation | 5 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/msc2020/) | [`08A62`](https://zbmath.org/classification/?q=cc%3A08A62) Finitary algebras | related | (observed) | code and label 'Finitary algebras' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Finitary algebras' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | related | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Boolean functions' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikidata/) | [`Q6806108`](https://www.wikidata.org/wiki/Q6806108) | exact match | (observed) | Wikidata item 'median algebra' (algebraic triple product generalising the algebraic properties of the majority function), enwiki sitelink en:Median_algebra, fetched from Special:EntityData rev 2573647136 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: the item is median algebras; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q6806108 label 'median algebra' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf0b p.17, pf0b p.19 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikipedia/) | [`en:Median_algebra`](https://en.wikipedia.org/wiki/Median_algebra) | exact match | (observed) | enwiki sitelink of Wikidata Q6806108 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: the item is median algebras; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Median_algebra re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf0b p.17, pf0b p.19 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikidata/) | [`Q1053304`](https://www.wikidata.org/wiki/Q1053304) | related | (observed) | Wikidata item 'majority function' (boolean function), enwiki sitelink en:Majority_function, fetched from Special:EntityData rev 2574347421 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: the ternary median of bits is the 3-input majority function; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q1053304 label 'majority function' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf0b p.17, pf0b p.19 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikipedia/) | [`en:Majority_function`](https://en.wikipedia.org/wiki/Majority_function) | related | (observed) | enwiki sitelink of Wikidata Q1053304 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: the ternary median of bits is the 3-input majority function; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Majority_function re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf0b p.17, pf0b p.19 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
