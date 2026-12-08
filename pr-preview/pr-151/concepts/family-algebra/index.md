# Family algebra (join, meet, delta of set families)

> Operations on finite families of finite sets that ZDDs implement: union, intersection, difference and symmetric difference (OR, AND, BUTNOT, XOR on ZDDs) and three new constructions, join {a union b}, meet {a intersect b} and delta {a xor b}, with the empty family, the unit family {emptyset} and the

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/concepts/family-algebra/

Concept `family-algebra`, type notation.

# Family algebra (join, meet, delta of set families)

Operations on finite families of finite sets that ZDDs implement: union, intersection, difference and symmetric difference (OR, AND, BUTNOT, XOR on ZDDs) and three new constructions, join {a union b}, meet {a intersect b} and delta {a xor b}, with the empty family, the unit family {emptyset} and the elementary families e_j.

- **Record**: `family-algebra` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/family-algebra.toml))
- **Type**: notation
- **Aliases**: join, meet, delta, e_j, orthogonal families

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/works/pf1b/) [§7.1.4, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/works/pf1b/7.1.4/exercises/), p. 70 (draft pagination); observed): Empty family (ZDD FALSE), unit family {emptyset} (ZDD TRUE), elementary families e_j = {{j}} (a node branching on j with LO = FALSE, HI = TRUE); union, intersection, difference, symmetric difference via OR, AND, BUTNOT, XOR; join f join g = {a union b}, meet {a intersect b}, delta {a symmetric-difference b}, all commutative and associative (exercise 203).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/sources/#src-fasc1b-ps-gz) p.70

### Examples

- **example** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/works/pf1b/7.1.4/), p. 51 (draft pagination); observed): A five-letter word as a set of letter-position variables, written f1 join u2 join n3 join n4 join y5, replaces a 130-variable minterm; family algebra builds collections of words and fragments (exercise 222).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/sources/#src-fasc1b-ps-gz) p.51
- **example** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/works/pf1b/7.1.4/), p. 53 (draft pagination); observed): The minimal solutions 100 and 011 of x1 OR (x2 AND x3) are written e1 and e2 join e3.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/sources/#src-fasc1b-ps-gz) p.53

## Where it is treated

| How | Section |
|---|---|
| defined | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/works/pf1b/7.1.4/) |
| defines (unit record) | v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/works/v4f1/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Zero-suppressed decision diagram (ZDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/concepts/zero-suppressed-decision-diagram/) | (observed) | pf1b p.51 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/sources/#src-fasc1b-ps-gz)) |
| ← required by | [Prime implicants as a ZDD family](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/concepts/prime-implicant/) | (observed) | pf1b p.53 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/sources/#src-fasc1b-ps-gz)) |
| ← required by | [Zero-suppressed decision diagram (ZDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/concepts/zero-suppressed-decision-diagram/) | (observed) | pf1b p.51 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/sources/#src-fasc1b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:458`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/errata/#all4a-pre-ps-gz-458) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/works/v4a/) | p. 826, new entry to follow `elementary family' | index | A new entry for the universal family (all subsets of a given universe) follows the elementary family. | (observed) |
| [`all4a-pre.ps.gz:459`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/errata/#all4a-pre-ps-gz-459) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/works/v4a/) | p. 826, line -6 or -7 (for the minimal elements) | index | The arrow symbol in the minimal-elements entry of the index to notations is corrected. | (observed) |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/classifications/msc2020/) | [`05A18`](https://zbmath.org/classification/?q=cc%3A05A18) Partitions of sets | related | (provisional) | code and label 'Partitions of sets' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 disputes the scope: 05A18 covers partitions of a set into blocks, while family algebra is the algebra of families of subsets (union, join, meet, delta), which are not partitions; no narrower 05 code was found in the file, so no replacement is proposed ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)); left provisional; further reading 2026-12-08, [`research/crosswalk/prefascicle-corrections-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader:) code and label 'Partitions of sets' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); read on pf1b ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/sources/#src-fasc1b-ps-gz), sha256 f48aa27b…, digest checked) exercise 203; exercise 260: not confirmed: family algebra (exercise 203: join, meet, delta on families of subsets) is not about partitions of sets; pf1b's set partitions appear only as one family studied by ZDDs (exercise 260); this reader concurs with the 2026-12-07 dispute and finds no SKOS relation weaker than relatedMatch to correct to; left provisional |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | related | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
