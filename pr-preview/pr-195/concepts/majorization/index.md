# Majorization of partitions

> The partial order on partitions of n in which alpha majorizes beta when every prefix sum of alpha is at least the corresponding prefix sum of beta; it forms a lattice (Fig. 32 draws it for n = 12) and underlies the Gale-Ryser and Muirhead theorems. In pf3b it is introduced and developed entirely in 

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/majorization/

Concept `majorization`, type mathematical-object.

# Majorization of partitions

The partial order on partitions of n in which alpha majorizes beta when every prefix sum of alpha is at least the corresponding prefix sum of beta; it forms a lattice (Fig. 32 draws it for n = 12) and underlies the Gale-Ryser and Muirhead theorems. In pf3b it is introduced and developed entirely in exercises 54-58 and their answers (pp.22-24, 59-62).

- **Record**: `majorization` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/majorization.toml))
- **Type**: mathematical-object
- **Aliases**: dominance order, alpha majorizes beta, alpha >= beta (majorization)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0a/7/), p. 30 (draft pagination); observed): Section 7 introduces majorization for degree sequences: d majorizes d' when both are partitions of the same integer and every prefix sum of d is at least that of d'; any majorized sequence is reachable by unit transfers from an earlier to a later entry (55).
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0a-ps-gz) p.30
- **definition** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf3b/) [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf3b/7.2.1.4/), p. 22 (draft pagination); observed): alpha = a1 a2 ... majorizes beta = b1 b2 ... (partitions of the same n) when a1 + ... + ak \>= b1 + ... + bk for all k \>= 0.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc3b-ps-gz) p.22 (exercise 54)

### How it works

- **construction** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf3b/7.2.1.4/exercises/), p. 59 (draft pagination); observed): Meet: c_k = min(a1+...+ak, b1+...+bk) - (c1+...+c_(k-1)) is a partition and the greatest lower bound; join = (alpha^T meet beta^T)^T, because the analogous max recurrence can fail. The meet has max(l,m) parts and the join min(l,m) parts for alpha, beta with l and m parts.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc3b-ps-gz) p.59 (answer 54(c)-(e)); reference T. Brylawski (1973)
- **construction** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf3b/7.2.1.4/exercises/), p. 60 (draft pagination); observed): All partitions in an interval lambda \<= alpha \<= mu can be generated in colex order, maintaining alpha and alpha^T and using the meet of answer 54(c); partitions with m parts and largest part at most l form such an interval.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc3b-ps-gz) pp.23, 60-61 (exercise 56 and answer)

### Results

- **theorem** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0a/7/), p. 30 (draft pagination); observed): Used there to prove that majorized degree sequences stay graphical (Lemma 7M) and that Algorithm 7H is complete (Corollary 7H).
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0a-ps-gz) p.30-31
- **theorem** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf3b/7.2.1.4/exercises/), p. 59 (draft pagination); observed): Majorization implies lexicographic order, and alpha majorizes beta iff beta^T majorizes alpha^T.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc3b-ps-gz) p.59 (answer 54(a),(b))
- **theorem** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf3b/7.2.1.4/exercises/), p. 59 (draft pagination); observed): alpha covers beta iff beta arises from alpha by moving one dot from row l to row l+1 (b_k = a_k - \[k=l\] + \[k=l+1\]) or the conjugates are so related; on rim bit strings these are the rewrites 01 1^q 10 -\> 10 1^q 01 and 01 0^q 10 -\> 10 0^q 01.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc3b-ps-gz) pp.22, 59-60 (exercise 55(a),(b) and answer)
- **theorem** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf3b/7.2.1.4/exercises/), p. 60 (draft pagination); observed): A partition is minimal for the elementary dot-move relation iff its conjugate has distinct parts; every descending chain of such moves from alpha ends at the same minimal partition, with the same length.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc3b-ps-gz) pp.22, 60 (exercise 55(d),(e) and answer)
- **theorem** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf3b/7.2.1.4/exercises/), p. 61 (draft pagination); observed): Gale-Ryser: a 0-1 matrix with row-sum partition rho and column-sum partition kappa exists iff kappa^T majorizes rho.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc3b-ps-gz) pp.24, 61 (exercise 57 and answer)
- **theorem** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf3b/7.2.1.4/exercises/), p. 61 (draft pagination); observed): Muirhead: the symmetric mean of x^alpha is at least that of x^beta for all nonnegative x iff alpha majorizes beta; the arithmetic-geometric mean inequality is a special case.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc3b-ps-gz) pp.24, 61 (exercise 58 and answer)

### Cost and measurements

- **data** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf3b/7.2.1.4/exercises/), p. 60 (draft pagination); observed): The shortest chain of covers from n down to 1^n has length 2n - 4 for n \>= 3; the longest has a closed form in n2, n1 where n = C(n2,2) + C(n1,1) (C. Greene and D. J. Kleitman, 1986).
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc3b-ps-gz) p.60 (answer 55(h))

### Limitations

