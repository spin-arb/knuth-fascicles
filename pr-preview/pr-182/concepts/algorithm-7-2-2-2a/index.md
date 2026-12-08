# Algorithm 7.2.2.2A (Satisfiability by backtracking)

> Backtracking over x1, x2, ... in fixed order with eager doubly linked occurrence lists, choosing the polarity that satisfies more clauses and exploiting pure literals.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/algorithm-7-2-2-2a/

Concept `algorithm-7-2-2-2a`, type algorithm.

# Algorithm 7.2.2.2A (Satisfiability by backtracking)

Backtracking over x1, x2, ... in fixed order with eager doubly linked occurrence lists, choosing the polarity that satisfies more clauses and exploiting pure literals.

- **Record**: `algorithm-7-2-2-2a` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-2a.toml))
- **Type**: algorithm
- **Aliases**: Algorithm 7.2.2.2A (very basic SAT solver)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/7.2.2.2/), p. 29 (draft pagination); observed): Move codes: m_j = 0/1 trying x_j = 1/0 with the other value untried; 2/3 trying x_j = 1/0 after the other failed; 4/5 trying x_j = 1/0 because the complementary literal does not occur (pure literal). The string m1...md increases lexicographically during the run, so it serves as a progress indicator; a solution is read off as x_j = 1 - (m_j & 1).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz) p.29
- **contract** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/7.2.2.2/), p. 28 (draft pagination); observed): Input: nonempty clauses C1...Cm on variables x1...xn (n \> 0). Output: a satisfying assignment if and only if one exists; progress recorded as move codes m1...mn.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz) p.28

### How it works

- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/7.2.2.2/), p. 28 (draft pagination); observed): At depth d branch on x_d: try first the literal l in {2d, 2d+1} occurring in more active clauses (ties: x_d = 0); remove ~l from active clauses, failing if a clause would become empty; then suppress the clauses containing l (now satisfied) and descend. On failure try the other polarity; when both fail, backtrack, reactivating the clauses and reinstating the literals in reverse order. Success when the chosen literal occurs in all a remaining active clauses.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz) p.28
- **construction** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/7.2.2.2/), p. 28 (draft pagination); observed): Data: every clause is a run of cells START(i)+j, 0 \<= j \< SIZE(i); cell p holds literal L(p), doubly linked occurrence links F(p), B(p) and clause number C(p); cells 0..2n+1 are list heads, and C(l) for a head is the number of active clauses containing l. Literals sit in decreasing order inside each clause, so the variable being set (always the smallest unset one) is at the right end and is removed or restored just by changing SIZE.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz) p.28
- **invariant** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/7.2.2.2/), p. 28 (draft pagination); observed): a = number of active (unsatisfied) clauses; d - 1 = number of variables already set; occurrence counts C(l) count active clauses only.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz) p.28

### Cost and measurements

- **cost** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/7.2.2.2/), p. 34 (draft pagination); observed): Fewer nodes than Algorithm B (pure literals) but much more work per node; Algorithm B is more than three times faster on langford(5).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz) p.34
- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/7.2.2.2/), p. 34 (draft pagination); observed): langford(5) (213 clauses, 480 cells, 28 variables): A 5379+108952 mems, 10552 bytes, 705 nodes; B 1206+30789 mems, 4320 bytes, 771 nodes; D 1417+28372 mems, 4589 bytes, 11 nodes (first figure = initialisation mems).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz) p.34
- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/7.2.2.2/), p. 35 (draft pagination); observed): langford(9) (1722 clauses, 3702 cells, 104 variables): A 332.0 Mmu, 1,405,230 nodes; B 53.4 Mmu, 1,654,352 nodes; D 23.4 Mmu, 6093 nodes. langford(13) (5875 clauses, 228 variables): A 2699.1 Gmu, 8.7 giganodes; B 305.2 Gmu, 10.6 giganodes; D 71.7 Gmu, 14.0 meganodes. Satisfiable langford(16) (11494 clauses, 352 variables): A 11262.6 Mmu, 28.8 meganodes; B 932.1 Mmu, 40.9 meganodes; D 4.9 Mmu, 167 nodes.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz) p.35
- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/7.2.2.2/), p. 35 (draft pagination); observed): waerden(3,10;97) (2779 unsatisfiable clauses, 97 variables): A 150.9 Gmu, 106.7114 meganodes; B 6.2 Gmu, 106.7116 meganodes; D 1430.4 Gmu, 102.7 meganodes. Satisfiable waerden(3,10;96) (2721 clauses, 96 variables): A 96.9 Mmu, 72.9 kilonodes; B 12.4 Mmu, 207.7 kilonodes; D 57962.8 Mmu, 4447.7 kilonodes.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz) p.35

### Examples

- **example** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/7.2.2.2/), p. 29 (draft pagination); observed): On the satisfiable clauses R' of (7) it goes straight to m1m2m3m4 = 1014 (x = 0101); on the eight unsatisfiable clauses R of (6) it passes through the code strings of (58) and the search tree of Fig. 38.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz) p.29

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/7.2.2.2/) |
| defined | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/v4b/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/satisfiability-problem/) | (observed) | pf6a p.28 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz)) |
| → implements | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/backtracking/) | (observed) | pf6a p.27-28 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz)) |
| → implements | [Pure literal](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/pure-literal/) | (observed) | pf6a p.29 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz)) |
| → implements | [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/dancing-links/) | (provisional) | judgement: doubly linked lists with deletion and reinstatement 'based on our experience with exact cover problems' (pf6a p.28) |
| ← has variant | [Algorithm 7.2.2.2B (Satisfiability by watching)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/algorithm-7-2-2-2b/) | (observed) | pf6a p.30 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | broader external class | (observed) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p28, match agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/msc2020/) | [`68W40`](https://zbmath.org/classification/?q=cc%3A68W40) Analysis of algorithms | related | (observed) | code and label 'Analysis of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p28, match agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/acm-ccs-2012/) | `10010583.10010717.10010721.10010727` | broader external class | (observed) | concept 'Hardware → Hardware validation → Functional verification → Theorem proving and SAT solving' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p28, match agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/acm-ccs-2012/) | `10003752.10003809.10011254.10011255` | broader external class | (observed) | concept 'Theory of computation → Design and analysis of algorithms → Algorithm design techniques → Backtracking' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p28, match agreed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/wikidata/) | [`Q798554`](https://www.wikidata.org/wiki/Q798554) | broader external class | (observed) | Wikidata item 'backtracking' (class of algorithm), enwiki sitelink en:Backtracking, fetched from Special:EntityData rev 2530029124 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: SAT by plain backtracking; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'backtracking' (class of algorithm), enwiki sitelink Backtracking, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/wikipedia/) | [`en:Backtracking`](https://en.wikipedia.org/wiki/Backtracking) | broader external class | (observed) | enwiki sitelink of Wikidata Q798554 ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); same match as the item: SAT by plain backtracking; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Backtracking' is an article, not a redirect, with wikibase_item=Q798554 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
