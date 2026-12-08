# Exact minimum cost via top-down, bottom-up and special chains

> Every optimum chain is top-down (last step joins two disjoint subchains), bottom-up (first step used only once, so f is g with x_j op x_k substituted) or special; enumerating the few special chains with all operator assignments settles C(f) exactly.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/top-down-bottom-up-chain-search/

Concept `top-down-bottom-up-chain-search`, type technique.

# Exact minimum cost via top-down, bottom-up and special chains

Every optimum chain is top-down (last step joins two disjoint subchains), bottom-up (first step used only once, so f is g with x_j op x_k substituted) or special; enumerating the few special chains with all operator assignments settles C(f) exactly.

- **Record**: `top-down-bottom-up-chain-search` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/top-down-bottom-up-chain-search.toml))
- **Type**: technique
- **Aliases**: special chains, top-down construction, bottom-up construction

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **method** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf0c/7.1.2/), p. 9 (draft pagination); observed): n = 5 (p.9): work with class representatives (generating each class by the method of exercise 7.2.1.2-20, a thousandfold speedup) and an enhanced bottom-up rule (f(x1 and x2, x1 or x2, x3, x4, x5) has cost \<= r if C(f) = r - 2); after cost 10 only seven classes lacked chains of length \<= 11; some 53 million special chains with r = 11, each tried with 5^11 = 48828125 operator settings, reached six of them, leaving 169ae443 as the unique class of cost 12.
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc0c-ps-gz) p.9

### Results

- **theorem** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf0c/7.1.2/), p. 7 (draft pagination); observed): Every optimum chain satisfies (i) x(n+r) = x_j op x_k with no shared intermediate results (top-down: f = g op h, C(g) + C(h) = r - 1), or (ii) its first step is used only once later (bottom-up: f = g(x1, ..., x_j op x_k, ..., xn), C(g) = r - 1), or (iii) neither, even after renumbering ("special"). Pure top-down recursion gives L(f), pure bottom-up gives Cm(f). No special chains exist when r \< n + 2 (exercise 19).
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc0c-ps-gz) p.7; answer 19 p.40

### Cost and measurements

- **data** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf0c/7.1.2/), p. 7 (draft pagination); observed): n = 4, r = 6: 25 essentially different special chains that cannot obviously be shortened; trying all 5^6 operator assignments on each (25 x 5^6 = 390625 trials) finds only one class not reachable in 6 steps by top-down-plus-bottom-up chains, typified by (\<x1x2x3\> or x4) xor (x1 x2 x3), computed in 6 steps by chain (19). Since every other class has L \<= 7, this settles C for n = 4.
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc0c-ps-gz) p.7-8; recomputed by [`research/inventory/pf0c-boolean-evaluation/tools/mixed_n4.py:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/mixed_n4.py:) the mixed recursion exceeds the exact C for exactly one class (representative 01e9, C = 6 versus 7), the class of (19); chain (19) executed by [`research/inventory/pf0c-boolean-evaluation/tools/checks_text.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/checks_text.py)
- **data** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf0c/) [§7.1.2, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf0c/7.1.2/exercises/), p. 40 (draft pagination); observed): Canalizing chains (no XOR, exercise 20): 5 further special chains at r = 6 and 653, 12387, 225660 potential chains at r = 7, 8, 9; the resulting costs Cc = 0..10 hold for 2, 1, 2, 7, 9, 24, 30, 61, 45, 37, 4 classes. Depth-5 classes: S24 and x1 xor S2(x2,x3,x4); cost-10 classes include S14 and S24.
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc0c-ps-gz) p.40-41; answer 20; recomputed: [`research/inventory/pf0c-boolean-evaluation/tools/chains4.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/chains4.c) (exhaustive canonical enumeration) + analyse_n4.py, output [`research/inventory/pf0c-boolean-evaluation/data/reproduction-run.txt:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/data/reproduction-run.txt:) Cc counts for 0..6 equal (exact by enumeration without XOR) and the 44866 functions with Cc > 6 agree in total; Cc = 7..10 not recomputed separately

## Where it is treated

| How | Section |
|---|---|
| defined | pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf0c/7.1.2/) |
| defined | v4f0 [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/v4f0/7.1.2/) |
| defined | v4a [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/v4a/7.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Boolean chain (straight-line Boolean computation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/boolean-chain/) | (observed) | pf0c p.7 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc0c-ps-gz)) |
| → requires | [Algorithm L (Find normal lengths)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/algorithm-7-1-2l/) | (observed) | pf0c p.7 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc0c-ps-gz)) |
| → requires | [Minimum-memory evaluation Cm(f)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/minimum-memory-computation/) | (observed) | pf0c p.7 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc0c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf0c-boolean-evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/research/inventory/pf0c-boolean-evaluation/) | `research/inventory/pf0c-boolean-evaluation/` | 5 observation, 3 next, 1 finding, 1 disagreement | 14 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/classifications/msc2020/) | [`68Q06`](https://zbmath.org/classification/?q=cc%3A68Q06) Networks and circuits as models of computation; circuit complexity | related | (observed) | code and label 'Networks and circuits as models of computation; circuit complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0c ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc0c-ps-gz), sha256 413e1f3b…) p.7: exact C(f) from top-down, bottom-up and special chains; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0c-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | code and label 'Combinatorics in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0c ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc0c-ps-gz), sha256 413e1f3b…) p.7: exhaustive listing of special chains (25 for n = 4, r = 6) and 5^r operator assignments, a combinatorial search; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0c-facets-second-reader)) |
