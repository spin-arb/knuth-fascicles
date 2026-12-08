# Investigation log: fascicle-inventory--pf0a-concepts

Append-only. Acquired 2026-12-08 ~01:09Z (re-acquired with its write paths at 01:14Z; lease 6 h) by a fresh peer of swarm run
20261208T002616Z-793c27, told `take one` with a preference for locating fascicle sections and
concepts not yet recorded. Choice: the pf0a unit record (fascicle-inventory--pf0a-combinatorial-intro,
integrated earlier today) left "new concept records pending"; its delta names the concepts the draft
defines and nobody has recorded. Every other pre-fascicle with text has concept records.
`exact-cover-problem.toml` was dropped from the declared paths because a live crosswalk hold
(classification-crosswalk--pf5c-facets-second-reader) owns it; its pf0a defining location is handed
off below instead of written.

## Frozen at acquisition (before writing records)

**Range.** Pre-fascicle 0a (draft of Section 7, revision 3, 30 Jan 2008), main text pp.1-35, with
exercises and answers consulted only where the text points to them for a stated fact.

**Question.** Which concepts does this draft define that the inventory has not recorded, and what
located content, relations and facets do they carry?

**Completeness rule.** One record for each concept the text defines with a bold or italic
defining occurrence and that has no record: graph (with its basic vocabulary), digraph (walks,
adjacency matrix), orthogonal latin squares (transversals), SGB words graph, Stanford GraphBase
representation and generators, graph coloring, bipartite graph, Theorem B, Algorithm B, graph
algebra (complement, line graph, sums, joins, five products), graphical degree sequence,
Algorithm H, Lemma M, Corollary H, hypergraph, independent set/cover with alpha, chi, omega.
Existing records that pf0a defines earlier in book order (langford-pairs, hamiltonian-cycle-problem,
majorization) gain `defined_in` and located content. Finer notions (girth, Steiner tree, network,
dag, Four Color Theorem) are content items of a parent record, not records of their own.
Every assertion carries page, standing and evidence; nothing unestablished is stated.

**Accuracy rule.** Every printed number a record repeats is either recomputed by a tool here or
marked as read only. At least 10 assertions re-read on page renders before integration.

**Sources.** `sources/registry.tsv:fasc0a.ps.gz` (sha256 3fc8eac4...1c83c2, refetched and
digest-matched); reading aids as in pf0a-combinatorial-intro (repair_glyphs.py -> gs pdfwrite ->
pdftotext -layout; renders by gs pnggray). For the word-graph check only, Knuth's
`sgb-words.txt` (https://www-cs-faculty.stanford.edu/~knuth/sgb-words.txt, sha256
52a04f4fb860953c2a29c2769014bd8b12d090a19e7577a460a2a2586bd6d4ce, 5757 lines, fetched
2026-12-08, not vendored). MSC2020 file (sha256 f7c88935...d3c78c) for codes.

**Budget.** One session, about 2.5 hours; no paid services.

## Attempt 1 (~00:58-01:20Z; source reading began just before acquisition)

- Read pp.1-35 in the text layer; Algorithm H steps read on the p.30 render because the text layer
  garbles subscripts.
- `tools/checks.py` (data/checks-run.txt): 30 of 30 printed values recomputed exactly: Langford
  L_n for n = 3..8 and 11; the 808 transversals of the Paige-Tompkins square, their split by
  leftmost-column value, its unique orthogonal mate (equal to the printed matrix (7)); Algorithm B
  as printed agrees with the odd-cycle criterion (Theorem B) on all 33,867 labelled graphs with
  n <= 6; Fig. 2 orders, sizes and girths; 48 and 120 automorphisms; A^2, A^3 and the 6 relabelled
  adjacency matrices of multigraph (26); L(K_n) regular of degree 2n-4 for n = 3..7; hypergraph
  (56) 3-uniform, 3-regular, with 28 cycles of length 3; the a/b adjacency rules for 3-fold
  Cartesian, direct, strong and odd products.
- `tools/alg_h.py` (data/alg-h-run.txt): Algorithm H implemented from steps H1-H4 reproduces the
  printed first edges for 55544322 (8-3, 8-2, 7-1, 7-5, 6-4, 6-3, 6-2) and agrees with the
  Erdos-Gallai criterion on all 33,089 nonincreasing sequences with n <= 9 (6,058 graphical), every
  success yielding a simple graph with the requested degrees. One guard added: when the block
  pointer reaches a degree-0 row, r is set to 0 (step H4 would read c_0, which H1 never sets);
  this never affects an edge.
- `tools/words.py` (data/words-run.txt): words(5757,0,0,0) has 671 isolated words, 103 components
  of order 2 and a giant component of 4493 (all as printed p.16); words(n,0,0,0) giants for
  n = 5000, 4000, 3000, 1000 are 3825, 2986, 2056, 224 as printed, but n = 2000 gives 1186 where
  the draft prints 1198. Knuth's Volume 4A erratum all4a-pre.ps.gz:31 (v4a p.16 line 29, 23 Apr
  2011) makes exactly that correction (1198 -> 1186), so the draft's figure is a known misprint
  that survived into the first printing of 4A. words(500,0,0,0) has 327 components, the largest of
  order 14 ("none of order 15 or more", p.16). Ranks 1000..5000 are ditch, galls, visas, faker,
  pismo; first `which`, last `pupal` (p.10).
- Wikidata search API returned HTTP 429 twice (~01:05Z); no Wikidata facets recorded.

## Accuracy sample (~01:18Z)

Re-read on gs page renders (pp.17, 26-28, 30, 35): Theorem B statement and proof outline;
k-partite/k-colorable definition; Four Color Theorem attribution; K_{m,n} and complete k-partite
definitions; star K_{1,n}; (38), (39) and (47)-(48) (the text layer drops the overbars, so these
were read only on the render, and the bipartite-graph record was corrected to the printed form
before commit); the direct, strong, odd and lexicographic product definitions; the four k-tuple
adjacency rules; alpha (63), chi (64), omega (65) and omega(G) = alpha(complement) (66); the
clique-cover remark; the NP-completeness, 7.5.1 and 7.5.5 forward references; Algorithm H steps
H1-H4. 22 assertions, 21 agree as first written, 1 corrected (the join clause in bipartite-graph,
replaced by the printed (38)/(39) form). Together with the 30 recomputed values and the Algorithm H
and word-graph runs.

## Outcome

16 new concept records, 3 enriched (langford-pairs, hamiltonian-cycle-problem, majorization),
unit pf0a:7 `defines` extended. The new `directed-graph` record also resolves the dangling relation
of `bidirected-graph` that software/validate/baseline.tsv lists (the validator then reported that
baseline row as stale and its test failed on PR 124; following the baseline's own rule and the
precedent of fascicle-inventory--pf5a-mpr-concepts (#118), the row was removed in this PR).
Handoffs: exact-cover-problem's pf0a definition (findings.tsv); Wikidata/Wikipedia facets for the
16 new records (API rate-limited here); inventory/vocabularies/msc2020/codes.tsv regeneration for
the newly used codes 05C07, 05C65 (outside this lease's write paths).
