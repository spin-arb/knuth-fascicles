# Algorithm S (Breadth-first synthesis of BDDs)

> Replaces the top two BDDs f, g on a sequential stack by the BDD of f op g for any of the 16 binary operators, building meld templates level by level with a small per-level hash table and then reducing them bottom-up in place, using about sixteen bytes per node of the meld.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/algorithm-7-1-4s/

Concept `algorithm-7-1-4s`, type algorithm.

# Algorithm S (Breadth-first synthesis of BDDs)

Replaces the top two BDDs f, g on a sequential stack by the BDD of f op g for any of the 16 binary operators, building meld templates level by level with a small per-level hash table and then reducing them bottom-up in place, using about sixteen bytes per node of the meld.

- **Record**: `algorithm-7-1-4s` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-1-4s.toml))
- **Type**: algorithm
- **Aliases**: breadth-first BDD synthesis, BDD calculator engine

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1b/7.1.4/), p. 18 (draft pagination); observed): Pool layout: f in \[f0..g0), g in \[g0..NTOP), free space above, templates (L, H, LEFT, RIGHT; two node-widths each) growing down from POOLSIZE. op is the operator's 4-bit truth table (op = 6 gives XOR, op = 1 AND). Result: the BDD of f op g in \[f0..NTOP). Inputs have s = B+(f) and s' = B+(g) instructions, where B+(f) = B(f) + \[f identically 1\] (eq. (40)), and V of both sinks is vmax + 1 (eq. (42)).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1b-ps-gz) p.18

### How it works

- **method** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1b/7.1.4/), p. 19 (draft pagination); observed): Phase one builds a template for every relevant meld alpha meld alpha' with LEFT = alpha, RIGHT = alpha', L/H pointing to the child templates (eq. (43)); find_level(f, g) returns the level of the meld's root, or the constant value when op makes the result obvious (subroutine (46)), so no template is made for it. Phase two reduces templates bottom-up as in Algorithm R, turning them into the form (44) with clone addresses, and emits the result nodes on the stack.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1b-ps-gz) p.19
- **method** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1b/7.1.4/), p. 20 (draft pagination); observed): Level-at-a-time hashing: before building level l, the number Nl of requests is known, so 2^b slots, b = ceil(lg Nl), are allocated at the top of free space and templates are chained there (make_template, (47), with multiplicative hash 314159257f + 271828171g); breadth-first order improves locality and outputs nodes grouped by variable.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1b-ps-gz) p.20

### Cost and measurements

- **cost** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1b/7.1.4/), p. 18 (draft pagination); observed): Working space O(B(f meld g)), about sixteen bytes per meld node; worst-case time and space O(B(f meld g)) are also attainable by bucket sorting (exercise 72); bounds checks NTOP \<= TBOT are added in exercise 69.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1b-ps-gz) p.18
- **data** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1b/7.1.4/), p. 22 (draft pagination); observed): Builds mu6 (103,924 nodes) in about 4.8 million mems and mu7 (155,207,320 nodes) in 6.7 billion mems.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1b-ps-gz) p.22
- **data** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1b/7.1.4/), p. 43 (draft pagination); observed): From alphabetic state order the USA independent-set BDD (306,214 nodes) takes about 380 megamems with Algorithm S versus about 565 with (55) and Algorithm U.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1b-ps-gz) p.43

### Limitations

- **limitation** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1b/7.1.4/), p. 22 (draft pagination); observed): Operands must be disjoint BDDs and are destroyed; for overlapping functions kept for reuse a BDD base with Algorithm U is needed.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1b-ps-gz) p.22

## Where it is treated

| How | Section |
|---|---|
| defined | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1b/7.1.4/) |
| defined | `v4f1:7.1.4:alg-S` (no unit record yet) |
| defined | `v4a:7.1.4:alg-S` (no unit record yet) |
| defines (unit record) | v4a [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4a/7.1.4/) |
| defines (unit record) | v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4f1/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [Melding of BDDs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/bdd-melding/) | (observed) | pf1b p.19 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1b-ps-gz)) |
| → variant-of | [Algorithm R (Reduction to a BDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/algorithm-7-1-4r/) | (observed) | pf1b p.19 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1b-ps-gz)) |
| ← exemplified by | [Monotone-function function mu_n](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/monotone-function-function/) | (observed) | pf1b p.21 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | related | (observed) | code and label 'Data structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/msc2020/) | [`68W40`](https://zbmath.org/classification/?q=cc%3A68W40) Analysis of algorithms | related | (observed) | code and label 'Analysis of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/acm-ccs-2012/) | `10003752.10003809.10010031` | related | (observed) | concept 'Theory of computation → Design and analysis of algorithms → Data structures design and analysis' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): concept and path 'Theory of computation → Design and analysis of algorithms → Data structures design and analysis' re-read in the pinned acm_ccs2012-1626988337597.xml (sha256 49f791172553…, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/wikidata/) | [`Q864155`](https://www.wikidata.org/wiki/Q864155) | related | (observed) | Wikidata item 'binary decision diagram' (data structure), enwiki sitelink en:Binary_decision_diagram, fetched from Special:EntityData rev 2575499174 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: synthesises BDDs; the item is the data structure; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q864155 label 'binary decision diagram' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1b p.18 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/wikipedia/) | [`en:Binary_decision_diagram`](https://en.wikipedia.org/wiki/Binary_decision_diagram) | related | (observed) | enwiki sitelink of Wikidata Q864155 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: synthesises BDDs; the item is the data structure; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Binary_decision_diagram re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1b p.18 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
