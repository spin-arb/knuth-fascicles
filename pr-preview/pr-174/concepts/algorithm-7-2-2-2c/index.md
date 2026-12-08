# Algorithm 7.2.2.2C (Satisfiability by CDCL)

> A MiniSAT-style CDCL solver: two watched literals, activity-ordered decisions in a heap, phase saving, conflict analysis with backjumping, and periodic purging of learned clauses and flushing of the trail.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/concepts/algorithm-7-2-2-2c/

Concept `algorithm-7-2-2-2c`, type algorithm.

# Algorithm 7.2.2.2C (Satisfiability by CDCL)

A MiniSAT-style CDCL solver: two watched literals, activity-ordered decisions in a heap, phase saving, conflict analysis with backjumping, and periodic purging of learned clauses and flushing of the trail.

- **Record**: `algorithm-7-2-2-2c` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-2c.toml))
- **Type**: algorithm
- **Aliases**: Algorithm 7.2.2.2C (conflict-driven clause learning SAT solver), Algorithm C (7.2.2.2)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/7.2.2.2/), p. 68 (draft pagination); observed): Input: clauses on x1...xn. Output: a solution L0...L(n-1) iff the clauses are satisfiable; meanwhile M clauses implied by the originals are learned. After M_p learned clauses it purges some and resets M_p; after M_f it flushes part of the trail and resets M_f.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc6a-ps-gz) p.68

### How it works

- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/7.2.2.2/), p. 67 (draft pagination); observed): Phase saving ('sticking', 'progress saving'): set OVAL(k) = VAL(k) whenever x_k leaves the trail, and give a new decision the polarity of OVAL's parity (initially odd), since recently forced polarities tend to stay good (Frost and Dechter, AAAI 12 (1994); Pipatsrisawat and Darwiche, LNCS 4501 (2007)).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc6a-ps-gz) p.67
- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/7.2.2.2/), p. 68 (draft pagination); observed): Outline: start from a random heap order and the unit clauses on level 0. Propagate: for each newly true literal visit the clauses watching its complement; a clause with a true first watch is skipped, otherwise a non-false replacement watch is sought, failing which the other watch is forced or a conflict found. With no pending literal, possibly purge or flush, then open a level with the most active free variable in its saved phase. On conflict at level 0 report unsatisfiable; otherwise learn a clause, bump the stamped variables' activities, backjump, assert the learned clause's literal and scale the activity increment by 1/rho.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc6a-ps-gz) p.68
- **construction** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/7.2.2.2/), p. 66 (draft pagination); observed): MEM holds every clause of length k \> 1 at a position c: literals MEM\[c+j\], size MEM\[c-1\], watched literals l0 and l1, the next links of their watch lists in MEM\[c-2\] and MEM\[c-3\], purging data in MEM\[c-4\], MEM\[c-5\]; learned clauses occupy MINL \<= c \< MAXL; unit clauses live on level 0 of the trail, not in MEM (after Biere, J. Satisfiability, Boolean Modeling and Comp. 4 (2008), 75-97).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc6a-ps-gz) p.66
- **construction** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/7.2.2.2/), p. 66 (draft pagination); observed): Per variable: stamp S(k), VAL(k), OVAL(k), TLOC(k), HLOC(k), ACT(k). VAL(k) = -1 for a free variable; for a trail literal l = L_t on level d, VAL(|l|) = 2d + (l & 1) and TLOC(|l|) = t (eq. (117)); l is false iff VAL(|l|) \>= 0 and VAL(|l|) + l is odd.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc6a-ps-gz) p.66
- **invariant** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/7.2.2.2/), p. 67 (draft pagination); observed): Heap order (118): ACT(HEAP\[j\]) \<= ACT(HEAP\[(j-1) \>\> 1\]) for 0 \< j \< h, so HEAP\[0\] is a variable of maximum activity, the next decision variable if it is free.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc6a-ps-gz) p.67

### Results

- **formula** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/7.2.2.2/), p. 67 (draft pagination); observed): Activity: a variable stamped in conflicts c1, c2, ... out of M so far has score sum rho^(M - ci) for a damping factor rho (say 0.95). Equivalently and cheaply (Een), add rho^(-M) to each stamped variable's score at conflict M; when a score exceeds 10^100 divide all scores (and DEL, the current increment) by 10^100, which preserves the heap.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc6a-ps-gz) p.67

### Cost and measurements

- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/7.2.2.2/), p. 69 (draft pagination); observed): waerden(3,10;97) (97 variables, 2779 clauses): nine runs proved unsatisfiability in 250-300 megamems (median 272 M), more than twice as fast as Algorithm L; about 63 thousand decisions, against 1701 nodes for L and 100 million for A, B and D; about 53 thousand clauses learned, average 11.5 literals (about 19.9 before simplification).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc6a-ps-gz) p.69
- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/7.2.2.2/), p. 69 (draft pagination); observed): fsnark(q), 42q + 3 unsatisfiable clauses on 18q variables (edge 3-colouring of flower snarks, exercise 176): Algorithms A, B, D and L take time proportional to 2^q, over a gigamem at q = 19; Algorithm C finishes q = 99 in about that time, 24 orders of magnitude better, with apparently linear growth (Fig. 49).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc6a-ps-gz) p.69

### Examples

