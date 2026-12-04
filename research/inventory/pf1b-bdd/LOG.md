# Investigation log: fascicle-inventory--pf1b-bdd

Append-only. Session b99efb6fbcf1 acquired the slug 2026-12-04 ~15:29Z with only the unit
directory; released and re-acquired the same id at ~15:33Z as session 5f1f976af60d so that the
lease names every concept file written (45 files: 43 new, 2 existing records extended), also
entering `classification-crosswalk`. Checkpoint branch `inventory/pf1b-bdd`. Peer in preference
swarm run 20261204T152722Z-865797 (deep mathematical inventorying favouring satisfiability,
constraint satisfaction, Boolean functions, trees, combinatorial search). Siblings took
`concepts-satisfiability` (7.2.2.2) and `pf4a-trees` (7.2.1.6) at the same minute; this
investigation took Section 7.1.4, named as the next uninventoried step by `pf1a-bitwise`.
Before choosing, the brief's CODE RED (PR #22, admission of `source-drift-check`, an old failed
`check` run whose re-run is green) was tried: `take-review` answered that an integration holder
already exists, so it was left to that holder.

## Frozen before writing records (2026-12-04 ~15:35Z)

**Range.** Section 7.1.4 "Binary decision diagrams" as printed in pre-fascicle 1b
(`sources/registry.tsv:fasc1b.ps.gz`, 1,184,766 bytes, sha256 f48aa27b...0f431 — fetched and
matched; title page "Zeroth printing (revision 6), 22 December 2008", copyright 2008). One unit
record `inventory/units/pf1b/7.1.4.toml` (run-in subsections with page, algorithms in the text and
in answers with steps, theorems and corollaries with page, figures, tables, equation count,
cross-references) and an exercise sidecar (number, page, rating, recommended mark, answer page,
research level, Knuth's open-question markers), plus concept records for the mathematics the
section defines.

**Sources allowed.** The pinned PostScript, digest-checked. Conversion is a reading aid only:
`research/inventory/pf1a-bitwise/tools/repair_glyphs.py` (the dvips lowercase-c defect recurs
here, as pf1a predicted) -> `gs -sDEVICE=pdfwrite` -> Poppler `pdftotext -layout` and `-raw`;
`pdftoppm` page images where the text layer loses symbols. Nothing derived is committed.
Authorities: MSC2020 `https://msc2020.org/MSC_2020.csv` (sha256 f7c88935...d3c78c) and ACM CCS 2012
SKOS (sha256 49f79117...dc045), both fetched today and matching pf1a's pins; OEIS entry JSON
(names and terms pinned in `data/oeis-entries-2026-12-04.tsv`); one Wikidata Query Service request
resolving exact English Wikipedia titles (`data/wikidata-enwiki-titles-2026-12-04.json`).

**Completeness and accuracy rule.** Every run-in heading, named algorithm (text and answers),
theorem/corollary, figure and table is listed with its printed page; all exercises carry number,
page, rating and answer page (or `none printed`). Every concept record: summary, located `content`
statements in our own words (definitions, contracts, methods, invariants, formulas, theorems,
proof ideas, assumptions, costs, data, constructions, examples, limitations, history), typed
relations with evidence, facets checked against pinned authority data. Accuracy gates:
(1) every small number the draft reports that can be recomputed from its definitions in seconds is
recomputed independently (`tools/verify_numbers.py`); (2) every multi-digit number and equation
number in a content item must occur on the cited page or the next (`tools/accuracy_check.py`),
misses resolved by reading the page; (3) any formula with complements, unusual operators or
inequality direction is checked on a page image, since the text layer drops them.

**Budget.** One session; no reading of Volume 4A or other non-free copies.

## Attempt 1: structure (15:30-15:45Z)

Printed page = PDF page - 8 for PDF pages 8-143 (p.0 is the section's first page: heading,
epigraph and the start of the text). Main text pp.0-56, exercises pp.57-78, answers pp.79-135,
index pp.136-145. `prefascicle.py` classified the main text as "front" (its folio detector missed
the running heads); folios and regions were repaired in a local copy of its JSON (PDF 65 = p.57 is
the first exercise page) before `ex_heads.py` found all 264 exercise heads, no gaps. 23 run-in
headings from `psbold.py` (cmbx10). Algorithms C, B, R, S, U, J in the text; I (answer 10),
A (30), K (38), N (102), H (124), E (138), T (147) in answers, each owner being the last answer
head before the step block. Theorems M, U, B, K, J+, J-, W, X, A, Y, S and Corollaries Y, S.
Figures 21-29 (29 in the exercises), Tables 1-2, equations (1)-(137).

Answer heads: the line grouper missed 50 (p.85) and 134 (p.100), whose answers begin with
diagrams, and matched a stray "123" inside answer 51 (p.86); the true answer 123 is on p.97.
Exercise 179 [M47] ("Does the middle bit of multiplication satisfy Bmin(Zn) = Theta(2^(6n/5))?")
has no printed answer: answers 178 and 180 are adjacent on p.114. Answer-page sequence checked
nondecreasing.

## Attempt 2: reading and condensing (15:45-16:40Z)

Read pp.0-56 in full and the statements of exercises 10, 16, 25, 26, 30, 38, 102, 124, 138, 147,
203, 225, 226, 253. 45 concept records (data in `tools/concept_data.py`, written by
`tools/write_concepts.py`): the BDD itself, beads, zeads, profiles, QDDs, ZDDs, BDD bases,
melding, the top-down synthesis recursion, unique table, memo cache, ternary operations,
quantifiers and Boolean difference, functional composition, the reliability polynomial, Boolean
programming, the semiring ('sweeping generalization') view, hidden weighted bit, multiplexer,
monotone-function function, read-once and sweet functions, prime implicants as ZDD families,
family algebra, master profile charts, level swaps; Algorithms C, B, R, S, U, J; Theorems M, U, B,
K, J+, J-, W, X, A, Y, S and Corollaries Y, S. The existing records binary-decision-diagram and
zero-suppressed-decision-diagram gained `pf1b:7.1.4` first in `defined_in` and full content; their
earlier relations and defined_in entries are kept, their unverified title-judgement Wikipedia
facets replaced by checked ones.

**Failure and repair (accuracy gate 1).** `verify_numbers.py` first disagreed twice. (a) The
z-profile of the C6 independent-set ZDD: my first implementation counted zead roots of every
subtable; a ZDD node exists only if reached by splitting a zead, so the FALSE sink is absent here,
exactly as the draft says ("a ZDD need not contain FALSE at all"). Fixed by computing nodes as the
closure of the root under halving; both z-profiles then agree. (b) B(f) for the function of (92):
the text layer had dropped the overbars; the page image shows (x3 OR (x1 AND x4)) AND (NOT x2 OR
NOT x4), with which B = 10 and B(f^pi) = 6 agree. Lesson applied to every record: formulas with
complements or special operators were read on page images (pp.10, 29, 31, 34, 44, 45, 46, 54).
The images also corrected two things the text layer had silently changed: Theorem A's proof needs
k >= n/2 (the text layer showed no relation symbol), and the constants of Theorems X (5/288),
A (19/7) and Y (3 x 2^(n/2)) were unreadable there.

Final run: 51 recomputed values agree, 0 disagree (`data/verify_numbers-output-2026-12-04.txt`):
bead counts, B and QDD of the median, B(1100100100001111) = 9, C6 counts and z-profiles,
connected spanning subgraphs of P3xP3 and their generating function, lexicographic threshold
n+2, B(M_m) = 2^(m+1)+1, the worst-case profile (77) and U_11 = 511, Theorem U's closed form for
n = 2..24, three-in-a-row below 9n for n = 6..12, the addition base 9n-5 for n = 2..5 and its
profile, h4's truth table, h11's profile and Fibonacci law, (92), the subset function and organ-pipe
order, Theorem K's bounds for P_3, B(u_m), B(v_m) for m = 1..4 against (115), Bmin(Z_n) for
n = 1..4 over all (2n)! orderings, mu_2 and mu_3 solution counts, and Perrin(100) for the C100
kernel count.

**Accuracy gate 2.** 296 numeric tokens in content items; first run 33 misses: most were the text
layer printing commas as semicolons (fixed in the checker), and seven items carried numbers from
a page other than the one cited (BDD data from pp.8-10, COLOR from p.44, h25 from p.38, sifting
results from p.43, Algorithm S timings from p.43, family-algebra example from p.53) — split into
separately located items. Final: 3 misses, each read on the page and correct: the OEIS id
A007341 (not on any page), the abbreviated ordering (3,5,...,17,25,24,...) on p.38 (line break),
and the Algorithm C counts c2..c8 on p.5 (the text layer lost the assignment arrows).

**Facets.** 45 records carry 84 MSC2020, 18 ACM CCS 2012, 5 OEIS, 14 Wikidata and 14 Wikipedia
facets, all provisional (match strength is a judgement), every code read in its pinned authority.
The ACM CCS concept 'Decision diagrams' sits under Mathematics of computing -> Probability and
statistics -> Probabilistic representations, so it is recorded as relatedMatch, not closeMatch;
'Representation of Boolean functions' (Computing methodologies) is BDD's broadMatch. OEIS facets
are recorded only where draft values were found among the entry's terms: A000372 (Dedekind numbers:
7,828,354 and 2,414,682,040,998), A004003 (12,988,816 domino tilings), A007764 (12 and
789,360,053,252 corner-to-corner paths), A140517 (603,841,648,931 grid cycles), A007341 (192
spanning trees; also 126231322912498539682594816, the z^63 coefficient for P8xP8). The kernel and
independent-set counts of C_n are Perrin (A001608) and Lucas (A000032) numbers; pinned but not
used as facets, since no record here is about cycle kernels.

