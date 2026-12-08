# n queens problem

> Place n queens on an n x n board with no two in the same row, column or diagonal; count or list the placements. Section 7.2.2's running example for backtracking, data structures, Walker's bitwise method and Monte Carlo tree-size estimation.

Source page: https://spin-arb.github.io/knuth-fascicles/concepts/n-queens-problem/

Concept `n-queens-problem`, type problem.

# n queens problem

Place n queens on an n x n board with no two in the same row, column or diagonal; count or list the placements. Section 7.2.2's running example for backtracking, data structures, Walker's bitwise method and Monte Carlo tree-size estimation.

- **Record**: `n-queens-problem` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/n-queens-problem.toml))
- **Type**: problem
- **Aliases**: eight queens problem, 8 queens puzzle, Q(n)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf5b](https://spin-arb.github.io/knuth-fascicles/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/), p. 27 (draft pagination); observed): Wraparound (toroidal) queens, where diagonals are taken modulo n, have a solution iff n is divisible by neither 2 nor 3. Necessity: summing xk + k, and then the squares of xk + k and xk - k, modulo n gives contradictions for n even and for 3 | n; sufficiency: xk = 2k mod n (1 \<= k \<= n, writing n for 0), and 3k mod n also works (Lucas 1882).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz) exercise 12 p.27; answer p.37
- **theorem** ([pf5b](https://spin-arb.github.io/knuth-fascicles/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/), p. 27 (draft pagination); observed): The n queens problem has a solution for every n except 2 and 3. An n-queen solution with a queen-free main diagonal yields an (n+1)-queen solution with a corner queen; combining the toroidal construction with Franel's formula xk = (n/2 + 2k - 3\[2k \<= n\]) mod n + 1 for n mod 6 in {2,4} (1894), whose diagonals are also empty, covers every other n. Pauls (1874) had an earlier, more complicated construction.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz) exercise 13 p.27; answer p.37
- **theorem** ([pf5b](https://spin-arb.github.io/knuth-fascicles/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/), p. 27 (draft pagination); observed): Product bound Q(mn) \>= Q(m) T(n), T(n) the number of toroidal n-queen solutions: an mn-queen solution is assembled blockwise from n (possibly different) m-queen solutions arranged by one toroidal n-queen solution (Rivin, Vardi and Zimmermann, AMM 101, 1994, Theorem 2).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz) exercise 14 p.27; answer p.37
- **theorem** ([pf5b](https://spin-arb.github.io/knuth-fascicles/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/), p. 27 (draft pagination); observed): Symmetry: no solution with n \> 1 is symmetric under reflection; quarter-turn symmetric solutions need n mod 4 in {0,1} (non-central queens come in 4-cycles); the four queens of a tilted square can be re-tilted, so if cn of the Cn quarter-turn solutions have xk \> k for k \<= n/2 then Cn = 2^floor(n/4) cn (Ahrens 1910).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz) exercise 11 p.27; answer p.36
- **theorem** ([pf5b](https://spin-arb.github.io/knuth-fascicles/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/), p. 27 (draft pagination); observed): Colour parity (de Jaenisch 1862): the number of queens on white squares in a 4m-queen solution is even, since the sum of xk + k over all rows is even; every 8-queen solution has four queens of each colour. Placements of 4m queens with 3m on one colour exist for m = 4 and m = 6 but not for m = 5.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz) exercise 9 p.27; answer p.36
- **formula** ([pf5b](https://spin-arb.github.io/knuth-fascicles/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/), p. 3 (draft pagination); observed): Encoding: one queen per row, xk = column of the queen in row k, Dk = {1..n}; Pn(x1..xn) holds iff xj != xk and |xk - xj| != k - j for all 1 \<= j \< k \<= n. Pl is the same restricted to k \<= l, so testing Pl given Pl-1 needs only k = l. Equivalently the numbers xk, xk + k and xk - k are each distinct.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz) pp.3-4

### Cost and measurements

- **cost** ([pf5b](https://spin-arb.github.io/knuth-fascicles/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/), p. 4 (draft pagination); observed): n = 16 enumeration: about 98 mems per node with naive comparisons, 30 with Boolean arrays (Algorithm B\*), 8 with Walker's bit vectors (Algorithm W, 9.1 gigamems).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz) pp.4-5
- **data** ([pf5b](https://spin-arb.github.io/knuth-fascicles/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/), p. 5 (draft pagination); observed): Q(n) for n = 0..16: 1, 1, 0, 0, 2, 10, 4, 40, 92, 352, 724, 2680, 14200, 73712, 365596, 2279184, 14772512. Q(27) = 234,907,967,154,122,528 (Preusser and Engelhardt, 2016).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz) pp.5-6; agrees with OEIS A000170 terms 0-16 ([`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv))
- **data** ([pf5b](https://spin-arb.github.io/knuth-fascicles/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/), p. 3 (draft pagination); observed): Backtrack tree (Algorithm 7.2.2B order): n = 4 has 17 nodes, profile (1,4,6,4,2), solutions 2413 and 3142; n = 8 has 2057 nodes, profile (1,8,42,140,344,568,550,312,92), i.e. about 0.01% of the 8^8 = 16,777,216 sequences; n = 16 has 1,141,190,303 nodes with profile peaking near level 12.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz) pp.3-4; agree with OEIS A319283 a(4), a(8), a(16) and A319235 ([`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv))
- **data** ([pf5b](https://spin-arb.github.io/knuth-fascicles/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/), p. 27 (draft pagination); observed): Seven nonattacking queens on 8 x 8 avoiding row r: 312, 396, 430, 458, 458, 430, 396, 312 placements for r = 1..8; avoiding both row r and column r: 40, 46, 42, 80, 80, 42, 46, 40.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz) exercise 6 p.27; answer p.36
- **data** ([pf5b](https://spin-arb.github.io/knuth-fascicles/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/), p. 27 (draft pagination); observed): Queen bees (n x n honeycomb, no two in one line), a relaxation of n queens that drops one diagonal test: H(n) for n = 0..14 is 1, 1, 1, 3, 7, 23, 83, 405, 2113, 12657, 82297, 596483, 4698655, 40071743, 367854835 (Cavenagh and Wanless 2010).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz) exercise 16 p.27; answer p.37

### Limitations

- **limitation** ([pf5b](https://spin-arb.github.io/knuth-fascicles/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/), p. 27 (draft pagination); observed): Whether (ln Q(n))/(n ln n) tends to a positive constant is posed as a research problem (rated HM47); Rivin, Vardi and Zimmermann observed the ratio appears to increase.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz) exercise 15 p.27; answer p.37

### History

- **history** ([pf5b](https://spin-arb.github.io/knuth-fascicles/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/), p. 6 (draft pagination); observed): Proposed by Max Bezzel (1848) and Franz Nauck (1850). Gauss (27 Sep 1850, to Schumacher) described finding all solutions by backtracking and listed the 12 lexicographically first representatives under rotation and reflection: 15863724, 16837425, 24683175, 25713864, 25741863, 26174835, 26831475, 27368514, 27581463, 35281746, 35841726, 36258174. Q(n) for n \<= 11 computed by hand in the 19th century (Sprague computed Q(11), 1899); Onnen Q(12) = 14,200 by hand (1910); Walker Q(13) (SWAC, 1960); Kennedy Q(14) (IBM 1620, 120 hours, 1963); Bunch Q(15) (1974); Bitner Q(16); Preusser and Engelhardt Q(27) on FPGA clusters over 383 days, 2,024,110,796 subproblems (2016).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz) pp.5-6, 25

## Where it is treated

| How | Section |
|---|---|
| defined | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/) |
| uses (unit record) | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/works/pf5c/7.2.2.1/) |
| uses (unit record) | pf9c [§7.2.2.9 Estimating backtrack costs](https://spin-arb.github.io/knuth-fascicles/works/pf9c/7.2.2.9/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → exemplifies | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/concepts/backtracking/) | (observed) | pf5b:7.2.2 pp.3-6 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz)) |
| → counts | `oeis:A000170` (no concept record yet) | (observed) | OEIS A000170 'Number of ways of placing n nonattacking queens on an n X n board', cites pre-fascicle 5B ([`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv)) |
| ← solved by | [Algorithm 7.2.2B (Basic backtrack)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-2b/) | (observed) | pf5b:7.2.2 pp.3-5, Algorithm B* ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz)) |
| ← solved by | [Algorithm 7.2.2W (Walker's backtrack)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-2w/) | (observed) | pf5b:7.2.2 p.5 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz)) |
| ← approached by | [Monte Carlo estimation of backtrack cost](https://spin-arb.github.io/knuth-fascicles/concepts/backtrack-cost-estimation/) | (observed) | pf5b:7.2.2 pp.18-20 and exercise 6 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz)) |
| ← approached by | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/concepts/backtracking/) | (observed) | pf5b:7.2.2 pp.3-6 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz)) |
| ← approached by | [Primary and secondary items](https://spin-arb.github.io/knuth-fascicles/concepts/primary-and-secondary-items/) | (observed) | pf5c:7.2.2.1 pp.6-8 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:365`](https://spin-arb.github.io/knuth-fascicles/errata/#all4a-pre-ps-gz-365) | [v4a](https://spin-arb.github.io/knuth-fascicles/works/v4a/) | p. 672, line 3 | typo | Hyphen removed: 8-queens problem becomes 8 queens problem. | (observed) |
| [`err4f5.textxt:100`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-100) | [v4f5](https://spin-arb.github.io/knuth-fascicles/works/v4f5/) | p. 207, replacement for answer 15 | answer | Replaces answer 15: the n-queens constant sigma = e^{1-alpha}, with Simkin's 2021 analysis and Nobel-Agrawal-Boyd's computation of alpha. | (observed) |
| [`err4f5.textxt:33`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-33) | [v4f5](https://spin-arb.github.io/knuth-fascicles/works/v4f5/) | p. 53, replacement for exercise 15 | new-exercise | Replaces exercise 15 with an HM42 statement of Simkin's 2021 result that the n-queens count Q(n) grows like sigma^n n! with sigma about 0.389. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-corrections-second-reader: log](https://spin-arb.github.io/knuth-fascicles/research/crosswalk/prefascicle-corrections-second-reader/) | `research/crosswalk/prefascicle-corrections-second-reader/` | 5 observation, 1 negative | 2 |
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [concepts-backtracking](https://spin-arb.github.io/knuth-fascicles/research/inventory/concepts-backtracking/) | `research/inventory/concepts-backtracking/` | 2 observation, 1 operation, 1 obstruction, 1 conjecture | – |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [OEIS](https://spin-arb.github.io/knuth-fascicles/classifications/oeis/) | [`A000170`](https://oeis.org/A000170) | exact match | (observed) | terms 0-16 agree with pf5b p.5; entry pinned in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (oeis) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/classifications/oeis/) | [`A319283`](https://oeis.org/A319283) | related | (observed) | number of nodes of the n-queens backtrack tree; a(4)=17, a(8)=2057, a(16)=1141190303 agree with pf5b pp.3-4; pinned in authorities.tsv (oeis) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/classifications/oeis/) | [`A319284`](https://oeis.org/A319284) | related | (observed) | profiles of the n-queens backtrack tree (triangle); cites pre-fascicle 5B; pinned in authorities.tsv (oeis) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/classifications/oeis/) | [`A319235`](https://oeis.org/A319235) | related | (observed) | profile of the 8-queens backtrack tree, 1,8,42,140,344,568,550,312,92, agrees with pf5b p.3; pinned in authorities.tsv (oeis) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/classifications/msc2020/) | [`00A08`](https://zbmath.org/classification/?q=cc%3A00A08) Recreational mathematics | broader external class | (observed) | MSC2020 'Recreational mathematics'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/classifications/msc2020/) | [`05A15`](https://zbmath.org/classification/?q=cc%3A05A15) Exact enumeration problems, generating functions | related | (observed) | MSC2020 'Exact enumeration problems, generating functions'; code and label verified in authorities.tsv (msc2020); match strength is our judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/classifications/wikipedia/) | [`en:Eight_queens_puzzle`](https://en.wikipedia.org/wiki/Eight_queens_puzzle) | close match | (provisional) | title judgement; verify the article exists and matches; second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader:) article title is the enwiki sitelink of Q623317 in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); read on pf5b ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz), sha256 0e8695be…) p.3: match corrected from closeMatch to narrowMatch: Knuth's concept is the n queens problem on an n x n board, with n = 8 one case (92 solutions); the item and article are titled for the eight-queens case, so the external entry is narrower; a reader of the article body (not in this reading's sources) may find it covers general n and restore closeMatch; kept provisional (one reader for the correction); further reading 2026-12-08, [`research/crosswalk/prefascicle-corrections-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader:) article 'Eight queens puzzle' body read in its raw wikitext (rev 1364646763, sha256 7976bab3bb45…, 2026-12-08; [`research/crosswalk/prefascicle-corrections-second-reader/data/wikipedia-structure.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader/data/wikipedia-structure.tsv)); read on pf5b ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz), sha256 0e8695be…, digest checked) p.3: match corrected from narrowMatch to closeMatch: Knuth's problem is n queens on an n x n board (p.3); the article body (raw wikitext read) has sections 'Existence of solutions' and 'Counting solutions for other sizes n', and en:N-queens_problem redirects to it, so the article covers the general problem under its n = 8 name; closeMatch, the first reader's match, restored; kept provisional (one reader for this correction) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/classifications/wikidata/) | [`Q623317`](https://www.wikidata.org/wiki/Q623317) | close match | (provisional) | Wikidata item 'Eight queens puzzle' (mathematical chess problem of placing eight chess queens on an 8×8 chessboard so that no two queens threaten each other), enwiki sitelink en:Eight_queens_puzzle, fetched from Special:EntityData rev 2559598561 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: item of the record's en:Eight_queens_puzzle facet (closeMatch); second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader:) item Q623317, Eight queens puzzle: mathematical chess problem of placing eight chess queens on an 8×8 chessboard so that no two queens threaten each other (enwiki 'Eight queens puzzle', rev 2559598561), in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); read on pf5b ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz), sha256 0e8695be…) p.3: match corrected from closeMatch to narrowMatch: the saved item's description is placing eight queens on an 8x8 chessboard, one case of Knuth's n queens problem on an n x n board; narrower; kept provisional (one reader for the correction); further reading 2026-12-08, [`research/crosswalk/prefascicle-corrections-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader:) item Q623317 'Eight queens puzzle' (mathematical chess problem of placing eight chess queens on an 8×8 chessboard so that no two queens threaten each other; aliases Eight queens problem, 8 queens problem, 8 queens puzzle, N queens puzzle, N queens problem; enwiki 'Eight queens puzzle', rev 2559598561) in this reading's Special:EntityData answer ([`research/crosswalk/prefascicle-corrections-second-reader/data/wikidata-items.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader/data/wikidata-items.json)); read on pf5b ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz), sha256 0e8695be…, digest checked) p.3: match corrected from narrowMatch to closeMatch: the item's English description is the 8 x 8 case but its aliases include 'N queens problem' and 'N queens puzzle' and its enwiki sitelink article treats general n; closeMatch restored; kept provisional (one reader for this correction) |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
