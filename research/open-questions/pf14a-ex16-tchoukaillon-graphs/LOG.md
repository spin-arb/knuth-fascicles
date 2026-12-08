# open-questions--pf14a-ex16-tchoukaillon-graphs

Investigation log (append-only). Claim `open-questions--pf14a-ex16-tchoukaillon-graphs`, mechanism `oq:pf14a:ex-16`.

## The located question (restated, not transcribed)

pf14a (`fasc14a.ps.gz`, registry row `fasc14a.ps.gz`, dated 18 Sep 2026), Section 7.5.1 *Bipartite matching*, exercises p.9-10; answers p.13-14.

- Algorithm H (Hopcroft-Karp, pp.4-5) builds, round by round, a layered dag of shortest augmenting paths (SAPs) whose final level has L boys, and removes a maximal set of vertex-disjoint SAPs by depth-first search. Theorem H and Corollary K give O(sqrt s) rounds.
- Exercise 15 [M34] (p.9) supposes a perfect matching of size s. (a) If every augmenting path of the current matching has the same length, the dag has f <= every level size; (b) so at least ceil(f/(L+1)) SAPs are found. (c) A *Tchoukaillon graph* is one that might cause Algorithm H to keep satisfying (a)'s assumption for L = 2, 3, ..., starting from floor(s/2) free girls after H1 and removing only ceil(f/(L+1)) SAPs each round. (d) asks for one with s = 16.
- Answer 15(c) (p.13): the update f <- floor(L f/(L+1)) is exercise 11(b)'s l_{k,s} rule, so such a graph takes about sqrt(pi s) rounds. Answer 15(d) (p.13-14) represents each dag by an f x L matrix of pair indices (the basic paths), describes the L -> L+1 transition as choosing floor(L f/(L+1)) disjoint left-to-right paths with L-1 rightward steps and one same-column step, and gives one s = 16 solution (five matrices, 19 edges besides the perfect ones), noting that it nearly follows the Tchoukaillon arrays Q(n) of exercise 13 except that b8 - g11 is forbidden by maximality of the first matching.
- **Exercise 16 [46]** (p.10): does a Tchoukaillon graph exist for arbitrary s? Answer 16 (p.14) adds a harder question: does any graph force more rounds than a hypothetical Tchoukaillon graph would.

## Frozen rule and budget (written 2026-12-08, before any run beyond s = 16)

Formalisation used here (ours; the exercise leaves "might cause" informal):

