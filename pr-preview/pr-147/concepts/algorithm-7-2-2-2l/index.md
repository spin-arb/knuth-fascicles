# Algorithm 7.2.2.2L (Satisfiability by DPLL with lookahead)

> A DPLL solver for clauses of size <= 3 built on eager binary-implication tables, ternary-pair tables and graded 'degrees of truth', with a lookahead procedure choosing each branch.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/concepts/algorithm-7-2-2-2l/

Concept `algorithm-7-2-2-2l`, type algorithm.

# Algorithm 7.2.2.2L (Satisfiability by DPLL with lookahead)

A DPLL solver for clauses of size <= 3 built on eager binary-implication tables, ternary-pair tables and graded 'degrees of truth', with a lookahead procedure choosing each branch.

- **Record**: `algorithm-7-2-2-2l` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-2l.toml))
- **Type**: algorithm
- **Aliases**: Algorithm 7.2.2.2L (lookahead 3SAT solver)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/works/pf6a/7.2.2.2/), p. 37 (draft pagination); observed): Degrees of truth: x_k is true with degree D if VAL\[k\] = D and false with degree D if VAL\[k\] = D+1 (D even). RT = 2^32 - 2 ('real truth'), NT = 2^32 - 4 ('near truth'), PT = 2^32 - 6 ('proto truth'), and lower even degrees down to 2. A literal is fixed in context T iff VAL\[|l|\] \>= T; fixed true if moreover the parity agrees with l.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/sources/#src-fasc6a-ps-gz) p.37
- **contract** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/works/pf6a/7.2.2.2/), p. 38 (draft pagination); observed): Input: nonempty clauses of size at most 3 on x1...xn (exercise 143 extends the algorithm to longer clauses). Output: a solution iff the clauses are satisfiable.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/sources/#src-fasc6a-ps-gz) p.38

### How it works

- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/works/pf6a/7.2.2.2/), p. 38 (draft pagination); observed): Each node first calls Algorithm X (unless forced literals are pending), which may finish, report a conflict, or force literals and score candidates. The branch literal and all forced literals are propagated through BIMP at near truth; then each nearly true literal is promoted to real truth, scanning its TIMP pairs (u,v): satisfied pairs are ignored, a pair with both literals false is a conflict, one false literal forces the other, and otherwise the new binary clause (u OR v) is added to BIMP, except that if ~v is already in BIMP(~u) then u is forced (both v and ~v would follow from ~u), and nothing is added if the clause already exists. Conflicts undo near truths, then real truths (reactivating TIMP pairs), downdate BIMP sizes, then try the complementary branch or backtrack.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/sources/#src-fasc6a-ps-gz) p.38
- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/works/pf6a/7.2.2.2/), p. 39 (draft pagination); observed): Exercise 139 adds 'compensation resolvents', further implications deduced when a binary clause is added.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/sources/#src-fasc6a-ps-gz) p.39
- **construction** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/works/pf6a/7.2.2.2/), p. 36 (draft pagination); observed): BIMP(l): the literals implied by l through current binary clauses; a binary clause (u OR v) puts u in BIMP(~v) and v in BIMP(~u); sequential lists of length BSIZE(l), memory allocated by the buddy system.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/sources/#src-fasc6a-ps-gz) p.36
- **construction** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/works/pf6a/7.2.2.2/), p. 36 (draft pagination); observed): TIMP(l): pairs (u,v) whose clause (u OR v) becomes binary when l is true; a ternary clause (u OR v OR w) contributes (v,w) to TIMP(~u), (w,u) to TIMP(~v) and (u,v) to TIMP(~w), the three pairs linked cyclically (eq. (61)); allocated once, since no ternary clauses are generated; active pairs are swapped to the first TSIZE(l) slots.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/sources/#src-fasc6a-ps-gz) p.36
- **construction** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/works/pf6a/7.2.2.2/), p. 37 (draft pagination); observed): Stack R0...R_{E-1} (E \<= n) of literals given values; free variables kept as the first N entries of a permutation VAR with inverse INX, so fixing is a swap and unfixing just increments N; ISTAMP/IST(l)/ISTACK (eq. (63)) record the old BSIZE(l) once per round so the BIMP tables can be downdated on backtracking.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/sources/#src-fasc6a-ps-gz) p.37

### Cost and measurements

