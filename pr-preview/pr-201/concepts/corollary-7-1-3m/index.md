# Corollary 7.1.3M (multiplication by constants needs Omega(log n) steps)

> Multiplication by certain constants mod 2^n needs Omega(log n) broadword steps, because two such multiplications reverse sqrt(n) bits.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/corollary-7-1-3m/

Concept `corollary-7-1-3m`, type theorem.

# Corollary 7.1.3M (multiplication by constants needs Omega(log n) steps)

Multiplication by certain constants mod 2^n needs Omega(log n) broadword steps, because two such multiplications reverse sqrt(n) bits.

- **Record**: `corollary-7-1-3m` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/corollary-7-1-3m.toml))
- **Type**: theorem
- **Aliases**: Corollary M (7.1.3)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf1a/7.1.3/), p. 26 (draft pagination); observed): Statement (pf1a p.26): multiplication by certain constants, modulo 2^n, requires Omega(log n) steps in an n-bit broadword chain.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc1a-ps-gz) p.26
- **proof** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf1a/7.1.3/), p. 26 (draft pagination); observed): Proof: Schroeppel's HAKMEM 167 (1972) computes y = x^R for n = g^2 and 0 \<= x \< 2^g with two multiplications and a mask: t = ((a x) mod 2^n) & b, y = ((c t) mod 2^n) \>\> (n - g), with a = (2^(n+g) - 1)/(2^(g+1) - 1), b = 2^(g-1)(2^n - 1)/(2^g - 1), c = (2^(n-g) - 1)/(2^(g-1) - 1) (eq. (104); exercise 123). If both multiplications were cheap, Theorem P would be violated.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc1a-ps-gz) p.26

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf1a/7.1.3/) |
| defined | `v4f1:7.1.3:cor-M` (no unit record yet) |
| defined | `v4a:7.1.3:cor-M` (no unit record yet) |
| defines (unit record) | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4a/7.1.3/) |
| defines (unit record) | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4f1/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Theorem 7.1.3P (bit reversal needs Omega(log n) steps)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/theorem-7-1-3p/) | (observed) | pf1a p.26 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc1a-ps-gz)) |
| → requires | [Bit reversal x^R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/bit-reversal/) | (observed) | pf1a p.26 eq. (104) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/msc2020/) | [`68Q17`](https://zbmath.org/classification/?q=cc%3A68Q17) Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.) | related | (observed) | code and label 'Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.26: Corollary M: multiplication by certain constants modulo 2^n requires Omega(log n) broadword steps, a lower bound; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
