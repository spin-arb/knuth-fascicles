# Detecting all occurrences of 0 1^r (Paterson-Knuth)

> A fixed 20-step broadword method (Paterson and Knuth) marking every occurrence of 0 followed by r 1s, beating the obvious 2 ceil(lg r)+2 steps only for r > 512.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/pattern-01r-detection/

Concept `pattern-01r-detection`, type algorithm.

# Detecting all occurrences of 0 1^r (Paterson-Knuth)

A fixed 20-step broadword method (Paterson and Knuth) marking every occurrence of 0 followed by r 1s, beating the obvious 2 ceil(lg r)+2 steps only for r > 512.

- **Record**: `pattern-01r-detection` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/pattern-01r-detection.toml))
- **Type**: algorithm
- **Aliases**: 01^r pattern, eq. 7.1.3-(98)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1a/7.1.3/), p. 22 (draft pagination); observed): Problem (pf1a p.22-23, eq. (97)): given an n-bit x, mark every occurrence of the pattern 0 followed by r 1s, i.e. q = ~x & (x \<\< 1) & (x \<\< 2) & ... & (x \<\< r); related to storage allocation (finding r consecutive free slots). Example n = 16, r = 3, x = (1110111101100111)_2 gives q = (0001000000001000)_2.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc1a-ps-gz) p.22-23

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1a/7.1.3/), p. 23 (draft pagination); observed): Result (M. S. Paterson and D. E. Knuth, 2006): a fixed 20-step broadword computation (eq. (98)) works for all n \> r \> 0, with s = ceil(r/2), l = sum_{k\>=0} 2^(ks) mod 2^n, h = 2^(s-1) l mod 2^n and a = sum_{k\>=0} (-1)^(k+1) 2^(2ks) mod 2^n; correctness in exercise 111. Intuition would suggest Omega(log r) operations.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc1a-ps-gz) p.23

### Limitations

- **limitation** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1a/7.1.3/), p. 23 (draft pagination); observed): Practicality: the easy method takes 2 ceil(lg r) + 2 steps, so (98) wins only for r \> 512 (p.23).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc1a-ps-gz) p.23

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1a/7.1.3/) |
| defined | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4f1/7.1.3/) |
| defined | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [Broadword computing](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/broadword-computing/) | (observed) | pf1a p.22-23 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/msc2020/) | [`68R15`](https://zbmath.org/classification/?q=cc%3A68R15) Combinatorics on words | related | (observed) | code and label 'Combinatorics on words' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.22, p.23: Paterson and Knuth's broadword detection of all occurrences of 0 followed by r 1s in a bit string; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Combinatorics on words' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/msc2020/) | [`68W01`](https://zbmath.org/classification/?q=cc%3A68W01) General topics in the theory of algorithms | broader external class | (observed) | code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.22, p.23: Paterson and Knuth's broadword detection of all occurrences of 0 followed by r 1s in a bit string; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