- **cost** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/works/pf6a/7.2.2.2/), p. 39 (draft pagination); observed): Faster propagation alone (L0) makes L about three times faster than D; a sophisticated lookahead gains another factor of 10 or more on significant problems.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/sources/#src-fasc6a-ps-gz) p.39
- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/works/pf6a/7.2.2.2/), p. 39 (draft pagination); observed): Algorithm D / L0 (L with the trivial branch choice) / L+ (L with all lookahead heuristics): waerden(3,10;97) 1430 Gmu, 103 meganodes / 391 Gmu, 31 meganodes / 772 Mmu, 4672 nodes; langford(13) 71.7 Gmu, 14.0 meganodes / 21.5 Gmu, 10.9 meganodes / 45.7 Gmu, 944 kilonodes; rand(3,420,100,0) 184 Mmu, 34 kilonodes / 34 Mmu, 7489 nodes / 626 kilomems, 19 nodes.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/sources/#src-fasc6a-ps-gz) p.39
- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/works/pf6a/7.2.2.2/), p. 40 (draft pagination); observed): The 420 random ternary clauses rand(3,420,100,0) cost Algorithm B 80.1 teramems and a search tree of 4.50 teranodes.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/sources/#src-fasc6a-ps-gz) p.40
- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/works/pf6a/7.2.2.2/), p. 46 (draft pagination); observed): On rand(3,2062,500,314), 2062 random ternary clauses on 500 variables, L proves unsatisfiability with 684,433,234,661 memory accesses and a search tree of 9,530,489 nodes; none of the other solvers of the section handles such random problems in reasonable time (exercise 173 gives ablations).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/sources/#src-fasc6a-ps-gz) p.46

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/works/pf6a/7.2.2.2/), p. 37 (draft pagination); observed): Degrees of truth follow M. Heule, M. Dufour, J. van Zwieten and H. van Maaren, LNCS 3542 (2005), 345-359.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/sources/#src-fasc6a-ps-gz) p.37

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/works/pf6a/7.2.2.2/) |
| defined | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/works/v4b/7.2.2.2/) |
| defines (unit record) | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/concepts/satisfiability-problem/) | (observed) | pf6a p.38 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/sources/#src-fasc6a-ps-gz)) |
| → implements | [DPLL algorithm (SAT by partial assignment and backtracking)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/concepts/dpll-procedure/) | (observed) | pf6a p.38 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/sources/#src-fasc6a-ps-gz)) |
| → implements | [Unit propagation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/concepts/unit-propagation/) | (observed) | pf6a p.36-37 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/sources/#src-fasc6a-ps-gz)) |
| → implements | [Lookahead (for SAT branching)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/concepts/lookahead-sat-solving/) | (observed) | pf6a p.39-40 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/sources/#src-fasc6a-ps-gz)) |
| → requires | [Algorithm 7.2.2.2X (Lookahead for Algorithm L)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/concepts/algorithm-7-2-2-2x/) | (observed) | pf6a p.38 step L2 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Algorithm 7.2.2.2X (Lookahead for Algorithm L)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/concepts/algorithm-7-2-2-2x/) | (observed) | pf6a p.44 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | broader external class | (observed) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p38, match agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/classifications/msc2020/) | [`68T20`](https://zbmath.org/classification/?q=cc%3A68T20) Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.) | related | (observed) | code and label 'Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p38, match agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/classifications/acm-ccs-2012/) | `10010583.10010717.10010721.10010727` | broader external class | (observed) | concept 'Hardware → Hardware validation → Functional verification → Theorem proving and SAT solving' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p38, match agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/classifications/acm-ccs-2012/) | `10003752.10003809.10011254.10011255` | broader external class | (observed) | concept 'Theory of computation → Design and analysis of algorithms → Algorithm design techniques → Backtracking' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p38, match agreed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/classifications/wikidata/) | [`Q2030088`](https://www.wikidata.org/wiki/Q2030088) | broader external class | (observed) | Wikidata item 'DPLL algorithm' (algorithm for solving the CNF-SAT problem), enwiki sitelink en:DPLL_algorithm, fetched from Special:EntityData rev 2553235178 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: the record calls Algorithm L a DPLL solver; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'DPLL algorithm' (algorithm for solving the CNF-SAT problem), enwiki sitelink DPLL algorithm, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/classifications/wikipedia/) | [`en:DPLL_algorithm`](https://en.wikipedia.org/wiki/DPLL_algorithm) | broader external class | (observed) | enwiki sitelink of Wikidata Q2030088 ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); same match as the item: the record calls Algorithm L a DPLL solver; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'DPLL algorithm' is an article, not a redirect, with wikibase_item=Q2030088 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/classifications/wikidata/) | [`Q6674930`](https://www.wikidata.org/wiki/Q6674930) | related | (observed) | Wikidata item 'Look-ahead' (subprocedure that attempts to predict the effects of choosing a branching variable to evaluate or one of its values), enwiki sitelink en:Look-ahead_(backtracking), fetched from Special:EntityData rev 2257021446 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: the record names its lookahead procedure; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'Look-ahead' (subprocedure that attempts to predict the effects of choosing a branching variable to evaluate or one of its values), enwiki sitelink Look-ahead (backtracking), not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/classifications/wikipedia/) | [`en:Look-ahead_(backtracking)`](https://en.wikipedia.org/wiki/Look-ahead_(backtracking)) | related | (observed) | enwiki sitelink of Wikidata Q6674930 ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); same match as the item: the record names its lookahead procedure; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Look-ahead (backtracking)' is an article, not a redirect, with wikibase_item=Q6674930 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
