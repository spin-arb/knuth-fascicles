# Theorem Y (any product bit with one constant operand has small BDDs)

> For every constant (a_m..a1)_2 and every bit position p, the BDD and QDD of bit p of a x (x_n..x1)_2 have fewer than 3 x 2^(n/2) nodes; so Theorem X is tight up to a constant factor.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/theorem-7-1-4y/

Concept `theorem-7-1-4y`, type theorem.

# Theorem Y (any product bit with one constant operand has small BDDs)

For every constant (a_m..a1)_2 and every bit position p, the BDD and QDD of bit p of a x (x_n..x1)_2 have fewer than 3 x 2^(n/2) nodes; so Theorem X is tight up to a constant factor.

- **Record**: `theorem-7-1-4y` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-1-4y.toml))
- **Type**: theorem

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf1b/7.1.4/), p. 46 (draft pagination); observed): For all constants a and all p, the BDD and QDD of Z^(p)_{m,n}(a1..am, x1..xn) have fewer than 3 x 2^(n/2) nodes (read on the page image).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc1b-ps-gz) p.46
- **proof** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf1b/7.1.4/), p. 46 (draft pagination); observed): Exercise 180 shows qk \<= 2^(n+1-k); combine with qk \<= 2^k.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc1b-ps-gz) p.46

## Where it is treated

| How | Section |
|---|---|
| defined | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf1b/7.1.4/) |
| defined | `v4f1:7.1.4:thm-Y` (no unit record yet) |
| defined | `v4a:7.1.4:thm-Y` (no unit record yet) |
| defines (unit record) | v4a [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4a/7.1.4/) |
| defines (unit record) | v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f1/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [Binary decision diagram (BDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/binary-decision-diagram/) | (observed) | pf1b p.46 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc1b-ps-gz)) |
| → requires | [Quasi-BDD (QDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/quasi-bdd/) | (observed) | pf1b p.46 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc1b-ps-gz)) |
| ← required by | [Corollary Y (BDD base of all product bits)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/corollary-7-1-4y/) | (observed) | pf1b p.47 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc1b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`68Q06`](https://zbmath.org/classification/?q=cc%3A68Q06) Networks and circuits as models of computation; circuit complexity | related | (observed) | code and label 'Networks and circuits as models of computation; circuit complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`68Q25`](https://zbmath.org/classification/?q=cc%3A68Q25) Analysis of algorithms and problem complexity | related | (observed) | code and label 'Analysis of algorithms and problem complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikidata/) | [`Q864155`](https://www.wikidata.org/wiki/Q864155) | related | (observed) | Wikidata item 'binary decision diagram' (data structure), enwiki sitelink en:Binary_decision_diagram, fetched from Special:EntityData rev 2575499174 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: a BDD-size bound; the item is the data structure; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q864155 label 'binary decision diagram' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1b p.46 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikipedia/) | [`en:Binary_decision_diagram`](https://en.wikipedia.org/wiki/Binary_decision_diagram) | related | (observed) | enwiki sitelink of Wikidata Q864155 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: a BDD-size bound; the item is the data structure; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Binary_decision_diagram re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1b p.46 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
