# Theorem T (Chow: threshold functions are determined by N and Sigma)

> If f is a threshold function and g has the same number of true points and the same vector sum of true points, then g = f.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/theorem-7-1-1t/

Concept `theorem-7-1-1t`, type theorem.

# Theorem T (Chow: threshold functions are determined by N and Sigma)

If f is a threshold function and g has the same number of true points and the same vector sum of true points, then g = f.

- **Record**: `theorem-7-1-1t` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-1-1t.toml))
- **Type**: theorem
- **Aliases**: Chow's theorem, Chow parameters

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf0b/7.1.1/), p. 30 (draft pagination); observed): N(f) is the number of x with f(x) = 1 and Sigma(f) their vector sum; for x1 OR x2, N = 3 and Sigma = (2, 2) (C. K. Chow, FOCS 2 (1961)).
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc0b-ps-gz) p.30

### Results

- **theorem** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf0b/7.1.1/), p. 31 (draft pagination); observed): If N(f) = N(g), Sigma(f) = Sigma(g) and f is a threshold function, then f = g.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc0b-ps-gz) p.31
- **proof** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf0b/7.1.1/), p. 31 (draft pagination); observed): The k points where f = 1, g = 0 and the k where f = 0, g = 1 have equal sums; with f = \[w.x \>= t\], w applied to the first sum is at least kt and to the second less than kt, so k = 0.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc0b-ps-gz) p.31

### Cost and measurements

- **data** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf0b/7.1.1/), p. 31 (draft pagination); observed): Checked exhaustively: every threshold function of 3 and of 4 variables has Chow parameters shared by no other function.
  Evidence: [`research/inventory/pf0b-boolean-basics/data/readback-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/data/readback-output.txt) (tools/readback.py); second reading 2026-12-08: Theorem T re-read on p.31 and the n = 3, 4 instances reproduced with LP threshold tests ([`research/verify/pf0b-content-second-reader/data/extras-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0b-content-second-reader/data/extras-output.txt))

## Where it is treated

| How | Section |
|---|---|
| defined | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf0b/7.1.1/) |
| defined | v4f0 [§7.1.1 Boolean basics (with the opening of Section 7.1)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/v4f0/7.1.1/) |
| defined | `v4a:7.1.1:thm-T` (no unit record yet) |
| defines (unit record) | v4a [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/v4a/7.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → proves | [Threshold functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/threshold-function/) | (observed) | pf0b p.31 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc0b-ps-gz)) |
| ← required by | [Threshold functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/threshold-function/) | (observed) | pf0b p.31 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc0b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [pf0b-boolean-basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/research/inventory/pf0b-boolean-basics/) | `research/inventory/pf0b-boolean-basics/` | 6 observation, 4 next, 2 operation | 12 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [pf0b-content-second-reader](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/research/verify/pf0b-content-second-reader/) | `research/verify/pf0b-content-second-reader/` | 3 observation | 5 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | broader external class | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Boolean functions' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
