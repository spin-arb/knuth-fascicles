# Conway's Game of Life

> Conway's two-state 3x3 cellular automaton on bitmaps (birth on 3 live neighbours, survival on 2 or 3); in 7.2.2.2 it is the instructive testbed for bounded model checking, with SAT finding predecessors, gliders, oscillators and eaters.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/game-of-life/

Concept `game-of-life`, type mathematical-object.

# Conway's Game of Life

Conway's two-state 3x3 cellular automaton on bitmaps (birth on 3 live neighbours, survival on 2 or 3); in 7.2.2.2 it is the instructive testbed for bounded model checking, with SAT finding predecessors, gliders, oscillators and eaters.

- **Record**: `game-of-life` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/game-of-life.toml))
- **Type**: mathematical-object
- **Aliases**: Life

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 17 (draft pagination); observed): A cell is alive at t+1 iff it has exactly 3 live neighbours, or 2 and is alive at t; equivalently x' = \[2 \< sum of the eight neighbours + x/2 \< 4\] (eq. (35)).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.17
- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 18 (draft pagination); observed): A mobile Life path: no cell alive five steps in a row (clauses (36)) and Xr not dead.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.18

### How it works

- **construction** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 18 (draft pagination); observed): Cells x_tij with all cells outside a finite region assumed dead; three live cells in a row on the region's edge are forbidden so nothing outside is born. The rule needs 190 long clauses per interior cell without auxiliaries, or about 63 clauses of size \<= 3 with about 14 auxiliary variables per cell via a binary tree of shared neighbour sums (exercise 65).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.18

### Results

- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 17 (draft pagination); observed): Life is a deterministic 'no-player game' yet universal: every finite discrete deterministic system can be simulated by some finite initial state (Berlekamp, Conway and Guy, Winning Ways (2004), Chapter 25).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.17

### Cost and measurements

- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 18 (draft pagination); observed): Fig. 35, three transitions on a 7x15 frame (105 variables per state, 315 unknown): a four-step predecessor of the target was unsatisfiable (about 34,000 clauses in 9000 variables, 10 gigamems with Algorithm C); a three-step one with at most 39 live initial cells took 17 gigamems, and is optimal since at most 38 is unsatisfiable (12 gigamems).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.18

### Examples

- **example** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 19 (draft pagination); observed): On an 8x8 board with populations 1..5, SAT finds R. K. Guy's glider (1970), which reproduces itself shifted diagonally every four steps; with populations 6..10 and r = 8 it finds paths ending in oscillators of period 2, a still life (period 1), and a Methuselah (Gardner: population under 10, not stable within 50 generations) that settles to period 2 at time 177. Symmetry can be gained but never lost.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.19
- **example** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 20 (draft pagination); observed): Eaters: a still life that absorbs a glider and restores itself (38); Algorithm C finds R. W. Gosper's four-step eater (1971) in about 100 megamems (39).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.20

### Limitations

- **limitation** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 19 (draft pagination); observed): SAT solvers are basically useless for Methuselahs: the state space is too large.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.19

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [3x3 cellular automaton on a bitmap](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/cellular-automaton-3x3/) | (observed) | pf6a p.17: a 3x3 cellular automaton ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz)) |
| → exemplifies | [Bounded model checking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/bounded-model-checking/) | (observed) | pf6a p.17 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz)) |
| ← approached by | [Bounded model checking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/bounded-model-checking/) | (observed) | pf6a pp.17-20 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf6a-sat-applications](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/inventory/pf6a-sat-applications/) | `research/inventory/pf6a-sat-applications/` | 5  | 3 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`37B15`](https://zbmath.org/classification/?q=cc%3A37B15) Dynamical aspects of cellular automata | related | (provisional) | code and label 'Dynamical aspects of cellular automata' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`68Q80`](https://zbmath.org/classification/?q=cc%3A68Q80) Cellular automata (computational aspects) | broader external class | (provisional) | code and label 'Cellular automata (computational aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`00A08`](https://zbmath.org/classification/?q=cc%3A00A08) Recreational mathematics | related | (provisional) | code and label 'Recreational mathematics' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/wikidata/) | [`Q244615`](https://www.wikidata.org/wiki/Q244615) | exact match | (provisional) | Wikidata item 'Conway's Game of Life' (enwiki sitelink by title) read through the Wikidata Query Service 2026-12-08 ([`research/inventory/pf6a-sat-applications/data/wqs-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf6a-sat-applications/data/wqs-20261208.json)); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
