# Submask and subcube enumeration

> Visiting all subsets of a masked set in increasing order with x' = (x - chi) & chi, and all members of a subcube pattern with a similar two-operation step.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/submask-enumeration/

Concept `submask-enumeration`, type technique.

# Submask and subcube enumeration

Visiting all subsets of a masked set in increasing order with x' = (x - chi) & chi, and all members of a subcube pattern with a similar two-operation step.

- **Record**: `submask-enumeration` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/submask-enumeration.toml))
- **Type**: technique
- **Aliases**: next submask, subset enumeration by mask, (x - chi) & chi

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1a/7.1.3/), p. 18 (draft pagination); observed): Run through all subsets of a set U given as mask chi in increasing numeric (lexicographic) order: if x is contained in chi and x != chi, the next one is x' = (x - chi) & chi (pf1a p.18, eq. (84)); starting from x = 0 the first step gives the rightmost bit of chi; x' = 0 exactly when x = chi, signalling the wrap. Why: adding 1 to x | ~chi carries through the 1s of ~chi to the rightmost position where x has 0 and chi has 1, clearing everything to its right; and (x | ~chi) + 1 = x - chi when x is contained in chi. Two operations per step for any mask; going back to x from x' is exercise 79.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1a-ps-gz) p.18

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1a/7.1.3/), p. 18 (draft pagination); observed): Subcube generalisation: patterns such as \*10\*1\*01 (a = (10010100)_2, b = (01001001)_2) given by asterisk code a and bit code b (7.1.1-30); the successor is x' = ((x - (a + b)) & a) + b (eq. (85)); subsets of a set are the case a = chi, b = 0.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1a-ps-gz) p.18
- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1a/7.1.3/), p. 18 (draft pagination); observed): Gosper's hack enumerates instead the subsets of fixed size.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1a-ps-gz) p.18
- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1a/) [§7.1.3, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1a/7.1.3/exercises/), p. 84 (draft pagination); observed): Going backwards (answer 79): the predecessor of x' among the submasks of chi is (x' - 1) & chi, and among the members of a subcube ((x' - b - 1) & a) + b; recorded there as part of Arndt's 'bit wizardry' routines (2001), origin unknown. Executed: (84) visits every submask of 63 twelve-bit masks in increasing order and wraps to 0 exactly after chi; both predecessor formulas invert their successors; (85) enumerates the worked subcube in increasing order.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1a-ps-gz) p.84 answer 79; (84)-(85) p.18; executed in [`research/inventory/broadword-operative-readback/data/readback-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/broadword-operative-readback/data/readback-run.txt)

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1a/7.1.3/) |
| defined | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f1/7.1.3/) |
| defined | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Rightmost-bit operations (x & (x-1), x & -x and relatives)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/rightmost-bit-operations/) | (observed) | pf1a p.18 (first step equals (37)) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1a-ps-gz)) |
| → specialises | [Scattered accumulator arithmetic](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/scattered-accumulator/) | (observed) | pf1a p.18 (successor is y + 1 inside a scattered accumulator) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1a-ps-gz)) |
| ← generalised by | [Scattered accumulator arithmetic](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/scattered-accumulator/) | (observed) | pf1a p.18-19 eqs. (84)-(86) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [broadword-operative-readback](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/broadword-operative-readback/) | `research/inventory/broadword-operative-readback/` | 3 observation, 2 operation, 1 obstruction | 1 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003627` | related | (observed) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Permutations and combinations' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.18: visiting all subsets of a masked set and all members of a subcube; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Permutations and combinations' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`05A05`](https://zbmath.org/classification/?q=cc%3A05A05) Permutations, words, matrices | related | (observed) | code and label 'Permutations, words, matrices' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.18: visiting all subsets of a masked set and all members of a subcube; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Permutations, words, matrices' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
