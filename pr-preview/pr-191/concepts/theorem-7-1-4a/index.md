# Theorem A (Amano-Maruoka upper bound for the middle bit)

> With the operands' bits interleaved, the middle bit of an n x n product has B(f) <= Q(f) < (19/7) 2^(ceil(6n/5)), via a QDD that remembers only three (n-k)-bit residues at level 2k.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/theorem-7-1-4a/

Concept `theorem-7-1-4a`, type theorem.

# Theorem A (Amano-Maruoka upper bound for the middle bit)

With the operands' bits interleaved, the middle bit of an n x n product has B(f) <= Q(f) < (19/7) 2^(ceil(6n/5)), via a QDD that remembers only three (n-k)-bit residues at level 2k.

- **Record**: `theorem-7-1-4a` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-1-4a.toml))
- **Type**: theorem

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/7.1.4/), p. 46 (draft pagination); observed): For f(x1..x2n) = Z_n(x1, x3, ..., x(2n-1), x2, x4, ..., x2n): B(f) \<= Q(f) \< (19/7) 2^(ceil(6n/5)) (eq. (121), constant read on the page image).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc1b-ps-gz) p.46
- **proof** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/7.1.4/), p. 46 (draft pagination); observed): Write x = 2^k xh + xl, y = 2^k yh + yl with the low k bits known; for k \>= n/2 the middle bit is fixed by the sum of xh yl mod 2^(n-k), xl yh mod 2^(n-k) and (xl yl \>\> k) mod 2^(n-k), so level 2k of the QDD remembers 3n - 3k bits: q(2k) \<= 2^(3n-3k); combined with qk \<= 2^k (exercise 177).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc1b-ps-gz) p.46

### History

- **history** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/7.1.4/), p. 46 (draft pagination); observed): K. Amano and A. Maruoka, Discrete Applied Math. 155 (2007), 1224-1232.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc1b-ps-gz) p.46

## Where it is treated

| How | Section |
|---|---|
| defined | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/7.1.4/) |
| defined | `v4f1:7.1.4:thm-A` (no unit record yet) |
| defined | `v4a:7.1.4:thm-A` (no unit record yet) |
| defines (unit record) | v4a [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4a/7.1.4/) |
| defines (unit record) | v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4f1/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [Binary decision diagram (BDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/binary-decision-diagram/) | (observed) | pf1b p.46 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc1b-ps-gz)) |
| → requires | [Quasi-BDD (QDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/quasi-bdd/) | (observed) | pf1b p.46 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc1b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/msc2020/) | [`68Q06`](https://zbmath.org/classification/?q=cc%3A68Q06) Networks and circuits as models of computation; circuit complexity | related | (observed) | code and label 'Networks and circuits as models of computation; circuit complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/msc2020/) | [`68Q25`](https://zbmath.org/classification/?q=cc%3A68Q25) Analysis of algorithms and problem complexity | related | (observed) | code and label 'Analysis of algorithms and problem complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
