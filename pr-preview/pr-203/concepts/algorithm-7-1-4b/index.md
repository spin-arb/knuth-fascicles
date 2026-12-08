# Algorithm B (Solutions of maximum weight)

> Solves the linear Boolean programming problem on a BDD bottom-up: the best weight below each node is the better of its LO child and its HI child plus the branching variable's weight, with the positive weights of skipped variables added in; then reads off an optimal x top-down.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-1-4b/

Concept `algorithm-7-1-4b`, type algorithm.

# Algorithm B (Solutions of maximum weight)

Solves the linear Boolean programming problem on a BDD bottom-up: the best weight below each node is the better of its LO child and its HI child plus the branching variable's weight, with the positive weights of skipped variables added in; then reads off an optimal x top-down.

- **Record**: `algorithm-7-1-4b` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-1-4b.toml))
- **Type**: algorithm
- **Aliases**: BDD max-weight solution

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/), p. 7 (draft pagination); observed): Input: BDD instructions I(s-1)..I0 for f (s \> 1) and integer weights w1..wn. Output: x with f(x) = 1 maximising w1x1 + ... + wnxn. Uses m1..m(s-1), W1..W(n+1) and bits t2..t(s-1).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) p.7

### How it works

- **method** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/), p. 7 (draft pagination); observed): Avoid fetching m0 (which is minus infinity) by treating l = 0 or h = 0 specially; then walk from the root, setting skipped xj = \[wj \> 0\] and branch variables from tk.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) p.7

### Results

- **theorem** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/), p. 11 (draft pagination); observed): Instance of the semiring scheme with (max, +): the full elaboration equals max{w.x : f(x) = 1}.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) p.11
- **formula** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/), p. 7 (draft pagination); observed): W(n+1) = 0, Wj = W(j+1) + max(wj, 0) (suffix sums of positive weights); mk = max(m_l + W(v+1) - W(v_l), m_h + W(v+1) - W(v_h) + wv) for Ik = (v ? l : h) (eq. (14)), with tk recording which side wins; when v_l = v_h = v+1 this is max(m_l, m_h + wv).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) p.7

### Cost and measurements

- **cost** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/), p. 4 (draft pagination); observed): O(n + B(f)) steps (p.4).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) p.4

## Where it is treated

| How | Section |
|---|---|
| defined | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/) |
| defined | `v4f1:7.1.4:alg-B` (no unit record yet) |
| defined | `v4a:7.1.4:alg-B` (no unit record yet) |
| defines (unit record) | v4a [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.1.4/) |
| defines (unit record) | v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f1/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Linear Boolean programming problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/boolean-programming-problem/) | (observed) | pf1b p.7 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz)) |
| → specialises | [Bottom-up BDD evaluation over a distributive algebra (fully elaborated truth table)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bdd-semiring-evaluation/) | (observed) | pf1b p.11 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz)) |
| ← generalised by | [Bottom-up BDD evaluation over a distributive algebra (fully elaborated truth table)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bdd-semiring-evaluation/) | (observed) | pf1b p.11 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:127`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all4a-pre-ps-gz-127) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/) | p. 209, line 2 of step B3 | wording | Step B3 of Algorithm B is reworded to introduce its computation with do the following. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`90C09`](https://zbmath.org/classification/?q=cc%3A90C09) Boolean programming | related | (observed) | code and label 'Boolean programming' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`90C39`](https://zbmath.org/classification/?q=cc%3A90C39) Dynamic programming | related | (observed) | code and label 'Dynamic programming' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/acm-ccs-2012/) | `10003752.10003809.10011254.10011258` | related | (observed) | concept 'Theory of computation → Design and analysis of algorithms → Algorithm design techniques → Dynamic programming' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): concept and path 'Theory of computation → Design and analysis of algorithms → Algorithm design techniques → Dynamic programming' re-read in the pinned acm_ccs2012-1626988337597.xml (sha256 49f791172553…, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q864155`](https://www.wikidata.org/wiki/Q864155) | related | (observed) | Wikidata item 'binary decision diagram' (data structure), enwiki sitelink en:Binary_decision_diagram, fetched from Special:EntityData rev 2575499174 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: an algorithm on a BDD; the item is the data structure; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q864155 label 'binary decision diagram' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1b p.7 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Binary_decision_diagram`](https://en.wikipedia.org/wiki/Binary_decision_diagram) | related | (observed) | enwiki sitelink of Wikidata Q864155 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: an algorithm on a BDD; the item is the data structure; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Binary_decision_diagram re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1b p.7 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
