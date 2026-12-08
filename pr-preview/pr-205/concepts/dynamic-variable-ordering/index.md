# Dynamic ordering of choices

> Letting each node of a backtrack search decide which variable to branch on next (and in what order to try its values) from the current state, rather than fixing the order x1, x2, ..., xn; the classic rule branches on a variable with the fewest remaining legal values, making forced moves (one value l

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/dynamic-variable-ordering/

Concept `dynamic-variable-ordering`, type technique.

# Dynamic ordering of choices

Letting each node of a backtrack search decide which variable to branch on next (and in what order to try its values) from the current state, rather than fixing the order x1, x2, ..., xn; the classic rule branches on a variable with the fewest remaining legal values, making forced moves (one value left) first.

- **Record**: `dynamic-variable-ordering` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/dynamic-variable-ordering.toml))
- **Type**: technique
- **Aliases**: dynamic ordering, search rearrangement, fewest remaining choices, variable ordering heuristics

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5b/7.2.2/), p. 11 (draft pagination); observed): Each node keeps a frame recording the variable it branches on and the value chosen, together a 'move'. Variables are named by what they represent (for commafree codes, one variable per cyclic class, x0001 ... x1222 when m = 3) rather than by position.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5b-ps-gz) pp.10-11
- **definition** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/) [§7.2.2.1, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/7.2.2.1/exercises/), p. 61 (draft pagination); observed): Exercise 9: branch on an item whose list length LEN(i) is minimum, ties going to the first such item; called the 'minimum remaining values' (MRV) heuristic. Exercise 10: MRV can mislead when short lists carry little information, so items named with a leading '#' are chosen only when LEN \<= 1 or nothing else remains.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5c-ps-gz) p.61 (exercises 9-10)
- **assumption** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5b/7.2.2/), p. 11 (draft pagination); observed): Planning must cost less than it saves: dynamic ordering pays only with data structures that answer 'how many candidates remain for this variable?' cheaply and are cheap to update and downdate (motivating the sequential lists and reversible memory of the same section).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5b-ps-gz) p.11

### How it works

- **method** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5b/7.2.2/), p. 11 (draft pagination); observed): Branch on forced variables first, then on the variable with fewest remaining choices: in the m = 3 commafree example, after x0001 = 0001 and x0011 = 0011 five moves are forced, and branching on x0012 (two choices left) beats x0122 (three).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5b-ps-gz) p.11
- **method** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5b/7.2.2/), p. 11 (draft pagination); observed): After a subtree is exhausted the ordering may change again: having explored every case with x0011 = 0011, the search need not try the next value of x0011, but must remember that 0011 is excluded until x0001 changes; branching next on x0012 \<- 0012 immediately forces six further moves.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5b-ps-gz) p.11
- **method** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5b/) [§7.2.2, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5b/7.2.2/exercises/), p. 30 (draft pagination); observed): Refinement in Algorithm 7.2.2C: among classes tied at more than one remaining candidate, prefer the candidate that would eliminate the most others through the poison list ('max kill'); experiments show it slightly beats choosing by remaining count alone.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5b-ps-gz) exercise 44 p.30; answer p.42
- **method** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 66 (draft pagination); observed): Without MRV, binary branching suits better: after exploring item i covered by option o, the heuristic may next branch on a different item (exercise 320).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.66
- **method** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 68 (draft pagination); observed): FRB (failure rate based; H. Li, M. Yin and Z. Li, LIPIcs 210, 2021): each primary item keeps FR(i) (initially 0.5) and TRY(i) (initially 1); after trying to cover i, TRY increases and FR moves to FR/TRY on success or FR + (1 - FR)/TRY on failure, failure meaning another item lost its last option (eq. (123)); branch on minimum SIZE(i)/FR(i) (eq. (124)). It is dual to WTD, crediting the item tried rather than the item wiped out; after m tries FR is an odd multiple of 1/(2m+2), exact in floating point.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.68
- **method** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/7.2.2.1/), p. 5 (draft pagination); observed): Step X3 of Algorithm X leaves open which uncovered item to branch on, recommending the MRV heuristic of exercise 9.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5c-ps-gz) p.5 (step X3)

### Cost and measurements

- **cost** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/7.2.2.1/), p. 8 (draft pagination); observed): Because step X3 takes the first item of minimum length, the order of primary items matters: all 16-queens solutions take 76 G mems in the natural order r1, c1, r2, c2, ... and 40 G mems in organ-pipe order, against 9 G mems for Algorithm 7.2.2W.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5c-ps-gz) p.8
- **data** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 66 (draft pagination); observed): MRV's own cost is small: at most 8% of the running time in table (120) except Problem R; in Problem L about 33 G of 814.7 G is spent in step C2, and in C, O, U and W it is negligible, which invites spending more effort on the choice.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.66
- **data** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 69 (draft pagination); observed): On fourteen benchmarks (table (125)) MRV (Algorithm C+) won 8, WTD 3 and FRB 3: e.g. Problem Y MRV 23.6 G, WTD 6.6 G, FRB 2.6 G; Problem J (24 independent copies of a small option set on which MRV has 'bad focus') MRV 50.3 G against 0.8 M for WTD and 1.9 M for FRB. FRB takes 11.0 G on queens-and-knights against 7.9 G for MRV.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.69
- **data** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 76 (draft pagination); observed): On Problem P (prime queen attacking, 10 x 10) FRB with FC unexpectedly came second only to DC methods.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.76

### Limitations

