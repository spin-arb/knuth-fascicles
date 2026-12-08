# Dancing links

> Delete a node from a doubly linked list but leave its own links intact, so that the deletion can later be undone in O(1) exactly; Knuth's mechanism for undoing changes during backtracking, and the engine of Algorithms 7.2.2.1X, C, M, P and Z.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/dancing-links/

Concept `dancing-links`, type technique.

# Dancing links

Delete a node from a doubly linked list but leave its own links intact, so that the deletion can later be undone in O(1) exactly; Knuth's mechanism for undoing changes during backtracking, and the engine of Algorithms 7.2.2.1X, C, M, P and Z.

- **Record**: `dancing-links` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/dancing-links.toml))
- **Type**: technique
- **Aliases**: DLX, dancing-links trick, reversible deletion from doubly linked lists

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/7.2.2.1/), p. 1 (draft pagination); observed): Delete X by RLINK(LLINK(X)) \<- RLINK(X), LLINK(RLINK(X)) \<- LLINK(X), leaving LLINK(X) and RLINK(X) unchanged (no recycling to AVAIL, no clearing to null); undo by RLINK(LLINK(X)) \<- X, LLINK(RLINK(X)) \<- X.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz) p.1

### How it works

- **method** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/7.2.2.1/), p. 4 (draft pagination); observed): cover(i): for each node p down i's list hide(p), then unlink i from the item list. hide(p): for each other node q of p's option, unlink q from its vertical list and decrement LEN(TOP(q)). uncover/unhide do the same updates backwards, upward and right-to-left, in place without copying (p.5).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz) p.4
- **construction** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/7.2.2.1/), p. 3 (draft pagination); observed): Exact cover layout: a horizontal circular list of items still to cover (LLINK/RLINK, header 0) and, for each item, a vertical circular list of its active option nodes (ULINK/DLINK), each node pointing to its item header via TOP; headers keep LEN, the list length.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz) p.3
- **construction** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/7.2.2.1/), p. 4 (draft pagination); observed): Option nodes are allocated sequentially with a spacer node between options (TOP \<= 0); a spacer's ULINK is the first node of the preceding option and its DLINK the last node of the following one, so options can be traversed cyclically in both directions without horizontal links (Table 1 gives the full memory for the 7-item example).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz) p.4
- **invariant** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/7.2.2.1/), p. 2 (draft pagination); observed): Undeleting in exactly the reverse order of deletion restores the original list, however tangled the deleted nodes' links have become (example: delete 3, 2, 4, 1 from a 4-element list; undelete 1, 4, 2, 3).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz) p.2

### Results

- **theorem** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/7.2.2.1/), p. 32 (draft pagination); observed): Undeleting in the same order as deletion also restores the list (exercise 2(a)); Algorithm M's untweak and the min-cost variants' left-to-right unhiding rely on this.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz) p.32

### Cost and measurements

- **cost** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/7.2.2.1/), p. 37 (draft pagination); observed): Each (un)deletion is O(1); Algorithm X's running time is typically about 13 mems per update (a cover call or a LEN decrement in hide).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz) p.37

### History