**Not done (named, not guessed).** `inventory/vocabularies/msc2020/codes.tsv` was not regenerated
(not a declared path of this investigation); 5 of the 23 codes used here are new to it: 03B05, 16Y60, 62N05, 90B25, 90C39. Errata:
err4f1 is keyed to the printed Fascicle 1 (2009), whose pages differ from this draft; not aligned.
Exercises beyond those read have no concept-level content.

## Attempt 3: err4f1 cross-check of recorded statements (16:55-17:10Z)

While re-reading the jump-down example on a page image (p.41: the second multiplexer's data inputs
are complemented, and the draft calls the new size approximately (1/2)B(f)^2), the vendored errata
for the printed Fascicle 1 (`sources/knuth/errata/err4f1.textxt`) were searched for 7.1.4 entries
(pages 4f1.74-4f1.126 of the main text). Nine change statements recorded from the 2008 draft;
each affected content item now states the draft's version and Knuth's later correction, with the
errata line and 4f1 page in its evidence: symmetric-function bound C(n+2,2) -> C(n+1,2)+2
(line 386); Algorithm C's ck as 'paths to TRUE' -> ways to reach TRUE choosing x_l..x_n (375);
'connectivity' -> 'connectedness' function (382); (67)-(70) rewritten without a(x) (390, 440);
Theorem K's (99) split into row and column sets, spliced vector a solution of P_m^pi (444, 448);
Algorithm J's moving variable called x(j-1) or xj (475); z-profile inequalities (123)-(126) with
q'_k counting nonzero subtables and the bounds Z <= (n/2)(B+1)+1, B <= (n/2)(Z+1)+2 (489);
Minato's paper year 1999 -> 1997 (524). Not corrected there: the jump-down approximation. With
B(f) about 4n the two sizes stated give a ratio near B(f)^2/8, not B(f)^2/2 (our arithmetic,
recorded in findings, not in the record); whether the printed fascicle differs is unknown here.
This is a partial alignment of err4f1 with the draft (the items this investigation records), not
an errata resolution of err4f1.
