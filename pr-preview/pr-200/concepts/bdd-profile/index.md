# Profile and quasi-profile of a BDD

> The level counts of a BDD (b0..bn: nodes branching on x(k+1), then sinks) and of its QDD (q0..qn: distinct subtables of order n-k); each quasi-profile entry bounds the BDD size from below, and B and Q are within a factor of about (n+1)/2 of each other.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/bdd-profile/

Concept `bdd-profile`, type mathematical-object.

# Profile and quasi-profile of a BDD

The level counts of a BDD (b0..bn: nodes branching on x(k+1), then sinks) and of its QDD (q0..qn: distinct subtables of order n-k); each quasi-profile entry bounds the BDD size from below, and B and Q are within a factor of about (n+1)/2 of each other.

- **Record**: `bdd-profile` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/bdd-profile.toml))
- **Type**: mathematical-object
- **Aliases**: profile, quasi-profile, BDD level profile

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf1b/7.1.4/), p. 31 (draft pagination); observed): Profile (b0, ..., b(n-1), bn): bk nodes branch on x(k+1) and bn are sinks; B(f) = b0 + ... + bn (eq. (74)); bk counts the distinct subfunctions of (x(k+1)..xn) that depend on x(k+1) once x1..xk are fixed. bn = 2 when f is not constant and b(n-1) \<= 2.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc1b-ps-gz) p.31
- **definition** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf1b/7.1.4/), p. 33 (draft pagination); observed): Quasi-profile (q0, ..., qn): q(k-1) is the number of nodes on level k of the QDD; qk is the number of distinct subtables of order n-k.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc1b-ps-gz) p.33
- **definition** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf1b/7.1.4/), p. 38 (draft pagination); observed): For a BDD base of m functions the profile and quasi-profile count nodes per level of the shared base; the (4+4)-bit addition base (36) has profile (2,4,3,6,3,6,3,2,2).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc1b-ps-gz) p.38; recomputed by [`research/inventory/pf1b-bdd/tools/verify_numbers.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/tools/verify_numbers.py) (line 'profile of the (4+4)-bit addition base')

### Results

- **theorem** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf1b/7.1.4/), p. 33 (draft pagination); observed): qk \>= bk (eq. (83)); qk \<= 1 + b0 + ... + b(k-1) and qk \<= bk + ... + bn (eq. (84), exercise 115); hence B(f) \>= 2qk - 1 for every k (eq. (85)), and B(f) \<= Q(f) \<= ((n+1)/2)(B(f) + 1) (eq. (86)).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc1b-ps-gz) p.33
- **formula** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf1b/7.1.4/), p. 32 (draft pagination); observed): Average count of nodes branching on x(k+1) for a uniformly random f: (2^(2^(n-k)) - 2^(2^(n-k-1))) (2^(2^n) - (2^(2^(n-k)) - 1)^(2^k)) / 2^(2^n) (eq. (80)).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc1b-ps-gz) p.32

### Examples

- **example** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf1b/7.1.4/), p. 32 (draft pagination); observed): Worst-case profile for n = 11 is (1,2,4,8,16,32,64,128,240,12,2,2), reached by the truth table listing all 256 bytes in order (eq. (78)); the average profile of a random 11-variable function, (1.0,2.0,4.0,8.0,16.0,32.0,64.0,127.4,151.9,12.0,2.0,2.0), differs from it only at k = 7, 8 (eq. (81); exercise 112).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc1b-ps-gz) p.32; recomputed by [`research/inventory/pf1b-bdd/tools/verify_numbers.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/tools/verify_numbers.py) (line 'profile of (78)')

## Where it is treated

| How | Section |
|---|---|
| defined | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf1b/7.1.4/) |
| defined | v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4f1/7.1.4/) |
| defined | v4a [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4a/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Bead (of a truth table)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/truth-table-bead/) | (observed) | pf1b p.31 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc1b-ps-gz)) |
| → requires | [Quasi-BDD (QDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/quasi-bdd/) | (observed) | pf1b p.33 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc1b-ps-gz)) |
| ← required by | [Master profile chart](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/master-profile-chart/) | (observed) | pf1b p.37 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc1b-ps-gz)) |
| ← required by | [Quasi-BDD (QDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/quasi-bdd/) | (observed) | pf1b p.33 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc1b-ps-gz)) |
| ← required by | [Theorem B (Bryant: hidden weighted bit needs exponential BDDs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/theorem-7-1-4b/) | (observed) | pf1b p.36 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc1b-ps-gz)) |
| ← required by | [Theorem U (worst-case BDD size)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/theorem-7-1-4u/) | (observed) | pf1b p.31 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc1b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f1.textxt:94`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/errata/#err4f1-textxt-94) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4f1/) | p. 204, in answer 115 | math | Reverses a correspondence between branches and subtables and changes q_k to q'_k, matching the repaired z-profile inequalities. | (observed) |
| [`err4f1.textxt:47`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/errata/#err4f1-textxt-47) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4f1/) | p. 118, replacement for lines $-11$ through $-6$ | math | Replaces (123)-(125) and adds (126): redefines the z-profile inequalities with q' counting only nonzero subtables, giving mutual bounds between BDD and ZDD sizes. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [pf1b-bdd](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/pf1b-bdd/) | `research/inventory/pf1b-bdd/` | 9 observation, 4 next, 1 obstruction | 5 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`68Q25`](https://zbmath.org/classification/?q=cc%3A68Q25) Analysis of algorithms and problem complexity | related | (observed) | code and label 'Analysis of algorithms and problem complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | related | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikidata/) | [`Q864155`](https://www.wikidata.org/wiki/Q864155) | related | (observed) | Wikidata item 'binary decision diagram' (data structure), enwiki sitelink en:Binary_decision_diagram, fetched from Special:EntityData rev 2575499174 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: a statistic of a BDD; the item is the data structure; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q864155 label 'binary decision diagram' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1b p.32 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikipedia/) | [`en:Binary_decision_diagram`](https://en.wikipedia.org/wiki/Binary_decision_diagram) | related | (observed) | enwiki sitelink of Wikidata Q864155 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: a statistic of a BDD; the item is the data structure; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Binary_decision_diagram re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1b p.32 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
