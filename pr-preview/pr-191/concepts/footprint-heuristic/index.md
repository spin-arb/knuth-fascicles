# Footprint heuristic (upper bounds U(f) and footprints phi(f))

> Extends Algorithm L to chains: each function carries an upper bound U(f) on its cost and a footprint, the bit vector of first steps that begin some chain of cost U(f); shared first steps let two subchains overlap, lowering the bound. For n = 4 it finds C(f) for every function; greedily fixing popula

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/footprint-heuristic/

Concept `footprint-heuristic`, type technique.

# Footprint heuristic (upper bounds U(f) and footprints phi(f))

Extends Algorithm L to chains: each function carries an upper bound U(f) on its cost and a footprint, the bit vector of first steps that begin some chain of cost U(f); shared first steps let two subchains overlap, lowering the bound. For n = 4 it finds C(f) for every function; greedily fixing popular first steps synthesizes multi-output chains.

- **Record**: `footprint-heuristic` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/footprint-heuristic.toml))
- **Type**: technique
- **Aliases**: footprint, greedy-footprint method, Algorithm U (answer 11)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf0c/7.1.2/), p. 5 (draft pagination); observed): phi(f) is a bit vector of length 5 C(n,2), one bit per possible first step x_j op x_k of a normal chain; each 1 bit marks a first step of some chain computing f in U(f) steps.
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc0c-ps-gz) p.5

### How it works

- **method** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf0c/7.1.2/), p. 5 (draft pagination); observed): Combine g and h with U(g) + U(h) = r - 1 as in Algorithm L: if phi(g) & phi(h) != 0 the shared first step makes C(f) \<= r - 1 with footprint phi(g) & phi(h); otherwise cost r with phi(g) | phi(h); equal costs OR their footprints (steps U1-U6 of answer 11, which loops j downward so that all cost r-1 cases come before list r-1 is read).
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc0c-ps-gz) p.5; answer 11 pp.38-39

### Results

- **theorem** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf0c/7.1.2/), p. 5 (draft pagination); observed): For n = 4 the footprint heuristic attains U(f) = C(f) for every function (stated, p.5); for canalizing chains (no XOR) it does not: Uc reaches 14 while the true cost Cc never exceeds 10 (answer 20).
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc0c-ps-gz) p.5; answer 20 pp.40-41; recomputed: [`research/inventory/pf0c-boolean-evaluation/tools/chains4.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/chains4.c) (exhaustive canonical enumeration) + analyse_n4.py, output [`research/inventory/pf0c-boolean-evaluation/data/reproduction-run.txt:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/data/reproduction-run.txt:) U = C for all 65536 functions, and the printed Uc column reproduced

### Examples

- **example** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf0c/7.1.2/), p. 16 (draft pagination); observed): Seven-segment hex display (42): separate costs a..g = 5, 6, 6, 6, 5, 5, 4 (total 37); greedy footprints give one 22-step chain (43). Function e has footprint {x1 xor x4, x2 and not x3, x2 or x3}; a has {x1 xor x3, x2 and x3}. With don't-cares for inputs above 9 (44) the costs drop to 3, 2, 2, 5, 2, 3, 4 and a 13-step chain results (45).
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc0c-ps-gz) p.16-18; all costs, both footprints and both chains executed by [`research/inventory/pf0c-boolean-evaluation/tools/checks_text.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/checks_text.py) (chain values match every specified output)
- **example** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf0c/) [§7.1.2, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf0c/7.1.2/exercises/), p. 33 (draft pagination); observed): An S-box whose four coordinate functions (179a, 63e8, 5b26, 3e29) all have cost 7 gets a 17-step greedy chain (answer 59); C(f1f2f3f4) = 28 is not reached because the initial footprints are large. Knuth's later errata for Volume 4A (dated 25.03.24) replace this with a 15-step chain found by Runge's hungry search.
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc0c-ps-gz) p.33; answer 59 p.49; sources/knuth/errata/err4a.textxt (4a.572, answer 59); coordinate tables, costs and the 17-step chain executed by [`research/inventory/pf0c-boolean-evaluation/tools/checks_text.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/checks_text.py)

