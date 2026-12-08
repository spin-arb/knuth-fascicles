# Theorem J+ (jump-up at most doubles a BDD base)

> Moving one variable to the top of the order (k - 1 adjacent swaps) leaves a BDD base of m functions with fewer than m + 2B nodes, no worse than a single swap.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/theorem-7-1-4j-plus/

Concept `theorem-7-1-4j-plus`, type theorem.

# Theorem J+ (jump-up at most doubles a BDD base)

Moving one variable to the top of the order (k - 1 adjacent swaps) leaves a BDD base of m functions with fewer than m + 2B nodes, no worse than a single swap.

- **Record**: `theorem-7-1-4j-plus` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-1-4j-plus.toml))
- **Type**: theorem

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf1b/7.1.4/), p. 40 (draft pagination); observed): After a jump-up, B(f1^pi, ..., fm^pi) \< m + 2B(f1, ..., fm).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc1b-ps-gz) p.40
- **proof** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf1b/7.1.4/), p. 40 (draft pagination); observed): The extended truth table a1 a2 ... a(2^k) of a source becomes a1 a3 ... a(2^k - 1) a2 a4 ... a(2^k) (a sheep-and-goats permutation, 7.1.3-(81)); each new bead on level j comes from a bead on level j-1 and each old bead spawns at most two half-size beads, so b0' \<= m, bj' \<= 2b(j-1) for j \< k, and lower levels are unchanged.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc1b-ps-gz) p.40

### History

- **history** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf1b/7.1.4/), p. 41 (draft pagination); observed): B. Bollig, M. Lobbing and I. Wegener, Information Processing Letters 59 (1996), 233-239.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc1b-ps-gz) p.41

## Where it is treated

| How | Section |
|---|---|
| defined | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf1b/7.1.4/) |
| defined | `v4f1:7.1.4:thm-J-plus` (no unit record yet) |
| defined | `v4a:7.1.4:thm-J-plus` (no unit record yet) |
| defines (unit record) | v4a [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/v4a/7.1.4/) |
| defines (unit record) | v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/v4f1/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [Swapping adjacent levels of a BDD base (Rudell's swap in place)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/bdd-level-swap/) | (observed) | pf1b p.40 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc1b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/classifications/msc2020/) | [`68Q25`](https://zbmath.org/classification/?q=cc%3A68Q25) Analysis of algorithms and problem complexity | related | (observed) | code and label 'Analysis of algorithms and problem complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | related | (observed) | code and label 'Data structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/classifications/wikidata/) | [`Q864155`](https://www.wikidata.org/wiki/Q864155) | related | (observed) | Wikidata item 'binary decision diagram' (data structure), enwiki sitelink en:Binary_decision_diagram, fetched from Special:EntityData rev 2575499174 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: a BDD-size bound; the item is the data structure; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q864155 label 'binary decision diagram' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1b p.40 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/classifications/wikipedia/) | [`en:Binary_decision_diagram`](https://en.wikipedia.org/wiki/Binary_decision_diagram) | related | (observed) | enwiki sitelink of Wikidata Q864155 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: a BDD-size bound; the item is the data structure; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Binary_decision_diagram re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1b p.40 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
