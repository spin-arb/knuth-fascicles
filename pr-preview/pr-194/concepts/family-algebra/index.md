# Family algebra (join, meet, delta of set families)

> Operations on finite families of finite sets that ZDDs implement: union, intersection, difference and symmetric difference (OR, AND, BUTNOT, XOR on ZDDs) and three new constructions, join {a union b}, meet {a intersect b} and delta {a xor b}, with the empty family, the unit family {emptyset} and the

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/family-algebra/

Concept `family-algebra`, type notation.

# Family algebra (join, meet, delta of set families)

Operations on finite families of finite sets that ZDDs implement: union, intersection, difference and symmetric difference (OR, AND, BUTNOT, XOR on ZDDs) and three new constructions, join {a union b}, meet {a intersect b} and delta {a xor b}, with the empty family, the unit family {emptyset} and the elementary families e_j.

- **Record**: `family-algebra` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/family-algebra.toml))
- **Type**: notation
- **Aliases**: join, meet, delta, e_j, orthogonal families

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1b/) [§7.1.4, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1b/7.1.4/exercises/), p. 70 (draft pagination); observed): Empty family (ZDD FALSE), unit family {emptyset} (ZDD TRUE), elementary families e_j = {{j}} (a node branching on j with LO = FALSE, HI = TRUE); union, intersection, difference, symmetric difference via OR, AND, BUTNOT, XOR; join f join g = {a union b}, meet {a intersect b}, delta {a symmetric-difference b}, all commutative and associative (exercise 203).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1b-ps-gz) p.70

### Examples

- **example** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1b/7.1.4/), p. 51 (draft pagination); observed): A five-letter word as a set of letter-position variables, written f1 join u2 join n3 join n4 join y5, replaces a 130-variable minterm; family algebra builds collections of words and fragments (exercise 222).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1b-ps-gz) p.51
- **example** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1b/7.1.4/), p. 53 (draft pagination); observed): The minimal solutions 100 and 011 of x1 OR (x2 AND x3) are written e1 and e2 join e3.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1b-ps-gz) p.53

## Where it is treated

| How | Section |
|---|---|
| defined | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1b/7.1.4/) |
| defined | v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4f1/7.1.4/) |
| defined | v4a [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4a/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Zero-suppressed decision diagram (ZDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/zero-suppressed-decision-diagram/) | (observed) | pf1b p.51 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1b-ps-gz)) |
| ← required by | [Prime implicants as a ZDD family](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/prime-implicant/) | (observed) | pf1b p.53 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1b-ps-gz)) |
| ← required by | [Zero-suppressed decision diagram (ZDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/zero-suppressed-decision-diagram/) | (observed) | pf1b p.51 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:458`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/errata/#all4a-pre-ps-gz-458) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4a/) | p. 826, new entry to follow `elementary family' | index | A new entry for the universal family (all subsets of a given universe) follows the elementary family. | (observed) |
| [`all4a-pre.ps.gz:459`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/errata/#all4a-pre-ps-gz-459) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4a/) | p. 826, line -6 or -7 (for the minimal elements) | index | The arrow symbol in the minimal-elements entry of the index to notations is corrected. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | related | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/wikidata/) | [`Q8069463`](https://www.wikidata.org/wiki/Q8069463) | related | (observed) | Wikidata item 'Zero-suppressed decision diagram' (kind of binary decision diagram), enwiki sitelink en:Zero-suppressed_decision_diagram, fetched from Special:EntityData rev 2568977732 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: the operations ZDDs implement; the item is the ZDD; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q8069463 label 'Zero-suppressed decision diagram' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1b p.49, pf1b p.51 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/wikipedia/) | [`en:Zero-suppressed_decision_diagram`](https://en.wikipedia.org/wiki/Zero-suppressed_decision_diagram) | related | (observed) | enwiki sitelink of Wikidata Q8069463 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: the operations ZDDs implement; the item is the ZDD; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Zero-suppressed_decision_diagram re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1b p.49, pf1b p.51 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/wikidata/) | [`Q739925`](https://www.wikidata.org/wiki/Q739925) | related | (observed) | Wikidata item 'family of sets' (collection of some of the subsets of a set; collection of any sets whatsoever), enwiki sitelink en:Family_of_sets, fetched from Special:EntityData rev 2577728869 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: operations on families of sets; the item is families of sets; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q739925 label 'family of sets' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1b p.49, pf1b p.51 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/wikipedia/) | [`en:Family_of_sets`](https://en.wikipedia.org/wiki/Family_of_sets) | related | (observed) | enwiki sitelink of Wikidata Q739925 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: operations on families of sets; the item is families of sets; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Family_of_sets re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1b p.49, pf1b p.51 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