- **Phase-level Tchoukaillon sequence** for s: matchings M_1, M_2, ..., M_n, M_{n+1} = M* (the perfect matching g_k - b_k) in the graph G = union of all of them, such that M_1 is maximal in G with floor(s/2) free girls; and in round i (L = i+1) with f_i free girls: (a') M_i xor M* is f_i paths each with exactly L boys and the shortest augmenting path has L boys; M_i xor M_{i+1} is exactly ceil(f_i/(L+1)) vertex-disjoint augmenting paths of L boys (so f_{i+1} = floor(L f_i/(L+1))); and that set is maximal (no further SAP avoids it), as Algorithm H's dag deconstruction always delivers. Taking G as the union is without loss: extra edges can only destroy these conditions.
- **Literal (a)**: additionally, every augmenting path of M_i (not only the basic ones) has exactly L boys. Recorded separately, because Knuth's own s = 16 solution fails it (found during setup, see below); answer 15(a)'s proof uses only (a').
- **Literal Algorithm H**: the graph, given as an edge list in some order (answer 6 builds GLINK; answer 7 is H1), drives a faithful implementation of Algorithm H through the f sequence. Searched, not assumed.
- Search space: Knuth's matrix model of answer 15(d) (pairs outside the matrix are matched perfectly; first matrix rows (1,2),(3,4),...). A found sequence is re-verified from scratch by the model-free checker `tools/tch.py:check_sequence`. A model-relative failure is not a non-existence proof.
- Evidence level: a verified graph for a given s is a construction (proof of existence for that s); a range of s is computational evidence about exercise 16, never a proof for all s. A general construction would need a proof, which this investigation records only if it has one.
- Phases: (A) phase-level search for every s = 2..80 (or until a 3-minute-per-s limit is hit); (B) literal Algorithm H realisability of the found graphs for s <= 40 by search over edge orders; (C) whether literal (a) is satisfiable for small s, by exhaustive search in the matrix model; (D) free literature status (Hopcroft-Karp worst-case phase counts; Tchoukaillon/Hopcroft-Karp connection).
- Budget: 4 cores, 3 hours wall for all phases; nothing is communicated outward (any report to Knuth is needs_louis).

## Source pin

`fasc14a.ps.gz` fetched 2026-12-08 from https://www-cs-faculty.stanford.edu/~knuth/fasc14a.ps.gz: sha256 02a85abb2095953bb3589e10dfe9794fd2e37feb94ec30311b067772c8b3a93e, equal to sources/registry.tsv. Text via Ghostscript ps2pdf + pdftotext -layout (local only; not committed).

## Setup observations (before the frozen phases)

1. The 19 extra edges listed in answer 15(d) are exactly the union of the five printed matrices' matching edges minus the perfect pairs (35 = 16 + 19 edges; `tch.edges_of_sequence` equals the printed list as sets).
2. Knuth's s = 16 solution passes every phase-level condition (a') of the checker.
3. It does **not** satisfy the literal hypothesis of 15(a) in rounds L = 2..5: there are longer augmenting paths, for example with the first (maximal) matching b_{2j-1} = g_{2j}, the path g7 - b7 = g8 - b5 = g6 - b4 has 3 boys while L = 2 (edges g8 - b5 and g6 - b4 are both in the printed list). `tools/longpath.py` prints one per round. So the operative condition in 15(c)/(d) is (a'), the basic paths, not "every augmenting path".
4. A first depth-first search in the matrix model (`tools/search.py`, preferring same-row steps) finds sequences for every s = 2..16 in under a second each, and for s = 16 rediscovers exactly the printed solution.

## Phase A: phase-level search (2026-12-08 12:01-12:30Z)

`tools/search.py S 180` (deterministic depth-first search, same-row steps first), four processes. Results in `data/phase-a/sS.txt`; every found sequence re-verified from scratch by `tools/summarise.py` (model-free checker, including the exhaustive literal-(a) test), table in `data/summary.tsv`.

- **Found and re-verified for every s = 2..29.** Times: under 0.3 s up to s = 23, about 20 s for s = 24..29.
- **s = 30..33: not found.** 180 s, then a second deterministic run of 900 s each (`data/phase-a-long/`), about 19 million candidate rows each. A randomised-restart variant (node cap 3000, 150 s) did not find s = 30, 34 or 40 either. These are budget limits of this search, not evidence of non-existence. s = 30 = Q_9 is exactly the first s whose trajectory has eight dag rounds (f = 15, 10, 7, 5, 4, 3, 2, 1), so the search hardness rises with the new round.
- Every found graph after s = 5 fails the literal 15(a) hypothesis in all but the last one or two rounds (column `literal_a_rounds_failing`), like Knuth's.
- The s = 16 result is the printed solution; the other solutions are new constructions as far as the sources read here go (the exercise gives only s = 16).

## Phase B: literal Algorithm H (2026-12-08 12:10-12:33Z)

`tools/tch.py:algorithm_h` implements steps H1-H17 as printed, with answer 6's edge-node construction and answer 7's H1 (girls visited M down to 1, first free boy taken). Self-test (`tools/selftest.py`, `data/selftest.txt`): on 20,000 random bipartite graphs with M, N <= 14 the final matching is maximum (against a plain augmenting-path matcher), valid, L strictly increases, and Theorem H's bound holds at the end of every round.

`tools/realise.py` searches girl numberings (girls free in M_1 numbered lowest, otherwise H1 cannot reproduce M_1: with the printed numbering, H1 would give g11 the boy b9 before g10 is visited) and per-girl edge orders, scoring the prefix of the round trajectory (H1 free count, then (L, f, SAPs found) per round) matched against the Tchoukaillon target.

- **Realised for every s = 2..17**, including Knuth's own s = 16 graph: the edge input list in `data/phase-b/s16.txt` (35 edges) makes the literal Algorithm H leave 8 girls free after H1 and then run rounds L = 2..6 removing 3, 2, 1, 1, 1 SAPs. Each edge list is re-run by `tools/summarise.py`. So Knuth's 15(d) graph is a Tchoukaillon graph in the literal "might cause Algorithm H" sense, not only at phase level.
- **s = 18..23: not realised within 120 s each** (best: the trajectory matched through round L = 3 or L = 2). For s = 18, six further phase-level solutions from different seeds (`data/phase-b-alt/`) were also not realised in 40 s each. Unknown whether this is a search limit or a real obstruction of Algorithm H's depth-first SAP order; nothing here is evidence of impossibility.
- A recording bug was found and fixed before the final run: the first version of realise.py could store the edge list of a rejected mutation as the best state (caught because the re-run of s = 2 disagreed). All phase-B files were regenerated after the fix.

## Phase C: is the literal 15(a) hypothesis satisfiable? (12:26Z)

`LITERAL_A=1 tools/search.py` (also prunes on "every augmenting path has L boys"), results `data/phase-c/`. In the matrix model, exhaustively (first matrix fixed as (1,2),(3,4),...; every other choice enumerated): **no sequence exists for s = 6, 7, 10, 11**; sequences exist for s = 4, 5, 8, 9; s = 12 timed out at 180 s. So the literal hypothesis of 15(a) cannot be the definition intended in 15(c) (it would already exclude s = 6), confirming that the operative condition is (a'). Model-relative: a graph outside the matrix model is not excluded by this.

## Phase D: free literature status (fetched 2026-12-08)

| source | pin | what it establishes |
|---|---|---|
| DIMACS/Rutgers Experimental Mathematics Seminar page, "Tchoukaillon Numbers", D. E. Knuth, 27 Jan 2022, https://dimacs.rutgers.edu/dimacsevents/seminar-details/tchoukaillon-numbers | html sha256 8847ab21…66df5 | Knuth's abstract ties Tchoukaillon to whether Hopcroft-Karp has bipartite inputs with nonlinear running time, and states that nothing was then known about that question. Video (vimeo 672468553) not watched. |
| F. Hegerfeld and S. Kratsch, "On adaptive algorithms for maximum matching", arXiv:1904.11244v1 (25 Apr 2019) | pdf sha256 2c1fcdcf…6466 | Section 5: an algorithm that follows the phase framework (any maximal set of vertex-disjoint shortest augmenting paths per phase) *may choose* augmentations giving Omega(sqrt n) phases on paths (Lemma 5.1), trivially perfect graphs, and bipartite chain graphs (Theorem 5.6: graph a_i - b_j for i >= j, n = k(k+1)/2 - 1 per side, k phases). The abstract concludes time Omega(sqrt(n) m) for the framework. |

Reading. Exercise 16's existence question for Tchoukaillon graphs is not answered by either source; no source found states a Tchoukaillon graph beyond Knuth's s = 16. Hegerfeld-Kratsch is relevant to answer 16's harder question and to the 2022 abstract: in the phase framework with adversarial choices, Theta(sqrt s) phases are already attainable on explicit families. Arithmetic from their Theorem 5.6 sizes (ours, provisional): a perfect matching of size s ~ k^2/2 and k phases, i.e. about sqrt(2s) ~ 1.41 sqrt(s), fewer than the sqrt(pi s) ~ 1.77 sqrt(s) of a Tchoukaillon graph. Whether their choices are reachable by Algorithm H's literal depth-first order (H11-H17, fixed edge order), and whether each of their phases costs Theta(m) work in Algorithm H, are not established here; so this does not settle Knuth's "nonlinear running time" question for Algorithm H itself. Searches: web searches for Tchoukaillon with Hopcroft-Karp, and for Hopcroft-Karp phase lower bounds (2026-12-08). Not found is not proof of absence.

## Stop

Stopped at about 12:36Z, roughly 50 minutes of wall time on four cores (setup from 11:50Z, frozen phases 12:01Z-12:36Z), well inside the 3 h budget: the remaining steps need a different method (below), not more time on the same one. Not done: s >= 30 at phase level (needs a faster search: a C port, or a SAT encoding of one round with the earlier-round conditions as constraints); literal realisation for s >= 18 (a search that couples graph choice and edge order, or a constructive edge order following Algorithm H's BLINK discipline); a general construction or proof.