- **limitation** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf3b/7.2.1.4/exercises/), p. 59 (draft pagination); observed): Distinct parts are preserved by the meet but not by the join: (17 16 5 4 3 2) join (17 9 8 7 6) = (17 16 5 5 4), although the join preserves them throughout Fig. 32 (n = 12).
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc3b-ps-gz) p.59 (answer 54(f)); checked on the rendered page image
- **limitation** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf3b/) [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf3b/7.2.1.4/), p. 24 (draft pagination); observed): Which majorization intervals admit a Gray code is left as a research problem (rated 47).
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc3b-ps-gz) p.24 (exercise 63)

### History

- **history** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf3b/7.2.1.4/exercises/), p. 61 (draft pagination); observed): Earliest known appearance in R. F. Muirhead (1903); equivalent forms by M. O. Lorenz (1905, inequality of wealth) and I. Schur (1923); named by Hardy, Littlewood and Polya (1929).
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc3b-ps-gz) pp.61-62 (answer 58, historical notes)

## Where it is treated

| How | Section |
|---|---|
| defined | pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0a/7/) |
| defined | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f3/7.2.1.4/) |
| defined | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf3b/7.2.1.4/) |
| occurs | `pf0a:7:lemma-M` (no unit record yet) |
| occurs | `pf0a:7:cor-H` (no unit record yet) |
| occurs | `pf3b:7.2.1.4:ex-54` (no unit record yet) |
| occurs | `pf3b:7.2.1.4:ex-55` (no unit record yet) |
| occurs | `pf3b:7.2.1.4:ex-56` (no unit record yet) |
| occurs | `pf3b:7.2.1.4:ex-57` (no unit record yet) |
| occurs | `pf3b:7.2.1.4:ex-58` (no unit record yet) |
| occurs | `pf3b:7.2.1.4:ex-63` (no unit record yet) |
| occurs | `pf3b:7.2.1.4:fig-32` (no unit record yet) |
| occurs | `v4a:7.2.1.4:ex-54` (no unit record yet) |
| occurs | `v4a:7.2.1.4:ex-55` (no unit record yet) |
| occurs | `v4a:7.2.1.4:ex-56` (no unit record yet) |
| occurs | `v4a:7.2.1.4:ex-57` (no unit record yet) |
| occurs | `v4a:7.2.1.4:ex-58` (no unit record yet) |
| occurs | `v4a:7.2.1.4:ex-63` (no unit record yet) |
| uses (unit record) | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4a/7.2.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Graphical degree sequence](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/graphical-degree-sequence/) | (observed) | pf0a:7 p.30, Lemma M ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0a-ps-gz)) |
| → requires | [Partition of an integer](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/integer-partition/) | (observed) | pf3b p.22, exercise 54: defined on partitions alpha = a1 a2 ... |
| → requires | [Conjugate of a partition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/conjugate-partition/) | (observed) | pf3b p.59, answer 54(b),(d): conjugation reverses the order and gives the join |
| ← required by | [Gale-Ryser theorem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/gale-ryser-theorem/) | (observed) | pf3b:7.2.1.4 p.24 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc3b-ps-gz)): the condition |
| ← required by | [Graphical degree sequence](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/graphical-degree-sequence/) | (observed) | pf0a:7 p.30 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0a-ps-gz)) |
| ← required by | [Landau's theorem on tournament score vectors](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/landau-tournament-theorem/) | (observed) | pf3b:7.2.1.4 p.23 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc3b-ps-gz)): stated as an interval in the majorization order |
| ← required by | [Lemma 7M (majorized degree sequences stay graphical)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/lemma-7m/) | (observed) | pf0a:7 p.30 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0a-ps-gz)) |
| ← required by | [Muirhead's inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/muirhead-inequality/) | (observed) | pf3b:7.2.1.4 p.24 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc3b-ps-gz)): the condition |
| ← required by | [Optimally balanced partition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/optimally-balanced-partition/) | (observed) | pf3b:7.2.1.4 p.23 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc3b-ps-gz)): it is the minimum in the dominance order |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 54](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf3b/7.2.1.4/exercises/#ex-54-about) | concerns | decide, prove, design | (observed) |
| pf3b [§7.2.1.4 exercise 55](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf3b/7.2.1.4/exercises/#ex-55-about) | concerns | prove, characterise | (observed) |
| pf3b [§7.2.1.4 exercise 56](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf3b/7.2.1.4/exercises/#ex-56-about) | concerns | design | (observed) |
| pf3b [§7.2.1.4 exercise 57](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf3b/7.2.1.4/exercises/#ex-57-about) | concerns | prove | (observed) |
| pf3b [§7.2.1.4 exercise 58](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf3b/7.2.1.4/exercises/#ex-58-about) | concerns | prove | (observed) |
| pf3b [§7.2.1.4 exercise 63](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf3b/7.2.1.4/exercises/#ex-63-about) | concerns | open problem | (observed) |

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:420`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/errata/#all4a-pre-ps-gz-420) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4a/) | p. 755, a better solution to answer 54(b) | answer | A better solution to answer 54(b): via the Ferrers diagram, majorization implies an inequality between sums of min(k, a_j) and min(k, b_j), proved for all k. | (observed) |
| [`err4f0.textxt:66`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/errata/#err4f0-textxt-66) | [v4f0](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f0/) | p. 173, replacement for answer 109(d) | answer | Part (d) of answer 109 is replaced: a distributive mixed-radix majorization lattice, with Stanley's observation that the figure is the order-ideal lattice of a triangular grid. | (observed) |
| [`err4f3.textxt:162`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/errata/#err4f3-textxt-162) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f3/) | p. 118, part {(b)} of answer 54 | math | n-kl becomes n+kl in three places. | (observed) |
| [`err4f3.textxt:163`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/errata/#err4f3-textxt-163) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f3/) | p. 118, line 3 of answer 54 | math | Subscript a'_k becomes a'_l in line 3. | (observed) |
| [`err4f3.textxt:164`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/errata/#err4f3-textxt-164) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f3/) | p. 118, the end of answer 54{(c)} | math | Replaces the inequality chain at the end of part (c) by a corrected min-based chain. | (observed) |
| [`err4f3.textxt:165`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/errata/#err4f3-textxt-165) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f3/) | p. 118, in part {(f)} of answer 54 | math | Part (f) is specialised to the join and illustrated with an example from Fig. 52. | (observed) |
| [`err4f3.textxt:166`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/errata/#err4f3-textxt-166) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f3/) | p. 118, and 119, simplification of answer {55(a)} | algorithm | Simplifies answer 55(a): defines k, l and m directly and gives the two cases for c. | (observed) |
| [`err4f3.textxt:76`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/errata/#err4f3-textxt-76) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f3/) | p. 58, line 1 of exercise 54 | exercise | Exercise 54 now defines majorization of one partition by another before using it. | (observed) |
| [`err4f3.textxt:77`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/errata/#err4f3-textxt-77) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f3/) | p. 58, line 9 of exercise 55 | exercise | A condition in exercise 55 is strengthened with a second inequality. | (observed) |
| [`err4f3.textxt:79`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/errata/#err4f3-textxt-79) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f3/) | p. 60, line 2 of exercise 57 | exercise | Exercise 57 adds that rows and columns can be permuted into nonincreasing order. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concept-majorization](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/inventory/concept-majorization/) | `research/inventory/concept-majorization/` | – | – |
| [printed-7-2-1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/inventory/printed-7-2-1-concept-locators/) | `research/inventory/printed-7-2-1-concept-locators/` | 5  | 4 |
| [v4f3-concepts-printed: Fascicle 3 concepts located in print, facets second-read](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/inventory/v4f3-concepts-printed/) | `research/inventory/v4f3-concepts-printed/` | 3 observation | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikidata/) | [`Q5290288`](https://www.wikidata.org/wiki/Q5290288) | exact match | (observed) | Wikidata SPARQL ([`research/inventory/concept-majorization/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concept-majorization/data/authority-pins.tsv)): item 'dominance order', described as a partial order on the partitions of a positive integer |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikidata/) | [`Q1994695`](https://www.wikidata.org/wiki/Q1994695) | broader external class | (observed) | Wikidata SPARQL ([`research/inventory/concept-majorization/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concept-majorization/data/authority-pins.tsv)): item 'majorization', a preorder on real vectors, of which the partition order is the integer case |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikipedia/) | [`en:Dominance_order`](https://en.wikipedia.org/wiki/Dominance_order) | exact match | (observed) | enwiki sitelink of Q5290288 ([`research/inventory/concept-majorization/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concept-majorization/data/authority-pins.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikipedia/) | [`en:Majorization`](https://en.wikipedia.org/wiki/Majorization) | broader external class | (observed) | enwiki sitelink of Q1994695 ([`research/inventory/concept-majorization/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concept-majorization/data/authority-pins.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/msc2020/) | [`05A17`](https://zbmath.org/classification/?q=cc%3A05A17) Combinatorial aspects of partitions of integers | broader external class | (observed) | [`inventory/vocabularies/msc2020/codes.tsv:`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/codes.tsv:) code exists with this label; classification judgement; second reading 2026-12-07 ([`research/inventory/v4f3-concepts-printed/data/facet-review.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/facet-review.tsv)): scope 'Combinatorial aspects of partitions of integers' covers it, broadMatch confirmed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/msc2020/) | [`06A07`](https://zbmath.org/classification/?q=cc%3A06A07) Combinatorics of partially ordered sets | broader external class | (observed) | [`inventory/vocabularies/msc2020/codes.tsv:`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/codes.tsv:) code exists with this label; classification judgement (a lattice on partitions); second reading 2026-12-07 ([`research/inventory/v4f3-concepts-printed/data/facet-review.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/facet-review.tsv)): scope 'Combinatorics of partially ordered sets' covers it, broadMatch confirmed |
