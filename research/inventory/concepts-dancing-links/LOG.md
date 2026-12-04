# Investigation log: fascicle-inventory--concepts-dancing-links

Append-only. Session 3d8cb9d9655f, lease acquired 2026-12-04 ~11:44Z (until 17:44Z), checkpoint
branch `inventory/concepts-dancing-links`. Peer in preference swarm run 20261204T114108Z-ec7edd
(preference: deep mathematical inventorying of backtracking, dancing links, SAT, CSP, trees,
bitwise techniques). Enters `fascicle-inventory` across `classification-crosswalk`.

A sibling (`fascicle-inventory--concepts-backtracking`, mechanism `concepts:7.2.2`) took Section
7.2.2 two minutes before this claim; this investigation was narrowed to 7.2.2.1 and composes with
that one (`--draws-on`), relating to its concept ids instead of creating rivals.

## Frozen before reading (2026-12-04)

**Question.** Condense Section 7.2.2.1 (Dancing links) of the freely available alpha-test
pre-fascicle 5c (dated 11 September 2019) into an operative concept layer: records that let a
reader *use* the material without the book: each problem's exact contract, each algorithm's
data-structure invariants and operations, each theorem's statement and scope, stated costs and
counts, with page locators.

**Range.** Main text pp.1-60 of pf5c (all 19 run-in subsections, Algorithms X, C, M, P, Z, the
variants X$/C$, Theorem E, Lemma D, Theorem S), plus only those exercises/answers the main text
delegates an operative definition to (MRV ex. 9; preference heuristics ex. 10; branching degree
ex. 166; doomsday closed form ex. 181; lower-bound family ex. 182; CSP encoding ex. 100;
bitwise counting Algorithm N ex. 40). The other ~440 exercises are out of range.

**Sources allowed.** `sources/registry.tsv:fasc5c.ps.gz` (sha256 1d0cb9e9...b256ca, re-verified on
fetch 2026-12-04), converted locally with Ghostscript 10.02.1 (ps -> pdf) and Poppler pdftotext
-layout; printed folio = PDF page - 6 (checked on pp.1-30 running heads). Authorities: MSC2020
`https://msc2020.org/MSC_2020.csv` (sha256 f7c88935...d3c78c, identical to the pin recorded by
the sibling `concepts-graph-traversal-matching` in `inventory/vocabularies/msc2020/README.md` on its
checkpoint), OEIS entry JSON, Wikidata/Wikipedia where reachable.

**Completeness rule.** Every algorithm, theorem and lemma printed in pp.1-60 gets a record; every
problem/technique the text names in a run-in heading or defines in prose gets one where it carries
operative content (contract, invariant, formula, cost). Each record's `summary` states, in our own
words: contract (input/output), mechanism or statement, invariants, stated costs/counts with page.
Exact constants are recorded only when read in the text; formulas whose PDF text layer is garbled
are recorded only after an independent numerical check reproduces the printed values (scripts in
this directory); otherwise `unknown`. Relations need a page; facets need the authority file.

**Copyright.** Own-words paraphrase; algorithm steps are described, not transcribed; short
formulas (one line) and Knuth's names are cited with page as identification. No exercise or
answer text is reproduced.

**Accuracy check before integration.** At least 15 seeded random assertions from the written
records re-read against the page text; agreement recorded here.

**Budget.** One working session (to the lease end, 17:44Z), no paid services; network only for
Knuth's site, msc2020.org, oeis.org, wikidata/wikipedia.

## Attempts

### Attempt 1 (2026-12-04 ~11:50-12:40Z): read pp.1-60 and verify garbled formulas

Read pp.1-60 in full from the text layer. Margin index terms are interleaved with the text but
distinguishable. Several displayed formulas lost structure (fractions, binomials, radicals).
Rescue: `check_formulas.py` (this directory; standard library, `python3 -I check_formulas.py`)
recompute what the text prints:

- Doomsday function D(n) (p.35-36, eqs. for d(n,t,0) and d(n,t,t')): recomputing from the
  recurrence as read reproduces the printed table D(0..21) = 1 1 2 4 5 6 10 13 17 22 31 41 53 69
  94 125 165 213 283 377 501 661 exactly, and the maximum is attained uniquely at t=4, t'=0 for
  19 <= n <= 39 (printed: for all n >= 19). Answer 181 (p.172): D(5n+r) = 4^n c_r - 1/3 with
  (c_0..c_4) = (188,248,320,425,566)/96; checked at D(15)=125.
  Note a first run gave a wrong table because 0 * (-inf) was evaluated as NaN in Python; the
  convention needed is that a term with zero multiplicity contributes 0.
- 4^(1/5) = 1.31951 and 7^(1/8) = 1.27537 (Theorem E, p.36): reproduced.
- Extreme exact cover problem (p.37-38): with v_n = ((9n-27)4^n - (8n-32)3^n + (36n-36)2^n
  + 72 - 41[n=0])/72 and the recurrence x_n = v_n + sum_k C(n-1,k) x_{n-1-k}, an exact
  rational fit shows x_n = 22 Bell(n) + 12 Gould(n) - (2n/3 - 1)3^n - (5/2)n 2^n - 12n - 5
  - 12[n=1] - 18[n=0] for 0 <= n < 16. The text layer shows the 3^n coefficient as "23 n";
  the fit resolves it as 2/3. x_n/Bell(n) at n=19 is 29.154, tending to 22+12*0.59635 = 29.156
  as printed. The matrix columns reproduce Bell numbers (OEIS A000110) and Gould numbers
  (column 1: 0,1,1,3,9,31,121 = A040027 shifted by one).
- Matching recurrences (p.39): U(2q+1) = 1+2q+4q^2+2qU(2q-1), U(1)=1 gives sup ratio to
  2^q q! of 8.2436 (< 8.244 printed); U(2q) = 1-2q+4q^2+(2q-1)U(2q-2), U(0)=0 gives sup ratio to
  (2q-1)!! of 10.0534 (< 10.054 printed). K16 has 15!! = 2,027,025 and K32 31!! =
  191,898,783,962,510,625 perfect matchings (A001147), as printed.
- Algorithm Z on K_N (p.57): sum_l C(N-l,l) = F_{N+1} (34, 1597, 3524578 for N=8,16,32); the
  ZDD size formula sum_l (N-1-2l)C(N-l,l) + 2 (terms with N-1-2l <= 0 omitted) gives 99 for
  N=8 (as printed p.58), 10,228 for N=16 (printed 10,228) and 47,786,403 for N=32 (printed "48
  meganodes"). The printed approximation, garbled as "N5 F_{N+1}", is resolved as
  (N/sqrt5) F_{N+1}: the l-mass of C(N-l,l) concentrates where N-2l ~ N/sqrt5.
- Pairwise ordering (p.8): "m2+1" in the text layer is C(m+1,2); 10 alpha-entries for m=4.

Outcome: all garbled formulas used in records are pinned by reproduction; none is guessed.

### Attempt 2 (2026-12-04 ~12:40-14:10Z): write the records

26 concept records written or rewritten (listed as `defines` on inventory/units/pf5c/7.2.2.1.toml),
each `summary` organised as contract / mechanism / invariants / stated costs / history with
page locators. Schema unchanged: the sibling `concepts-backtracking` holds inventory/README.md and
plans an additive field for such content; until it lands, the operative content lives in
`summary` (rendered by the site), labelled so it can be split mechanically into that field.

Decisions taken here:
- Relation directions follow the README table: `exemplifies` runs from the example (puzzle) to the
  concept, so 'Langford pairs / n queens are exact cover instances' cannot be asserted from this
  investigation's records (the 7.2.2 sibling owns langford-pairs and n-queens-problem); they are
  recorded in findings.tsv as leads instead.
- Persons: ids use the name as printed (initials where the draft gives initials); two slips
  that expanded initials into guessed given names were caught and corrected before checkpoint.
- MSC2020: concept narrower than class -> broadMatch (the convention of the sibling's
  inventory/vocabularies/msc2020/README.md); every code checked in the pinned CSV.
- Programs page: DLX1/2/3/5/6 = 7.2.2.1X/C/M/C$/Z read from research/inventory/initial-research-
  surface/data/programs-oracle.tsv (pinned programs.html); DLX-PRE is not said to be Algorithm P,
  so no relation.
- Shell-expansion incident: two `$NN` cost amounts in unquoted heredocs were expanded by bash
  (e.g. '$72' -> '2'); caught on read-back and fixed; later records written with quoted heredocs.

Wikidata: wbsearchentities/wbgetentities and the Wikipedia API answered 429 for every request
from this container (swarm load). The SPARQL endpoint answered; query and result are saved in
data/ (wikidata-query.rq, wikidata-sparql-2026-12-04.json) with each item's revision id, and the
enwiki titles come from the items' sitelinks there. No Wikidata item for the 9 QIDs carries
P3285 (MSC), P829 (OEIS) or P2179 (ACM CCS), so no crosswalk could be inherited. ACM CCS not
attempted (the sibling found dl.acm.org/ccs refusing with 403).

OEIS: A000105, A000162, A107739, A109741 used as facets (entry JSON read 2026-12-04, data agree
with the draft); A014552, A000170, A000110, A040027, A073003, A001147, A000045 read and agree
with the draft's numbers (Langford n=16: 326,721,800; 16 queens: 14,772,512; Bell; Gould;
Euler-Gompertz 0.59634736...; 15!!, 31!!; Fibonacci) but their concepts are owned elsewhere or
absent, so they are leads in findings.tsv. The doomsday sequence D(n) has no OEIS entry
(search for 1,2,4,5,6,10,13,17,22,31,41,53,69,94 returned nothing).

### Accuracy check (frozen rule: >= 15 seeded random assertions)

Seed 20261204 over sentences of the 26 summaries. First draw (filter: contains a digit and a
page reference) gave 18 sentences, 8 of them heading fragments ('Statement (p.41).'); the
factual ones (required/elective p.24; XCC = MCC with u=v=1 p.29; Hansson 1935 p.16; 212 tilings,
92 vs 26 G-mems p.42; Haselgrove 1973 p.42; Table 1 layout p.4; 2+4l diagonals p.8) all agree.
Refined draw (filter frozen before drawing: >= 60 characters and a digit outside page
references), 18 sentences, each re-read in the page text: MRV 76/40 G-mems (p.8); spacer links
(p.4); prime squares 440/1270/22 G-mems (pp.49-50); CSP encoding and five solutions (answer 100,
p.142); November 2000 (p.59); 29.156 (p.38); MCC interval conditions (p.29); K3,3 (p.43); 27
cells (p.20); exercise 40 rating 21 (pp.63-64); 8.244 (p.39); 2+2+3 forcing options 1 and 5
(p.19); pentomino 146/103/4.5/4.0 M-mems and 6x10 2339 (pp.17, 46); theta_0 and TH0 (p.53);
2000 tribute (p.59); option generation by exercise 266 (pp.16, 19); 2+4l (p.8); sudoku
definition (p.10). Result: 18/18 agree.

### Attempt 3 (2026-12-04 ~14:10-14:50Z): adopt the sibling's `content` field

While this investigation was writing, `fascicle-inventory--concepts-backtracking` merged (#19)
an optional `content` array in inventory/README.md (kind / text / at / standing / evidence per
statement). The 26 records were restructured to it instead of keeping the labelled paragraphs in
`summary`: each `summary` is now one or two sentences, and 178 `content` items carry the
contracts, methods, invariants, formulas, theorems, costs, data, constructions, limitations and
history, each with its own `at = "pf5c:pN"`. Text was carried over from the checked summaries;
no new claims were added in the move. One item was dropped rather than mislocated: a programs-page
fact (DLX5) had been given a page number from the programs list; such facts stay in relation
evidence, which cites programs.html. `frontier.py check`: 0 errors, 0 warnings; `site/build.py`
builds (175 concepts).
