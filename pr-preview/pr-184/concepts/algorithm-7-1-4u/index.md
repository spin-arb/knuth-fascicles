# Algorithm U (Unique table lookup)

> UNIQUE(v, p, q): returns p if p = q, else the existing node (xv ? p : q) found in xv's unique table, else a newly created and registered node; the primitive that keeps a BDD base reduced.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/concepts/algorithm-7-1-4u/

Concept `algorithm-7-1-4u`, type algorithm.

# Algorithm U (Unique table lookup)

UNIQUE(v, p, q): returns p if p = q, else the existing node (xv ? p : q) found in xv's unique table, else a newly created and registered node; the primitive that keeps a BDD base reduced.

- **Record**: `algorithm-7-1-4u` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-1-4u.toml))
- **Type**: algorithm
- **Aliases**: UNIQUE(v, p, q), find-or-add

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf1b/7.1.4/), p. 25 (draft pagination); observed): Given v and nodes p, q of variable rank greater than v, return a node representing (xv ? p : q), adding one only if it was absent.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc1b-ps-gz) p.25

### How it works

- **method** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf1b/7.1.4/), p. 25 (draft pagination); observed): U1: if p = q return p. U2: search xv's unique table with key (p, q) and return a hit. U3: allocate r with V = v, LO = p, HI = q, insert it under (p, q), return r.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc1b-ps-gz) p.25

### Cost and measurements

- **cost** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf1b/7.1.4/), p. 25 (draft pagination); observed): The infrastructure behind it (table sizing, resizing as the base grows or shrinks, garbage collection) makes (55) plus Algorithm U about ten times longer to implement than Algorithm S.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc1b-ps-gz) p.25

## Where it is treated

| How | Section |
|---|---|
| defined | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf1b/7.1.4/) |
| defined | `v4f1:7.1.4:alg-U` (no unit record yet) |
| defined | `v4a:7.1.4:alg-U` (no unit record yet) |
| defines (unit record) | v4a [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/v4a/7.1.4/) |
| defines (unit record) | v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/v4f1/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [Unique table](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/concepts/unique-table/) | (observed) | pf1b p.25 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc1b-ps-gz)) |
| ← required by | [Top-down BDD synthesis with memoization (AND(f, g) and its kin)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/concepts/bdd-synthesis-recursion/) | (observed) | pf1b p.24 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc1b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | related | (observed) | code and label 'Data structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/classifications/msc2020/) | [`68P10`](https://zbmath.org/classification/?q=cc%3A68P10) Searching and sorting | related | (observed) | code and label 'Searching and sorting' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/classifications/wikidata/) | [`Q864155`](https://www.wikidata.org/wiki/Q864155) | related | (observed) | Wikidata item 'binary decision diagram' (data structure), enwiki sitelink en:Binary_decision_diagram, fetched from Special:EntityData rev 2575499174 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: the unique-table lookup of a BDD package; the item is the data structure; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q864155 label 'binary decision diagram' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1b p.24 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/classifications/wikipedia/) | [`en:Binary_decision_diagram`](https://en.wikipedia.org/wiki/Binary_decision_diagram) | related | (observed) | enwiki sitelink of Wikidata Q864155 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: the unique-table lookup of a BDD package; the item is the data structure; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Binary_decision_diagram re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1b p.24 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
