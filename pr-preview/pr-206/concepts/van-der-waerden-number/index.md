# Van der Waerden numbers W(j,k) and the clauses waerden(j,k;n)

> W(j,k) is the least n such that every binary string of length n has j equally spaced 0s or k equally spaced 1s; the monotone clause family waerden(j,k;n) is satisfiable iff n < W(j,k), a standard SAT benchmark used to compute these numbers.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/van-der-waerden-number/

Concept `van-der-waerden-number`, type mathematical-object.

# Van der Waerden numbers W(j,k) and the clauses waerden(j,k;n)

W(j,k) is the least n such that every binary string of length n has j equally spaced 0s or k equally spaced 1s; the monotone clause family waerden(j,k;n) is satisfiable iff n < W(j,k), a standard SAT benchmark used to compute these numbers.

- **Record**: `van-der-waerden-number` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/van-der-waerden-number.toml))
- **Type**: mathematical-object
- **Aliases**: W(j,k), waerden(j,k;n), van der Waerden clauses

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 4 (draft pagination); observed): W(j,k) is the least n with waerden(j,k;n) unsatisfiable; van der Waerden's theorem (exercise 2.3.4.3-6) gives the b-ary generalisation W(k0,...,k(b-1)) for strings over b digits.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.4

### How it works

- **construction** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 4 (draft pagination); observed): waerden(j,k;n) (eq. (10)): for every arithmetic progression i, i+d, ..., i+(j-1)d inside \[1,n\] a positive clause on those j variables, and for every progression of length k a negative clause on its k variables; waerden(3,3;9) is the 32 clauses of (9).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.4

### Results

- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 5 (draft pagination); observed): waerden(j,k;n) is satisfiable iff n \< W(j,k); W(1,k) = k and W(2,k) = 2k - \[k even\].
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.5
- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 5 (draft pagination); observed): Every clause of waerden(j,k;n) is monotone (all literals of one sign), but monotonicity does not make SAT easier: any clause set converts to an equivalent monotone one (exercise 10).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.5

### Cost and measurements

- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 5 (draft pagination); observed): Known values: W(3,k) for k = 3..19 is 9, 18, 22, 32, 46, 58, 77, 97, 114, 135, 160, 186, 218, 238, 279, 312, 349; W(4,k) for k = 3..9 is 18, 35, 55, 73, 109, 146, 309; W(5,k) for k = 3..7 is 22, 55, 178, 206, 260; W(6,k) for k = 3..6 is 32, 73, 206, 1132; the rest unknown.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.5
- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 5 (draft pagination); observed): SAT-derived lower bounds W(3,k) \>= 389, 416, 464, 516, 593, 656, 727, 770, 827, 868, 903 for k = 20..30 (possibly exact); they refute the guess W(3,k) \< k^2 for k \> 4.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.5

### Examples

- **example** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 4 (draft pagination); observed): Binary strings x1...x8 with no three equally spaced equal bits: exactly six (00110011, 01011010, 01100110, 10011001, 10100101, 11001100), none extendable to length 9; so every string of length 9 has three equally spaced 0s or 1s.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.4

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 5 (draft pagination); observed): V. Chvatal began the computation of W(j,k) (all j+k \<= 9 and W(3,7), 1970); most large table entries are by SAT solvers (M. Kouril and J. L. Paul 2008; M. Kouril 2012); the k = 20..30 bounds are by T. Ahmed, O. Kullmann and H. Snevily (2014).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.5

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → reduces-to | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/satisfiability-problem/) | (observed) | pf6a pp.4-5: waerden(j,k;n) encodes the existence question as SAT ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf6a-sat-applications](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/inventory/pf6a-sat-applications/) | `research/inventory/pf6a-sat-applications/` | 5  | 3 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`05D10`](https://zbmath.org/classification/?q=cc%3A05D10) Ramsey theory | broader external class | (provisional) | code and label 'Ramsey theory' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`11B25`](https://zbmath.org/classification/?q=cc%3A11B25) | related | (provisional) | code and label 'Arithmetic progressions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | related | (provisional) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/wikidata/) | [`Q7913892`](https://www.wikidata.org/wiki/Q7913892) | close match | (provisional) | Wikidata item 'Van der Waerden number' (enwiki sitelink by title) read through the Wikidata Query Service 2026-12-08 ([`research/inventory/pf6a-sat-applications/data/wqs-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf6a-sat-applications/data/wqs-20261208.json)); match strength is a classification judgement; the record also holds the clause family, so closeMatch rather than exactMatch |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/oeis/) | [`A171081`](https://oeis.org/A171081) | narrower external class | (provisional) | OEIS A171081 'Van der Waerden numbers w(3, n)' (offset 3) found by a data search 2026-12-08 ([`research/inventory/pf6a-sat-applications/data/oeis-search-w3k-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf6a-sat-applications/data/oeis-search-w3k-20261208.json)): data 9,18,22,...,312,349 equal the W(3,k) row printed on pf6a p.5; its references cite Knuth, Satisfiability, Fascicle 6, page 5; narrowMatch because the sequence is the j = 3 row only; match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
