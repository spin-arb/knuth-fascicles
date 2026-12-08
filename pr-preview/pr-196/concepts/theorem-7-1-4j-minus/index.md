# Theorem J- (jump-down can square a BDD base)

> Moving the top variable down k - 1 levels leaves fewer than B^2 nodes, and nearly quadratic growth does occur; consequently a jump-up can shrink a base to about its square root while a jump-down cannot shrink it below about half.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/theorem-7-1-4j-minus/

Concept `theorem-7-1-4j-minus`, type theorem.

# Theorem J- (jump-down can square a BDD base)

Moving the top variable down k - 1 levels leaves fewer than B^2 nodes, and nearly quadratic growth does occur; consequently a jump-up can shrink a base to about its square root while a jump-down cannot shrink it below about half.

- **Record**: `theorem-7-1-4j-minus` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-1-4j-minus.toml))
- **Type**: theorem

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1b/7.1.4/), p. 40 (draft pagination); observed): After a jump-down, B(f1^pi, ..., fm^pi) \< B(f1, ..., fm)^2.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc1b-ps-gz) p.40
- **proof** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1b/7.1.4/), p. 40 (draft pagination); observed): The extended truth table becomes the zipper of its halves, a1 a(2^(k-1)+1) a2 a(2^(k-1)+2) ... (7.1.3-(76)); each new bead is identified with an ordered pair of old subfunctions, as in melding (e.g. 12345678 -\> 15263748, bead 1526 = meld of 12 and 56).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc1b-ps-gz) p.40

### Examples

- **example** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1b/7.1.4/), p. 41 (draft pagination); observed): f = x1 ? M_m(x2..x(m+1); x(2m+2)..xn) : M_m(x(m+2)..x(2m+1); NOT x(2m+2)..NOT xn), n = 1 + 2m + 2^m (eq. (103), complements read on the page image): a jump-down of 2m levels turns B(f) = 4n - 8m - 3 into B(f^pi) = 2n^2 - 8m(n - m) - 2(n - 2m) + 1, which the draft calls approximately (1/2)B(f)^2.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc1b-ps-gz) p.41

### History

- **history** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1b/7.1.4/), p. 41 (draft pagination); observed): Bollig, Lobbing and Wegener (1996); see also exercise 149.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc1b-ps-gz) p.41

## Where it is treated

| How | Section |
|---|---|
| defined | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1b/7.1.4/) |
| defined | `v4f1:7.1.4:thm-J-minus` (no unit record yet) |
| defined | `v4a:7.1.4:thm-J-minus` (no unit record yet) |
| defines (unit record) | v4a [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4a/7.1.4/) |
| defines (unit record) | v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4f1/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [Swapping adjacent levels of a BDD base (Rudell's swap in place)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/bdd-level-swap/) | (observed) | pf1b p.40 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc1b-ps-gz)) |
| → requires | [Melding of BDDs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/bdd-melding/) | (observed) | pf1b p.40 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc1b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/msc2020/) | [`68Q25`](https://zbmath.org/classification/?q=cc%3A68Q25) Analysis of algorithms and problem complexity | related | (observed) | code and label 'Analysis of algorithms and problem complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | related | (observed) | code and label 'Data structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/wikidata/) | [`Q864155`](https://www.wikidata.org/wiki/Q864155) | related | (observed) | Wikidata item 'binary decision diagram' (data structure), enwiki sitelink en:Binary_decision_diagram, fetched from Special:EntityData rev 2575499174 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: a BDD-size bound; the item is the data structure; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q864155 label 'binary decision diagram' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1b p.40 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/wikipedia/) | [`en:Binary_decision_diagram`](https://en.wikipedia.org/wiki/Binary_decision_diagram) | related | (observed) | enwiki sitelink of Wikidata Q864155 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: a BDD-size bound; the item is the data structure; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Binary_decision_diagram re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1b p.40 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
