# Bead (of a truth table)

> A truth table of order n (a binary string of length 2^n) that is not a square alpha alpha; every truth table is a power of a unique bead, its root, and a Boolean function's beads, the bead-valued subtables of its truth table, are exactly the nodes of its BDD.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/truth-table-bead/

Concept `truth-table-bead`, type mathematical-object.

# Bead (of a truth table)

A truth table of order n (a binary string of length 2^n) that is not a square alpha alpha; every truth table is a power of a unique bead, its root, and a Boolean function's beads, the bead-valued subtables of its truth table, are exactly the nodes of its BDD.

- **Record**: `truth-table-bead` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/truth-table-bead.toml))
- **Type**: mathematical-object
- **Aliases**: bead, primitive string of length 2^n

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/7.1.4/), p. 2 (draft pagination); observed): Order-n truth table: f(0..0), f(0..01), ..., f(1..1) as a string of length 2^n. A bead of order n is such a string that is not of the form alpha alpha (a 'primitive string of length 2^n'). Order 0 beads: 0 and 1; order 1: 01 and 10.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc1b-ps-gz) p.2
- **definition** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/7.1.4/), p. 2 (draft pagination); observed): Subtables: tau = tau0 tau1 with tau0, tau1 representing f(0, x2..xn) and f(1, x2..xn) (the subfunctions); subtables of subtables are subtables and tau is its own; there are 2^k subtables of order n-k. The beads of f are its subtables that are beads; for \<x1x2x3\> (truth table 00010111) they are {00010111, 0001, 0111, 01, 0, 1} (eq. (4)).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc1b-ps-gz) p.2

### Results

- **theorem** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/7.1.4/), p. 2 (draft pagination); observed): Every truth table tau is a power of a unique bead (its root): if tau is not a bead it is a square tau' tau', and by induction tau' = beta^k, so tau = beta^(2k) with k a power of 2.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc1b-ps-gz) p.2
- **formula** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/7.1.4/), p. 2 (draft pagination); observed): There are 2^(2^n) - 2^(2^(n-1)) beads of order n for n \> 0; the 12 beads of order 2 are the truth tables of the functions f(x1, x2) that depend on x1 (eq. (3)).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc1b-ps-gz) p.2; recomputed by [`research/inventory/pf1b-bdd/tools/verify_numbers.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/tools/verify_numbers.py) (line 'number of beads of order 2')
- **formula** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/7.1.4/), p. 31 (draft pagination); observed): Profile bound: bk, the number of beads of order n-k, is at most 2^k and at most 2^(2^(n-k)) - 2^(2^(n-k-1)) (eqs. (75)-(76)).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc1b-ps-gz) p.31

## Where it is treated

| How | Section |
|---|---|
| defined | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/7.1.4/) |
| defined | v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4f1/7.1.4/) |
| defined | v4a [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4a/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← required by | [Profile and quasi-profile of a BDD](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/bdd-profile/) | (observed) | pf1b p.31 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc1b-ps-gz)) |
| ← required by | [Binary decision diagram (BDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/binary-decision-diagram/) | (observed) | pf1b p.3 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc1b-ps-gz)) |
| ← required by | [Zead](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/zead/) | (observed) | pf1b p.48 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc1b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [pf1b-bdd](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/inventory/pf1b-bdd/) | `research/inventory/pf1b-bdd/` | 9 observation, 4 next, 1 obstruction | 5 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | related | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/msc2020/) | [`68R15`](https://zbmath.org/classification/?q=cc%3A68R15) Combinatorics on words | related | (observed) | code and label 'Combinatorics on words' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/wikidata/) | [`Q219079`](https://www.wikidata.org/wiki/Q219079) | broader external class | (provisional) | Wikidata item 'truth table' (Mathematical table used in logic), enwiki sitelink en:Truth_table, fetched from Special:EntityData rev 2520270791 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: a bead is a kind of truth table string; the item is truth tables; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q219079 label 'truth table' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1b p.2 (data/probe.txt); match corrected from relatedMatch to broadMatch: the record defines a bead as a truth table of order n that is not a square (pf1b p.2), so truth tables are a superclass the record names; broadMatch holds where relatedMatch was written; one reader for the correction, so still provisional; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/wikipedia/) | [`en:Truth_table`](https://en.wikipedia.org/wiki/Truth_table) | broader external class | (provisional) | enwiki sitelink of Wikidata Q219079 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: a bead is a kind of truth table string; the item is truth tables; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Truth_table re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1b p.2 (data/probe.txt); match corrected from relatedMatch to broadMatch: the record defines a bead as a truth table of order n that is not a square (pf1b p.2), so truth tables are a superclass the record names; broadMatch holds where relatedMatch was written; one reader for the correction, so still provisional; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
