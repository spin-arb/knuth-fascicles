# Theorem M (BDD size of a linear network of modules)

> If f is computed by modules M1..Mn in a row, module k reading xk with a_k wires forward and b_k wires backward to its neighbour, then B(f) <= sum over k of 2^(a_k 2^(b_k)); bounded wire counts give B(f) = O(n).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/theorem-7-1-4m/

Concept `theorem-7-1-4m`, type theorem.

# Theorem M (BDD size of a linear network of modules)

If f is computed by modules M1..Mn in a row, module k reading xk with a_k wires forward and b_k wires backward to its neighbour, then B(f) <= sum over k of 2^(a_k 2^(b_k)); bounded wire counts give B(f) = O(n).

- **Record**: `theorem-7-1-4m` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-1-4m.toml))
- **Type**: theorem

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **assumption** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf1b/7.1.4/), p. 12 (draft pagination); observed): Module Mk receives xk, a(k-1) wires from M(k-1) and bk wires from M(k+1), and sends ak forward and b(k-1) back (a0 = b0 = bn = 0, an = 1, the output); every input x determines exactly one consistent setting of all wires (Fig. 23).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc1b-ps-gz) p.12

### Results

- **theorem** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf1b/7.1.4/), p. 12 (draft pagination); observed): B(f) \<= sum_{k=0}^{n} 2^(a_k 2^(b_k)).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc1b-ps-gz) p.12
- **proof** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf1b/7.1.4/), p. 12 (draft pagination); observed): Show at most 2^(a(k-1) 2^(b(k-1))) branch nodes on xk: with no backward wires, a(k-1) bits are all that x1..x(k-1) can convey. Otherwise replace the a forward and b backward wires by a 2^b forward ones: Alice (module k-1) sends her whole response table A(b) for every possible b, and Bob (module k) finds the unique consistent (a, b) himself.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc1b-ps-gz) p.12

### Examples

- **example** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf1b/7.1.4/), p. 13 (draft pagination); observed): Three-in-a-row on a circular necklace (eq. (32)) via modules carrying (u, v, w) forward and (y, z) back (eqs. (33)-(34), exercise 45): ak \<= 3, bk \<= 2, so B(f) \<= 2^12 n = 4096n; actually B(f) \< 9n (exercise 46).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc1b-ps-gz) p.13; recomputed by [`research/inventory/pf1b-bdd/tools/verify_numbers.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/tools/verify_numbers.py) (line 'B(three-in-a-row), n=12 below 9n')

## Where it is treated

| How | Section |
|---|---|
| defined | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf1b/7.1.4/) |
| defined | `v4f1:7.1.4:thm-M` (no unit record yet) |
| defined | `v4a:7.1.4:thm-M` (no unit record yet) |
| defines (unit record) | v4a [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4a/7.1.4/) |
| defines (unit record) | v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4f1/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [Binary decision diagram (BDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/binary-decision-diagram/) | (observed) | pf1b p.12 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc1b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:128`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/errata/#all4a-pre-ps-gz-128) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4a/) | p. 214, append a sentence to the paragraph preceding Theorem M | new-text | A sentence crediting Kenneth McMillan with an upper bound for computations in this general setup is appended before Theorem M. | (observed) |
| [`err4a.textxt:67`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/errata/#err4a-textxt-67) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4a/) | p. 627, first lines of answer 45 | answer | First lines of answer 45 replaced: module M_1 gets only three inputs and three outputs, M_(n-1) lacks a z input and u output, and M_n is similarly trimmed, matching the new exercise 45. | (observed) |
| [`err4a.textxt:28`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/errata/#err4a-textxt-28) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4a/) | p. 262, replacement for exercise 45 | exercise | Exercise 45 is replaced by a new rated [25] version asking for precise Boolean module specifications for the three-in-a-row function of (33) and (34) and a proof that the network is well defined. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [pf1b-bdd](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/inventory/pf1b-bdd/) | `research/inventory/pf1b-bdd/` | 9 observation, 4 next, 1 obstruction | 5 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/msc2020/) | [`68Q06`](https://zbmath.org/classification/?q=cc%3A68Q06) Networks and circuits as models of computation; circuit complexity | related | (observed) | code and label 'Networks and circuits as models of computation; circuit complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/msc2020/) | [`94C11`](https://zbmath.org/classification/?q=cc%3A94C11) Switching theory, applications of Boolean algebras to circuits and networks | related | (observed) | code and label 'Switching theory, applications of Boolean algebras to circuits and networks' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/wikidata/) | [`Q864155`](https://www.wikidata.org/wiki/Q864155) | related | (observed) | Wikidata item 'binary decision diagram' (data structure), enwiki sitelink en:Binary_decision_diagram, fetched from Special:EntityData rev 2575499174 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: a BDD-size bound; the item is the data structure; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q864155 label 'binary decision diagram' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1b p.12 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/wikipedia/) | [`en:Binary_decision_diagram`](https://en.wikipedia.org/wiki/Binary_decision_diagram) | related | (observed) | enwiki sitelink of Wikidata Q864155 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: a BDD-size bound; the item is the data structure; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Binary_decision_diagram re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1b p.12 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