## Where it is treated

| How | Section |
|---|---|
| defined | pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf0c/7.1.2/) |
| defined | v4f0 [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4f0/7.1.2/) |
| defined | v4a [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4a/7.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → variant-of | [Algorithm L (Find normal lengths)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/algorithm-7-1-2l/) | (observed) | pf0c p.5 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc0c-ps-gz)) |
| → applied-to | [Boolean chain (straight-line Boolean computation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/boolean-chain/) | (observed) | pf0c p.5 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc0c-ps-gz)) |
| ← exemplified by | [4 x 4-bit S-boxes whose coordinates all have cost 7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/cost-seven-s-box/) | (observed) | pf0c p.49 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc0c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4a.textxt:57`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/errata/#err4a-textxt-57) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4a/) | p. 562, replacement for the first part of answer 11 | answer | First part of answer 11 replaced: the subtle point is that j must decrease in step U3 so all cost r-1 cases are found before list r-1 is examined; normal functions x_(n+1)..x_m may also be given at cost 0. | (observed) |
| [`err4a.textxt:59`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/errata/#err4a-textxt-59) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4a/) | p. 571, replacement for opening lines of answer 54 | answer | Opening lines of answer 54 replaced: Runge's hungry search gives a 13-step chain, listed, in place of the earlier greedy-footprint discussion. | (observed) |
| [`err4a.textxt:61`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/errata/#err4a-textxt-61) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4a/) | p. 572, replacement for first lines of answer 59 | answer | First lines of answer 59 replaced: greedy footprints give a 17-step chain and Runge's hungry search gives 15 steps, with the chain listed. | (observed) |
| [`err4a.textxt:18`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/errata/#err4a-textxt-18) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4a/) | p. 113, replacement for {\eq(43)} and preceding lines | new-text | Replaces the end of the discussion of formula (43): a 22-step chain is superseded by Oliver Runge's 19-step chain found by a footprint-based "hungry search", listed in full for the seven outputs a-g. | (observed) |
| [`err4f0.textxt:74`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/errata/#err4f0-textxt-74) | [v4f0](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4f0/) | p. 182, line 1 | wording | Appropriate bit vector of weight 1 becomes the function's unique footprint vector. | (observed) |
| [`err4f0.textxt:75`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/errata/#err4f0-textxt-75) | [v4f0](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4f0/) | p. 182, replacement for step U6 | algorithm | Step U6 of Algorithm U is replaced, now treating a missing, larger or equal footprint value separately. | (observed) |
| [`err4f0.textxt:77`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/errata/#err4f0-textxt-77) | [v4f0](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4f0/) | p. 184, addendum to answer 21 | history | Adds an addendum: a vacuum-tube variant of the footprint method shows the hardest 4-variable function has cost at most 18, with a printed circuit. | (observed) |
| [`err4f0.textxt:88`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/errata/#err4f0-textxt-88) | [v4f0](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4f0/) | p. 191, replacement for first six lines of answer 54 | algorithm | First six lines replaced by a greedy-footprint chain of length 14 printed in full. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf0c-boolean-evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/inventory/pf0c-boolean-evaluation/) | `research/inventory/pf0c-boolean-evaluation/` | 5 observation, 3 next, 1 finding, 1 disagreement | 14 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/msc2020/) | [`68W01`](https://zbmath.org/classification/?q=cc%3A68W01) General topics in the theory of algorithms | broader external class | (observed) | code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0c ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc0c-ps-gz), sha256 413e1f3b…) p.5, p.17: the footprint heuristic extends Algorithm L with upper bounds U(f) and footprints; greedy footprints synthesise chains; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0c-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/msc2020/) | [`94C11`](https://zbmath.org/classification/?q=cc%3A94C11) Switching theory, applications of Boolean algebras to circuits and networks | related | (observed) | code and label 'Switching theory, applications of Boolean algebras to circuits and networks' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0c ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc0c-ps-gz), sha256 413e1f3b…) p.16, p.17: applied to the seven-segment display logic, one 22-step chain for segments a..g; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0c-facets-second-reader)) |
