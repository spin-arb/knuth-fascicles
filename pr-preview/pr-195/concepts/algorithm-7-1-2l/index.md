# Algorithm L (Find normal lengths)

> Computes the minimum formula length L(f) of every normal n-variable truth table by building, for r = 0, 1, 2, ..., the list of functions of length r from all pairs g, h with L(g) + L(h) = r - 1 and the five normal operators.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/algorithm-7-1-2l/

Concept `algorithm-7-1-2l`, type algorithm.

# Algorithm L (Find normal lengths)

Computes the minimum formula length L(f) of every normal n-variable truth table by building, for r = 0, 1, 2, ..., the list of functions of length r from all pairs g, h with L(g) + L(h) = r - 1 and the five normal operators.

- **Record**: `algorithm-7-1-2l` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-1-2l.toml))
- **Type**: algorithm
- **Aliases**: shortest formula lengths of all n-variable functions

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0c/7.1.2/), p. 4 (draft pagination); observed): Input: n. Output: L(f) for every normal truth table 0 \<= f \< 2^(2^n - 1), with lists of the nonzero normal functions of each length r.
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0c-ps-gz) p.4

### How it works

- **method** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0c/7.1.2/), p. 4 (draft pagination); observed): Start with L(x_k) = 0 and a counter of unknown entries; for r = 1, 2, ... pair every g in list j with every h in list k = r-1-j (j \<= k, h after g when j = k) and set L(f) = r for each new f among g&h, g&~h, ~g&h, g|h, g^h; stop when the counter reaches 0 (steps L1-L6). Recording g and h for each new f yields minimum-length formulas (exercise 9); pairing list r-1 with all earlier lists gives the depths D(f) instead (exercise 10).
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0c-ps-gz) p.4; answers 9-10 p.38

### Results

- **formula** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0c/7.1.2/), p. 4 (draft pagination); observed): Truth table of x_k as an integer: x_k = (2^(2^n) - 1)/(2^(2^(n-k)) + 1) (eq. (11)); blocks of 2^(n-k) 0s and 1s alternate (exercise 8). For n = 4: x1..x4 = 00ff, 0f0f, 3333, 5555 (hex).
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0c-ps-gz) p.4; answer 8 p.38; the four values used by [`research/inventory/pf0c-boolean-evaluation/tools/chains4.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/chains4.c)

### Cost and measurements

- **data** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0c/7.1.2/), p. 4 (draft pagination); provisional): Our implementation reproduces Table 1's L and D columns exactly and, with XOR omitted, the Lc and Dc columns of answer 20 for canalizing formulas (lengths up to 15, two classes of depth 5).
  Evidence: recomputed: [`research/inventory/pf0c-boolean-evaluation/tools/chains4.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/chains4.c) (exhaustive canonical enumeration) + analyse_n4.py, output [`research/inventory/pf0c-boolean-evaluation/data/reproduction-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/data/reproduction-run.txt)

## Where it is treated

| How | Section |
|---|---|
| defined | pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0c/7.1.2/) |
| defined | v4f0 [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f0/7.1.2/) |
| defined | `v4a:7.1.2:alg-L` (no unit record yet) |
| defines (unit record) | v4a [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4a/7.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Boolean chain (straight-line Boolean computation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/boolean-chain/) | (observed) | pf0c p.4 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0c-ps-gz)) |
| ← has variant | [Footprint heuristic (upper bounds U(f) and footprints phi(f))](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/footprint-heuristic/) | (observed) | pf0c p.5 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0c-ps-gz)) |
| ← required by | [Exact minimum cost via top-down, bottom-up and special chains](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/top-down-bottom-up-chain-search/) | (observed) | pf0c p.7 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf0c-boolean-evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/inventory/pf0c-boolean-evaluation/) | `research/inventory/pf0c-boolean-evaluation/` | 5 observation, 3 next, 1 finding, 1 disagreement | 14 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/msc2020/) | [`68W01`](https://zbmath.org/classification/?q=cc%3A68W01) General topics in the theory of algorithms | broader external class | (observed) | code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0c ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0c-ps-gz), sha256 413e1f3b…) p.4: Algorithm L is an exhaustive algorithm computing L(f) for every normal truth table by building lists of functions of each length; a general-algorithms class is broader; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0c-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | related | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0c ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0c-ps-gz), sha256 413e1f3b…) p.4: its objects are normal Boolean functions of n variables represented by truth tables; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0c-facets-second-reader)) |
