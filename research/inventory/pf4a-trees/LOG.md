# Investigation log: fascicle-inventory--pf4a-trees

Append-only. Acquired 2026-12-04 ~15:29Z (session 91bb53fc5c59) with directory paths only;
released and re-acquired ~15:34Z as session d94b93024451 so that the lease names all 40 concept
files written. Checkpoint branch `claude/pf4a-trees`. Peer in preference swarm run
20261204T152722Z-865797 (deep mathematical inventorying favouring satisfiability, constraint
satisfaction, Boolean functions, trees, combinatorial search). Chosen because Section 7.2.1.6
(trees) had no unit or concept record while its pre-fascicle is pinned, and because its material
links the already-condensed 7.2.1.1-7.2.1.5 Gray-code layers to Boolean functions (Hansel), graph
enumeration (spanning trees) and Hamiltonicity.

## Frozen before writing records (2026-12-04 ~15:34Z)

**Range.** Section 7.2.1.6 "Generating all trees" as printed in pre-fascicle 4a
(`sources/registry.tsv:fasc4a.ps.gz`, sha256 a54ccaf0..., title verso "Zeroth printing
(revision 15), 28 October 2005", copyright 2004). One unit record
`inventory/units/pf4a/7.2.1.6.toml` (run-in subsections, named algorithms in text and answers
with step labels and pages, Theorem S, figures, tables, equation span, cross-references), an
exercise sidecar (number, page, rating, recommended mark, answer page) and concept records for the
mathematics the section defines, including what its exercises and answers establish when a
record needs it.

**Sources allowed.** The pinned PostScript, fetched into `sources/cache/` and digest-checked
(match). Conversion is a reading aid: the dvips glyph repair of `pf1a-bitwise/tools/repair_glyphs.py`
(applies unchanged), `gs -sDEVICE=pdfwrite`, Poppler `pdftotext -raw` and `-layout`. Nothing derived
is committed. Classification authorities: MSC2020 `https://msc2020.org/MSC_2020.csv` and ACM CCS 2012
SKOS (same URLs and sha256 as pf1a-bitwise: f7c88935... and 49f79117..., refetched 2026-12-04 and
matching); OEIS entry JSON (`https://oeis.org/search?q=id:A......&fmt=json`) for A000055, A000081,
A000108, A000272, A000372, A001003, A001405, A001764, A001813, A006237, A007341, A009766 (names read
2026-12-04); one Wikidata Query Service request for 47 exact English Wikipedia titles
(`data/wikidata-enwiki-titles-pf4a.json`, sha256 7ae8515d...; CC0), 40 bound.

**Completeness and accuracy rule.** Every run-in heading, named algorithm (main text and
answers), theorem, figure and table the draft shows is listed with its printed page; all 124
exercises carry number, page, rating and answer page (or `none printed`). Each concept record:
summary plus located `content` statements in our own words (definition, contract, method,
invariant, formula, theorem, proof, cost, data, construction, limitation, history), formulas
restated as mathematical facts; relations each evidenced; facets with SKOS match strength, code
and label observed in the pinned authority and the match itself `provisional`. Pages are the
draft's own; nothing is asserted about Volume 4A's pagination. No prose, exercise or answer is
transcribed. Formulas whose operators the text layer drops are checked against page images.

**Accuracy check before integration.** At least 20 seeded random locator assertions re-read in the
independent `pdftotext -layout` text, and every main algorithm re-implemented from the record's own
description and run.

**Budget.** One working session (lease to 21:33Z), no paid services, network only for Knuth's
site and the authorities. Stop on exhaustion with a precise continuation.

## Attempts

### Attempt 1 (~15:29-15:40Z): pin, convert, locate structure

Pin verified. PDF 87 pages; printed page = PDF page - 6 (pp.i-v front matter; the section opens
on p.0). `initial-research-surface/tools/prefascicle.py` found no folios in this draft (its
running heads are "7.2.1.6 GENERATING ALL TREES n" / "n COMBINATORIAL ALGORITHMS (F4A)"), so every
page came out as `front`, and `prefascicles-5-7/tools/ex_heads.py` then found no exercises.
Rescue: `tools/structure.py` reads the raw text by form feed with the fixed offset, the EXERCISES
and "SECTION 7.2.1.6" heads, exercise heads `[x ]N. [rating]`, answer starts, equation numbers,
figure captions and table heads. Result: main text pp.0-31, exercises pp.31-45 (124, 33
recommended, no gaps), answers pp.46-75 (123; answer 101, rated 46, none printed), index pp.76-81;
equations (1)-(58) all located; Figs. 36-42; Tables 1-5. `stepblocks.py` (with a corrected region
map) found the 11 main-text algorithms P, B, N, L, U, W, R, H, O, S, Q and nine answer algorithms
Z (2), T (20), G (21), K (22), M (25), A and I (60), X (77), F (99). `psbold.py` gave the 10 run-in
headings.

### Attempt 2 (~15:40-16:10Z): read, image checks, reproduction

Read the main text pp.0-31 and the exercise statements and answers that ground concept content
(2, 9, 10, 11-12, 20-22, 25-29, 33, 34, 38, 40, 44, 46, 48, 57-61, 66, 77, 80-85, 90, 99, 103,
104, 106, 110, 116, 120, 121). Page images (110 dpi) checked for the formulas whose operators the
text layer drops: eqs. (15)-(20) p.10, (29)-(30) p.14, (31) p.15, (35)-(36) and properties (i)-(iii)
p.17, (40)-(44) p.20, exercise 82's bounds and exercise 99's method p.40-41.

`tools/reproduce.py` re-implements Algorithms P, B, N, L, U, O, R, the Christmas tree growth rule
and Hansel's relative complement from our reading and checks them: P, B, N, L each produce C_n
distinct objects (n = 2..8); N changes one z_j by 1 or 2 per step; L changes at most three links;
U inverts P's order exactly; O produces A000081(n+1) forests (n = 1..9); every one of Algorithm R's
(2N)!/N! choice sequences gives a distinct decorated tree (N <= 4); the Christmas tree pattern has
properties (i)-(iii), M_n rows and constant columns, and every relative complement lies in an
earlier row in the same column (n <= 10); (16)'s remainder times n^5 is about -1.11..-1.13 for
n = 50, 100, 1000; (20) within 5/n^2; (57) gives Table 5's 42,467,328. 67/67 checks pass.
Separately, the eigenvalue product formulas of answer 106 reproduce Table 5's 4x4 and 5x5 grid,
4x4 cylinder and 4x4 torus counts exactly.

### Attempt 3 (~16:10-16:40Z): records

40 concept records written by `tools/build.py` from `tools/concept_data.py` (condensations
authored as data; TOML generated). The builder refuses to write unless every MSC code is in the
pinned CSV, every CCS code an rdf:about of the pinned SKOS file, every OEIS number fetched, every
Wikidata/Wikipedia facet a binding of the pinned SPARQL response, every relation target an
existing record, and every "exercise N p.P" / "answer N p.P" citation agrees with the located
structure. First run: 24 wrong exercise/answer pages, all guesses written before the structure
was consulted; corrected mechanically from `data/structure.json` and re-checked (statement pages
that were exercise or answer guesses moved with them). Answer 77's Algorithm X is on p.65
although the answer starts on p.64; set by hand.

Records: 17 algorithms (11 in the text, Z T K M X F from answers), Theorem S, 22 further concepts
(nested parentheses and encodings, Catalan and ballot numbers, forest/binary-tree correspondence,
worm walks, rotation, Tamari/Kreweras/Stanley lattices, random binary trees, decorated trees,
Raney's cycle lemma, Christmas tree pattern, Sperner's theorem, monotone Boolean functions,
oriented forests, spanning trees, series-parallel graphs, matrix tree theorem, abelian sandpiles,
prepostorder, Schroder trees). 169 content statements (theorem 32, method 25, definition 19,
formula 19, contract 14, history 13, construction 12, cost 10, data 7, limitation 5, invariant 4,
proof 4, example 3, assumption 2); 68 relations (13 to records of earlier layers: combination,
near-perfect-combination-scheme, plain-changes, gray-binary-code, restricted-growth-string,
set-partition, sideways-addition, dancing-links, revolving-door-gray-code, focus-pointers,
loopless-generation, hamiltonian-cycle-problem; none of those files edited); 183 facets (MSC2020
80, ACM CCS 32, Wikidata 29, Wikipedia 29, OEIS 13), all `provisional`.

`software/validate/validate.py`: 0 problems.

### Accuracy check (frozen rule: >= 20 seeded assertions)

`tools/accuracy_check.py` re-reads locators in the independent `-layout` text: population 323
(124 exercise heads with rating, 123 answer starts, 20 named algorithms, Theorem S, 55 equation
numbers cited by content statements). Seed 20261204, 25 of 323: **25/25 agree**. Whole population:
322 agree automatically; the other (Algorithm Z p.46) is a checker artifact, since step Z1 follows
the answer number "2." on the same layout line; confirmed on p.46. Net 323/323.

### Attempt 4 (~16:45-17:05Z): readback from the records alone

While PR #35 waited for CI, master gained the owner's journal entry
`docs/journal/2026-12-04-benes-and-operative-extraction.md`, which proposes judging condensation
by whether a reader can *use* a construction from the inventory alone (a bounded readback),
and keeping residual gaps visible. Applied here: the algorithm records whose method statements
were outlines (B, N, L, O, H) gained an "Operative form" statement giving every array, start
state and update in our own notation, B and L gained Table 2/3 example rows, W an invariant;
177 content statements now (method 30, example 5, invariant 5).

`tools/readback.py` was then written from those record statements only and checked against
facts stated in other records: B, N and L give C_n distinct objects (n = 2..8), N's codes satisfy
(8) and move one index by 1 or 2, B and L reproduce the Table 2 and Table 3 rows, N the n = 4
order; O gives A_{n+1} forests (n = 1..8); H learns 360 random monotone functions (n = 1..6)
exactly within M_{n+1} evaluations; W's exact output distribution is uniform on the C_n strings
(n = 1..6). **44/44 pass.** What the reader had to supply (printed as GUESS lines): z_0 = 0 for N
(stated as an assumption); visiting the start state first; H's row order taken as the order the
growth rule (36) emits rows (any order where each relative complement's row precedes works, and
this one does); W's vacuous re-test after '('. Residual gaps left visible (findings.tsv):
Algorithm S's step-level arc-list surgery is only described by role, and its initial tree and
bridge test live in answers 94-95, which are not condensed; Algorithm M's and F's control
mechanisms likewise.

Re-checks: build.py checks pass; validate.py 0 problems; accuracy_check.py seed 20261204
25/25 (population 324), whole population 323/324 automatically with the same Algorithm Z artifact.

### Attempt 5 (~15:52-16:05Z by the session clock): Algorithm S made operative

PR #35 merged (squash 5d4710f2) with Algorithm S listed as not operative from the records alone.
Same lease, follow-up branch `claude/pf4a-trees-operative`. Re-read steps S1-S9 and the arc
representation on page images of pp.24-25 and answers 92-96 (pp.67-68), then added six statements
to `algorithm-7-2-1-6s`: the arc representation with the (48) example, and the state, descend
(contraction), visit-and-ascend (uncontraction), delete-or-backtrack and initial-tree/bridge-test
phases, organised by role in our own words rather than step by step. 183 content statements.

Readback: `tools/readback.py` gained an Algorithm S written from those statements. On graph (48)
(built both from an edge list and from the arc table printed on p.24), K4, K5, C10, P10, the 3x3
and 4x4 grids and a multigraph with a doubled edge it visits exactly the known number of spanning
trees (8, 16, 125, 10, 1, 192, 100352, 5; brute force agrees up to 9 vertices; 100352 is Table 5's
4x4 grid count), consecutive trees share n-2 edges (revolving door), and the arc structure is
exactly restored at termination (answer 93). On the printed table of (48) the order is prt, prs,
qrs, qrt, qst, pqt, pqs, pst; the text's list pqs, pqt, pts, ptr, prs, rsq, rqt, qts illustrates
Smith's recursion from the near tree {p,q} ("might be"), not Algorithm S's run from a depth-first
tree, so the two are not expected to agree. 61/61 checks; reader guesses now 7 (arc numbering and
list order for S, the outline-level DFS of answer 94, set comparison of trees). The reader read the
pages again while writing the statements, so this is not an independent readback.

Re-checks: build.py checks pass (only algorithm-7-2-1-6s.toml changed); validate.py 0 problems;
accuracy_check.py seed 20261204 25/25.
