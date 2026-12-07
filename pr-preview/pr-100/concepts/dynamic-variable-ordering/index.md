# Dynamic ordering of choices (minimum remaining values)

> Letting each node of a backtrack search decide which variable to branch on next (and in what order to try its values) from the current state, rather than fixing the order x1, x2, ..., xn; the classic rule branches on a variable with the fewest remaining legal values, making forced moves (one value l

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/dynamic-variable-ordering/

Concept `dynamic-variable-ordering`, type technique.

# Dynamic ordering of choices (minimum remaining values)

Letting each node of a backtrack search decide which variable to branch on next (and in what order to try its values) from the current state, rather than fixing the order x1, x2, ..., xn; the classic rule branches on a variable with the fewest remaining legal values, making forced moves (one value left) first.

- **Record**: `dynamic-variable-ordering` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/dynamic-variable-ordering.toml))
- **Type**: technique
- **Aliases**: dynamic ordering, search rearrangement, minimum remaining values, MRV, fewest remaining choices

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/works/pf5b/7.2.2/), p. 11 (draft pagination); observed): Each node keeps a frame recording the variable it branches on and the value chosen, together a 'move'. Variables are named by what they represent (for commafree codes, one variable per cyclic class, x0001 ... x1222 when m = 3) rather than by position.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-fasc5b-ps-gz) pp.10-11
- **assumption** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/works/pf5b/7.2.2/), p. 11 (draft pagination); observed): Planning must cost less than it saves: dynamic ordering pays only with data structures that answer 'how many candidates remain for this variable?' cheaply and are cheap to update and downdate (motivating the sequential lists and reversible memory of the same section).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-fasc5b-ps-gz) p.11

### How it works

- **method** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/works/pf5b/7.2.2/), p. 11 (draft pagination); observed): Branch on forced variables first, then on the variable with fewest remaining choices: in the m = 3 commafree example, after x0001 = 0001 and x0011 = 0011 five moves are forced, and branching on x0012 (two choices left) beats x0122 (three).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-fasc5b-ps-gz) p.11
- **method** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/works/pf5b/7.2.2/), p. 11 (draft pagination); observed): After a subtree is exhausted the ordering may change again: having explored every case with x0011 = 0011, the search need not try the next value of x0011, but must remember that 0011 is excluded until x0001 changes; branching next on x0012 \<- 0012 immediately forces six further moves.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-fasc5b-ps-gz) p.11
- **method** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/works/pf5b/) [§7.2.2, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/works/pf5b/7.2.2/exercises/), p. 30 (draft pagination); observed): Refinement in Algorithm 7.2.2C: among classes tied at more than one remaining candidate, prefer the candidate that would eliminate the most others through the poison list ('max kill'); experiments show it slightly beats choosing by remaining count alone.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-fasc5b-ps-gz) exercise 44 p.30; answer p.42

### Limitations

- **limitation** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/works/pf5b/7.2.2/), p. 24 (draft pagination); observed): Does not avoid the product blow-up of independent subproblems: with dynamic ordering the tree for G AND H is still essentially the product of the two trees (factor the problem instead).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-fasc5b-ps-gz) p.24

### History

- **history** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/works/pf5b/7.2.2/), p. 26 (draft pagination); observed): Golomb and Baumert (JACM 12, 1965) introduced dynamic ordering by branching on variables with the fewest remaining choices.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-fasc5b-ps-gz) p.26

## Where it is treated

| How | Section |
|---|---|
| defined | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/works/pf5b/7.2.2/) |
| uses (unit record) | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/works/pf5c/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/backtracking/) | (observed) | pf5b:7.2.2 pp.10-11 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-fasc5b-ps-gz)) |
| → applied-to | [Commafree codes](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/commafree-code/) | (observed) | pf5b:7.2.2 pp.10-11 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-fasc5b-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2C (Four-letter commafree codes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/algorithm-7-2-2c/) | (observed) | pf5b:7.2.2 p.18 step C2 and exercise 44 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-fasc5b-ps-gz)) |
| ← specialised by | [MRV heuristic (minimum remaining values)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/mrv-heuristic/) | (provisional) | pf5c:7.2.2.1 exercise 9 (p.61) ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-fasc5c-ps-gz)) names MRV; pf5b:7.2.2 subsection 'Dynamic ordering of choices' p.10 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-fasc5b-ps-gz)); the link is our reading, target owned by fascicle-inventory--concepts-backtracking |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f1.textxt:100`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/errata/#err4f1-textxt-100) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/works/v4f1/) | p. 214, in answer 152 | new-text | Adds results on sifting for the hundred-variable case (node counts before and after) and a record ordering found by F. Stappers in 2010. | (observed) |
| [`err4f1.textxt:45`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/errata/#err4f1-textxt-45) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/works/v4f1/) | p. 113, line 11 after {\eq(107)} | typo | Adds the missing 'has' in 'has been entirely computed'. | (observed) |
| [`err4f7.textxt:43`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/errata/#err4f7-textxt-43) | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/works/v4f7/) | p. 68, at the left of {\eq(123)} | notation | Changes the equality sign at the left of (123) to an assignment arrow for the quantity FR(i). | (observed) |
| [`err4f7.textxt:271`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/errata/#err4f7-textxt-271) | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/works/v4f7/) | p. 230, lines $-3$ and $-2$ of answer 331 | algorithm | Rewrites the end of answer 331 with explicit updates of TRY(i) and the failure rate FR(i) in steps C7+ and later, replacing a reference to step C8+. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/research/inventory/concepts-backtracking/) | `research/inventory/concepts-backtracking/` | 2 observation, 1 operation, 1 obstruction, 1 conjecture | – |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/classifications/msc2020/) | [`68T20`](https://zbmath.org/classification/?q=cc%3A68T20) Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.) | broader external class | (observed) | MSC2020 'Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.)'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
