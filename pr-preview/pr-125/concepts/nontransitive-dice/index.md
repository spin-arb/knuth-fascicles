# Nontransitive dice

> Three dice A, B, C with A beating B, B beating C and C beating A, each with probability 5/9 in MPR's first example; Fibonacci-sized dice approach the optimum 1/phi. Related exercises give Lake Wobegon dice (each likelier than not to beat the average) and a nontransitive Bingo.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/concepts/nontransitive-dice/

Concept `nontransitive-dice`, type puzzle.

# Nontransitive dice

Three dice A, B, C with A beating B, B beating C and C beating A, each with probability 5/9 in MPR's first example; Fibonacci-sized dice approach the optimum 1/phi. Related exercises give Lake Wobegon dice (each likelier than not to beat the average) and a nontransitive Bingo.

- **Record**: `nontransitive-dice` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/nontransitive-dice.toml))
- **Type**: puzzle
- **Aliases**: Fibonacci dice, Lake Wobegon dice, Nontransitive Bingo, NanoBingo

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **construction** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/works/pf5a/) [§mpr, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/works/pf5a/mpr/exercises/), p. 27 (draft pagination); observed): Fibonacci dice: A has F(m-2) faces 1 and F(m-1) faces 4, B has Fm faces 3, C has F(m-1) faces 2 and F(m-2) faces 5; Pr(C \> A) = F(m-2)F(m+1)/Fm^2 with F(m-2)F(m+1) = F(m-1)Fm - (-1)^m. Part (b) has a unique solution using at most six spots per face.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/sources/#src-fasc5a-ps-gz) p.27 (answer 1)

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/works/pf5a/mpr/), p. 12 (draft pagination); observed): min(Pr(A \> B), Pr(B \> C), Pr(C \> A)) \< 1/phi for any number of faces, so the Fibonacci construction is asymptotically optimal.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/sources/#src-fasc5a-ps-gz) p.12 (exercise 2)

### Examples

- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/works/pf5a/mpr/), p. 12 (draft pagination); observed): Three six-sided dice with Pr(A \> B) = Pr(B \> C) = Pr(C \> A) = 5/9; part (b) asks for dice exceeding 5/9; Fibonacci dice with Fm faces achieve F(m-1)/Fm for two pairs and F(m-1)/Fm +- 1/Fm^2 for the third.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/sources/#src-fasc5a-ps-gz) p.12 (exercise 1)
- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/works/pf5a/mpr/), p. 12 (draft pagination); observed): Lake Wobegon dice: three dice each beating the average of the three rolls with probability at least 16/27 (exercise 3); Nontransitive Bingo on NanoBingo cards (exercise 4).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/sources/#src-fasc5a-ps-gz) p.12 (exercises 3-4)

### History

- **history** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/works/pf5a/) [§mpr, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/works/pf5a/mpr/exercises/), p. 27 (draft pagination); observed): R. P. Savage, Jr., AMM 101 (1994), 429-436 (n faces give 1/phi - O(1/n)); J. Buhler, R. Graham and A. Hales, AMM 125 (2018), 387-399.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/sources/#src-fasc5a-ps-gz) p.27 (answer 1)

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → attributed-to | `person:r-p-savage` (no concept record yet) | (observed) | pf5a:mpr p.27 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/sources/#src-fasc5a-ps-gz)): answer 1 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

No external classifications recorded yet.