- **example** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/7.2.2.2/), p. 67 (draft pagination); observed): With rho = 0.95, a variable stamped in conflicts 3, 47, 95, 99, 100 and another in 41, 87, 94, 95, 96, 97 have scores rho^0 + rho^1 + rho^5 + rho^53 + rho^97 and rho^3 + rho^4 + rho^5 + rho^6 + rho^13 + rho^59; the first counts as less active unless rho is below about 0.8744.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc6a-ps-gz) p.67

### Limitations

- **limitation** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/7.2.2.2/), p. 69 (draft pagination); observed): Random choices make its running time more variable than that of A, B, D or L; and no satisfactory theory explains its apparently linear behaviour on fsnark(q).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc6a-ps-gz) p.69

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/7.2.2.2/), p. 67 (draft pagination); observed): Based on the framework of the pioneering CDCL solver Chaff and its descendant MiniSAT (N. Een and N. Sorensson, LNCS 2919 (2004), 502-518).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc6a-ps-gz) p.67

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/7.2.2.2/) |
| defined | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/v4b/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/v4f6/7.2.2.2/) |
| occurs | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf5b/7.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/concepts/satisfiability-problem/) | (observed) | pf6a p.68 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc6a-ps-gz)) |
| → implements | [Conflict-driven clause learning (CDCL)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/concepts/conflict-driven-clause-learning/) | (observed) | pf6a p.62-68 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc6a-ps-gz)) |
| → implements | [Clause learning (conflict analysis)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/concepts/clause-learning/) | (observed) | pf6a p.68 step C7 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc6a-ps-gz)) |
| → implements | [Watched literals (lazy clause data structure)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/concepts/watched-literals/) | (observed) | pf6a p.65-66 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc6a-ps-gz)) |
| → implements | [Purging learned clauses](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/concepts/clause-purging/) | (observed) | pf6a p.71-75 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc6a-ps-gz)) |
| → implements | [Literal flushing and restarts in CDCL](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/concepts/sat-restarts/) | (observed) | pf6a p.75-77 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc6a-ps-gz)) |
| → variant-of | [Algorithm 7.2.2.2I (Satisfiability by clause learning; Cook's Method I)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/concepts/algorithm-7-2-2-2i/) | (provisional) | judgement: both learn clauses by resolution from conflicts (pf6a p.62) |
| ← implemented by | [Algorithm 7.2.2.4C (CEGAR cuts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/concepts/algorithm-7-2-2-4c/) | (observed) | pf8a:7.2.2.4 p.47 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc8a-ps-gz)) implemented as an extension of Algorithm 7.2.2.2C |
| ← required by | [Translating CSP to SAT (domain encodings)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/concepts/csp-sat-translation/) | (observed) | pf7a pp.42-43 (the solver of the experiments) ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc7a-ps-gz)) |
| ← analysed by | [Theorem 7.2.2.2G (learned clauses form a certificate of unsatisfiability)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/concepts/theorem-7-2-2-2g/) | (observed) | pf6a p.70 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4b.textxt:212`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/errata/#err4b-textxt-212) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/v4b/) | p. 598, replacement for second paragraph of answer 263 | algorithm | Replaces the second paragraph of answer 263 with a corrected procedure for entering step C7 from C4: stamping the clause's literals, scanning the trail back from the latest of their positions, and locating the literal l'. | (observed) |
| [`err4f6.textxt:91`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/errata/#err4f6-textxt-91) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/v4f6/) | p. 169, in exercise 386 | exercise | Four fixes to exercise 386: rating M25 becomes M31, the algorithm returns to C5 (not C2) and HLOC joins the maintained data structures, a 'helpful round' is qualified as helpful for C and l, and the final bound mu ln n ln ln n becomes mu n ln n. | (observed) |
| [`err4f6.textxt:48`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/errata/#err4f6-textxt-48) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/v4f6/) | p. 68, line $-2$ | algorithm | Corrects an assignment on the last lines of page 68 (Algorithm C): the trail gets the complemented literal, and the variable's VAL is set to 2d plus the literal's sign bit. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | broader external class | (observed) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p68, match agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/classifications/acm-ccs-2012/) | `10010583.10010717.10010721.10010727` | broader external class | (observed) | concept 'Hardware → Hardware validation → Functional verification → Theorem proving and SAT solving' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p68, match agreed |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/classifications/wikipedia/) | [`en:Conflict-driven_clause_learning`](https://en.wikipedia.org/wiki/Conflict-driven_clause_learning) | close match | (observed) | title judgement; verify the article exists and matches; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Conflict-driven clause learning' is an article, not a redirect, with wikibase_item=Q17008878 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree with a note: a specific CDCL solver; broadMatch would also be defensible ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/classifications/wikidata/) | [`Q17008878`](https://www.wikidata.org/wiki/Q17008878) | close match | (observed) | Wikidata item 'Conflict Driven Clause Learning' (SAT solving algorithm), enwiki sitelink en:Conflict-driven_clause_learning, fetched from Special:EntityData rev 2565970888 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: item of the record's en:Conflict-driven_clause_learning facet (closeMatch); second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'Conflict Driven Clause Learning' (SAT solving algorithm), enwiki sitelink Conflict-driven clause learning, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree with a note: a specific CDCL solver; broadMatch would also be defensible ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