- **history** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/7.2.2.1/), p. 59 (draft pagination); observed): The list trick is due to H. Hitotumatu and K. Noshita, Information Processing Letters 8 (1979), applied to n queens; Rohl's Algorithm 7.2.1.2X (1983) is a singly linked special case; Knuth's 2000 tribute to C. A. R. Hoare (Millennial Perspectives in Computer Science, 187-214) extended it to exact cover, with the original program DLX using four-way linked nodes.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz) p.59

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/7.2.2.1/) |
| defined | v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4b/7.2.2.1/) |
| defined | v4f5 [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4f5/7.2.2.1/) |
| occurs | pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf9b/7.2.2.8/) |
| occurs | pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf0a/7/) |
| occurs | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf4a/7.2.1.6/) |
| occurs | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf6a/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/exact-cover-problem/) | (observed) | pf5c:7.2.2.1 pp.2-5 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz)); also programs.html entry DLX1 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-programs-html)) |
| → applied-to | [Exact covering with colors (XCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/xcc-problem/) | (observed) | pf5c:7.2.2.1 pp.24-26 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz)) |
| → applied-to | [Multiple covering with colors (MCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/mcc-problem/) | (observed) | pf5c:7.2.2.1 pp.31-34 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz)) |
| → applied-to | [Discrete dissections](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/discrete-dissection/) | (observed) | read on pf9b ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc9b-ps-gz), sha256 d8ebee21…) p.20: the five dissection cases that need it use a rudimentary bipartite matching algorithm, such as dancing links (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader); first reading: pf9b p.20 margin index hints: dancing links) |
| → requires | [Doubly linked list](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/doubly-linked-list/) | (observed) | pf5c:7.2.2.1 p.1 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz)): builds on the deletion operation of Eq. 2.2.5 |
| → applied-to | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/backtracking/) | (observed) | pf5c:7.2.2.1 p.1 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz)): motivation is that backtrack algorithms must undo their changes |
| → attributed-to | `person:h-hitotumatu` (no concept record yet) | (observed) | pf5c:7.2.2.1 p.59 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz)): Hitotumatu and Noshita, IPL 8 (1979) |
| → attributed-to | `person:k-noshita` (no concept record yet) | (observed) | pf5c:7.2.2.1 p.59 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz)) |
| ← implemented by | [Algorithm 7.2.1.6S (All spanning trees)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/algorithm-7-2-1-6s/) | (observed) | pf4a p.24 eqs. (51)-(52) ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc4a-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2.1C$ (min-cost covers)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/algorithm-7-2-2-1c-dollar/) | (observed) | programs.html entry DLX5 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-programs-html); [`research/inventory/initial-research-surface/data/programs-oracle.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/initial-research-surface/data/programs-oracle.tsv)); pf5c:7.2.2.1 p.53 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2.1C (exact covering with colors)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/algorithm-7-2-2-1c/) | (observed) | pf5c:7.2.2.1 pp.25-26 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz)); programs.html entry DLX2 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-programs-html)) |
| ← implemented by | [Algorithm 7.2.2.1M (covering with multiplicities and colors)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/algorithm-7-2-2-1m/) | (observed) | pf5c:7.2.2.1 pp.31-33 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz)): tweak/untweak dance step; programs.html entry DLX3 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-programs-html)) |
| ← implemented by | [Algorithm 7.2.2.1P (preprocessing for exact covering)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/algorithm-7-2-2-1p/) | (observed) | pf5c:7.2.2.1 p.45 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz)): uses the data structures of Algorithm C with cover''/hide''/uncover'' |
| ← implemented by | [Algorithm 7.2.2.1X (exact cover via dancing links)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/algorithm-7-2-2-1x/) | (observed) | pf5c:7.2.2.1 pp.4-5 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2.1Z (dancing with ZDDs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/algorithm-7-2-2-1z/) | (observed) | pf5c:7.2.2.1 p.56 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz)); programs.html entry DLX6 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-programs-html); [`research/inventory/initial-research-surface/data/programs-oracle.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/initial-research-surface/data/programs-oracle.tsv)) |
| ← implemented by | [Algorithm 7.2.2.2A (Satisfiability by backtracking)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/algorithm-7-2-2-2a/) | (provisional) | judgement: doubly linked lists with deletion and reinstatement 'based on our experience with exact cover problems' (pf6a p.28) |
| ← implemented by | [Algorithm 7.2.2L (Langford pairs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/algorithm-7-2-2l/) | (observed) | pf5b:7.2.2 p.7: the undo pj <- k is 'the germ of an idea called dancing links' ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5b-ps-gz)) |
| ← has variant | [Dancing cells](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/dancing-cells/) | (observed) | pf7a p.61 (sparse sets in place of doubly linked lists) ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc7a-ps-gz)) |
| ← approached by | [Orthogonal latin squares](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/orthogonal-latin-squares/) | (observed) | pf0a:7 p.7 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc0a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4b.textxt:28`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/errata/#err4b-textxt-28) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4b/) | p. 68, line 2 after Table 1 | wording | After Table 1 of 7.2.2.1, the covering operation is described as covering the item whose number is i. | (observed) |
| [`err4b.textxt:31`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/errata/#err4b-textxt-31) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4b/) | p. 90, near the top | cross-ref | Adds the equation numbers (12) and (13) to the references to cover(i) and hide(p) near the top of the page. | (observed) |
| [`err4b.textxt:36`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/errata/#err4b-textxt-36) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4b/) | p. 109, in {\eq(103)} | algorithm | In equation (103) the argument of hide'' is p, not i. | (observed) |
| [`err4b.textxt:37`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/errata/#err4b-textxt-37) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4b/) | p. 109, in {\eq(105)} | algorithm | In equation (105) the argument of unhide is p, not i. | (observed) |
| [`err4f5.textxt:117`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/errata/#err4f5-textxt-117) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4f5/) | p. 224, replacement for lines 1--6 of answer 2 | answer | Replaces lines 1-6 of answer 2 with X. Lou's proof that undeletion restores every LLINK and RLINK correctly. | (observed) |
| [`err4f5.textxt:41`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/errata/#err4f5-textxt-41) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4f5/) | p. 65, replacement for the third bullet point in {\eq(9)} | algorithm | Replaces the third bullet of the recursive exact-cover procedure (9): for each deleted option containing i, cover its other items and recursively extend solutions. | (observed) |
| [`err4f5.textxt:42`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/errata/#err4f5-textxt-42) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4f5/) | p. 66, just before Table 1 | wording | Just before Table 1: unused fields 'can contain anything'. | (observed) |
| [`err4f5.textxt:43`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/errata/#err4f5-textxt-43) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4f5/) | p. 66, first line of cover$(i)$ | wording | First line of the cover(i) routine: rewords the note on local variables (undeclared variables like p, l, r are local). | (observed) |
| [`err4f5.textxt:61`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/errata/#err4f5-textxt-61) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4f5/) | p. 122, last two lines of exercise 2 | exercise | Exercise 2: rewords its last two lines to say the deleted elements a_1..a_k are undeleted in exactly the same order. | (observed) |
| [`err4f5.textxt:76`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/errata/#err4f5-textxt-76) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4f5/) | p. 152, line 2 of exercise 252 | algorithm | Exercise 252, line 2: ROOT(0) becomes RLINK(0). | (observed) |
| [`err4f6.textxt:165`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/errata/#err4f6-textxt-165) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4f6/) | p. 257, lines 3 and 4 of answer 374 | cross-ref | Answer 374 no longer compares its additional links to those of the exact cover algorithms of Section 7.2.2.1. | (observed) |
| [`err4f6.textxt:210`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/errata/#err4f6-textxt-210) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4f6/) | p. 291, last lines of answer 525 | history | Replaces the closing remark of answer 525: the instance that defeated all SAT solvers in the 2014 competition is a 3D-matching problem that dancing links (Algorithm 7.2.2.1X) solves almost instantly. | (observed) |
| [`err4f6.textxt:13`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/errata/#err4f6-textxt-13) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4f6/) | p. vii, lines 4, 10, 11, 12 | notation | In the same preface exercise, exact-cover 'rows' become 'options' (four places) and 'columns' become 'items' (one), the dancing-links terminology adopted for Fascicle 5. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [concepts-dancing-links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/inventory/concepts-dancing-links/) | `research/inventory/concepts-dancing-links/` | 4 observation, 1 operation, 1 obstruction, 1 conjecture, 1 unknown | – |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | broader external class | (observed) | code and label 'Data structures' verified in MSC_2020.csv (sha256 f7c88935...d3c78c, msc2020.org, retrieved 2026-12-04); placement is a classification judgement; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | related | (observed) | code and label 'Combinatorics in computer science' verified in the pinned MSC_2020.csv; placement is a classification judgement; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/wikidata/) | [`Q2393251`](https://www.wikidata.org/wiki/Q2393251) | exact match | (observed) | Wikidata Q2393251 rev 2572548392 ([`research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json) (query.wikidata.org, 2026-12-04)): label 'Dancing Links', description 'a technique for reverting a deleted node from a circular doubly linked list' |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/wikipedia/) | [`en:Dancing_links`](https://en.wikipedia.org/wiki/Dancing_links) | exact match | (observed) | enwiki sitelink 'Dancing links' of Wikidata Q2393251 ([`research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json) (query.wikidata.org, 2026-12-04)) |