- **limitation** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5b/7.2.2/), p. 24 (draft pagination); observed): Does not avoid the product blow-up of independent subproblems: with dynamic ordering the tree for G AND H is still essentially the product of the two trees (factor the problem instead).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5b-ps-gz) p.24

### History

- **history** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5b/7.2.2/), p. 26 (draft pagination); observed): Golomb and Baumert (JACM 12, 1965) introduced dynamic ordering by branching on variables with the fewest remaining choices.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5b-ps-gz) p.26

## Where it is treated

| How | Section |
|---|---|
| defined | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5b/7.2.2/) |
| defined | v4f5 [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f5/7.2.2/) |
| defined | v4b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4b/7.2.2/) |
| occurs | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/) |
| occurs | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/7.2.2.1/) |
| occurs | v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f7/7.2.2.3/) |
| occurs | v4f5 [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f5/7.2.2.1/) |
| occurs | v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4b/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Constraint satisfaction problem (CSP)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/constraint-satisfaction-problem/) | (observed) | pf7a pp.65-69 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz)) |
| → applied-to | [Exact covering with colors (XCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/xcc-problem/) | (observed) | pf7a pp.65-69 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz)) |
| → requires | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/backtracking/) | (observed) | pf5b:7.2.2 pp.10-11 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5b-ps-gz)) |
| → applied-to | [Commafree codes](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/commafree-code/) | (observed) | pf5b:7.2.2 pp.10-11 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5b-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2C (Four-letter commafree codes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/algorithm-7-2-2c/) | (observed) | pf5b:7.2.2 p.18 step C2 and exercise 44 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5b-ps-gz)) |
| ← specialised by | [WTD (weighted) variable ordering, dom/wdeg](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/dom-wdeg-heuristic/) | (observed) | pf7a p.67 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz)) |
| ← specialised by | [MRV heuristic (minimum remaining values)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/mrv-heuristic/) | (observed) | read on pf5b ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5b-ps-gz), sha256 0e8695be…) p.26: pf5b p.10 introduces dynamic ordering of choices and p.26 traces the idea of dynamic ordering by branching on variables with the fewest remaining choices (margin: minimum remaining values); pf5c p.61 exercise 9 names that choice MRV (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader); first reading: pf5c:7.2.2.1 exercise 9 (p.61) ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5c-ps-gz)) names MRV; pf5b:7.2.2 subsection 'Dynamic ordering of choices' p.10 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5b-ps-gz)); the link is our reading, target owned by fascicle-inventory--concepts-backtracking) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f1.textxt:100`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f1-textxt-100) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f1/) | p. 214, in answer 152 | new-text | Adds results on sifting for the hundred-variable case (node counts before and after) and a record ordering found by F. Stappers in 2010. | (observed) |
| [`err4f1.textxt:45`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f1-textxt-45) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f1/) | p. 113, line 11 after {\eq(107)} | typo | Adds the missing 'has' in 'has been entirely computed'. | (observed) |
| [`err4f7.textxt:43`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f7-textxt-43) | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f7/) | p. 68, at the left of {\eq(123)} | notation | Changes the equality sign at the left of (123) to an assignment arrow for the quantity FR(i). | (observed) |
| [`err4f7.textxt:271`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f7-textxt-271) | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f7/) | p. 230, lines $-3$ and $-2$ of answer 331 | algorithm | Rewrites the end of answer 331 with explicit updates of TRY(i) and the failure rate FR(i) in steps C7+ and later, replacing a reference to step C8+. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |
| [printed-pf5-pf6-draft-unknowns](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/printed-pf5-pf6-draft-unknowns/) | `research/inventory/printed-pf5-pf6-draft-unknowns/` | 4  | 4 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`68T20`](https://zbmath.org/classification/?q=cc%3A68T20) Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.) | broader external class | (observed) | code and label 'Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf5b ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5b-ps-gz), sha256 0e8695be…) p.10: dynamic ordering of choices lets each branch choose its next variable; p.26 traces it to branching on variables with the fewest remaining choices: a search strategy within the class; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/acm-ccs-2012/) | `10010147.10010178.10010205.10010206` | related | (observed) | concept 'Computing methodologies → Artificial intelligence → Search methodologies → Heuristic function construction' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); match strength is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader:) concept 'Computing methodologies > Artificial intelligence > Search methodologies > Heuristic function construction' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); read on pf5b ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5b-ps-gz), sha256 0e8695be…) p.10: match corrected from broadMatch to relatedMatch: dynamic ordering chooses which variable to branch on next from the current state (pp.10-11); 'Heuristic function construction' is the construction of heuristic evaluation functions, of which a branching rule is not an instance, so related rather than narrower; in the pinned file, 'Backtracking' (10003752.10003809.10011254.10011255) and 'Discrete space search' (10010147.10010178.10010205.10010207) are candidate broader concepts for a further reader (no new facet added); kept provisional (one reader for the correction); further reading 2026-12-08, [`research/crosswalk/prefascicle-corrections-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader:) concept 'Computing methodologies > Artificial intelligence > Search methodologies > Heuristic function construction' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched 2026-12-08, digest checked); read on pf5b ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5b-ps-gz), sha256 0e8695be…, digest checked) pp.10-11: dynamic ordering picks the next branching variable from the current state (p.10, adapted into Algorithms B and W on p.11); a branching heuristic is associated with, not an instance of, the construction of heuristic functions; match agreed by this further reader, so the placement now has two readers; match strength is a classification judgement |
