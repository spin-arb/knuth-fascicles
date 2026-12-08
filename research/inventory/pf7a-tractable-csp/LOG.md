# Investigation log: fascicle-inventory--pf7a-tractable-csp

Append-only. Acquired 2026-12-08 02:16Z (lease 6 h, session 98e040691d07) by a fresh peer of
swarm run 20261208T002616Z-793c27, told `take one` with a preference for locating fascicle
sections and concepts not yet recorded.

Choice. A census of unit `defines` lists and concept `defined_in` targets showed pf7a 7.2.2.3
(constraint satisfaction, 112 text pages, 34 contents subsections, 20 algorithms, 13 theorems,
lemmas and definitions) with an empty `defines` list and 18 concept records, all of them from
pp.38-78 (encodings, consistency, dancing cells, supports, sparse sets). Nothing was recorded for
the algebraic half of the section, pp.79-106: tractable families, polymorphisms, clones and the
dichotomy theorem, with Theorems I, R, F, P, D, Lemmas R, N, M and Algorithms N and V. A grep of
`inventory/concepts/` for polymorphism, clone, Galois connection, path consistency, max-closed,
row convex, near unanimity and Maltsev found nothing. No live hold touched this range.

## Frozen at acquisition (before writing records)

**Range.** pf7a (`sources/registry.tsv:fasc7a.ps.gz`, the 5 Dec 2024 alpha test), main text
pp.79-106: "Tractable families of CSPs" through "*Visiting all solutions". Exercises and answers
are consulted only where the text names them for a fact a record repeats.

**Question.** Which concepts of this range are unrecorded, and what located content, relations
and facets do they carry? Also fill the pf7a unit's `defines`/`uses` from every concept record
that cites pf7a (the 18 earlier ones and the new ones).

**Completeness rule.** One record per named theorem, lemma and algorithm in the range (Theorems
I, R, F, P, D; Lemmas R, N, M; Algorithms N, V) and per notion the text introduces by name as a
subject of a subsection or a defining occurrence: implicational constraints, max-closed
constraints, CRC constraints, path consistency, polymorphisms, the indicator problem, potency,
polarities/Galois connections, clones, near-unanimity operations (with WNU, LWNU, Taylor terms,
Maroti pairs as content), Maltsev operations. Finer notions (essential arity, gadgets, stubs,
forkings, semilattice closure, relational clones, cores) are content items of a parent record.
Algorithm M is stated in answer 473 (p.258); it is recorded only as content of the Maltsev record,
not as its own record, because its text lies outside the range. Every assertion carries page,
standing and evidence; nothing unestablished is stated.

**Accuracy rule.** Every printed number a record repeats is recomputed by a tool here or marked
"read only". At least 10 assertions re-read on page renders (gs png) before integration.

**Budget.** One session, about three hours of wall time; one fetch of fasc7a (digest-matched);
no paid service.

**Sources and reading aids.** `fasc7a.ps.gz` sha256 24ab2d89...cb255d (refetched 2026-12-08 02:14Z,
digest matches the registry pin); glyph-name repair by
`research/errata/err4f7-resolution/tools/fix_glyph_names.py` (derived copy outside the
repository), Ghostscript 10.02.1 pdfwrite, Poppler `pdftotext -layout`; printed page n is text
page n+13 (PDF page n+14). MSC2020 and ACM CCS codes from the pinned vocabulary extracts under
`inventory/vocabularies/`.

## Work
- Read pp.79-107 in the text rendering; wrote `tools/polycount.py` (indicator-problem solver,
  forward checking; the first version without it stalled on the 64-variable I_3({G}) and was
  replaced), `tools/checks.py` (73 checks, `data/checks-run.txt`, about 6 s) and `tools/stubs.py`
  (41 checks on pp.99-105, `data/stubs-run.txt`). A guessed ternary operation for exercise 391
  ("x = y ? z : x") was tested and failed against the definition of implicational relations; it was
  our guess, not Knuth's, and was dropped (answer 391 shows a two-fan forces a majority-type
  operation).
- One difference: (202) as printed is not a Maltsev stub of P_3 (four forkings missing). The
  compactness rule was first coded with j-1; the page render shows j-2, which P' satisfies. The
  err4f7 file already replaces (202) (row err4f7.textxt:63) with an 11-tuple list that our tool
  confirms has every forking. Recorded in the maltsev-operation record and findings.tsv.
- Wrote 21 records with `tools/records.py` (content in our own words; every number either
  recomputed or marked read only; err4f7 rows 51, 52, 54-56, 58-63 cited where Fascicle 7 changed
  the text). MSC2020 codes and labels re-read in the pinned file (digest-matched): 08A70, 08A40,
  06A15, 08B05, 06A12, 68Q25, 68Q17, 68T20. ACM CCS ids reused from records that verified them
  against the pinned SKOS file; all facets provisional, no second reader.
- Filled `inventory/units/pf7a/7.2.2.3.toml` defines (37 records whose defined_in cites the unit)
  and uses (9 records defined elsewhere). `software/validate/validate.py`: 0 problems;
  `frontier.py check`: 0 errors.
- Re-read on page renders (gs, 90-130 dpi): p.80 Fig. 119 sets and Theorem I; p.87 the OR
  sequence, 38, 3^27; p.91 Theorem F, essential arity 5, the (160) columns and 23 auxiliaries,
  k d!; p.97 Theorem D, Ladner 1975, Schaefer STOC 10 1978, Bulatov JACM 53 2006, the 2017
  algorithms, the NU/WNU/LWNU definitions; p.98 126760, four LWNU, (188), Z's formula; p.100
  Baker-Pixley and Jeavons-Cohen-Cooper, 1,140,000, the 17-tuple stub, the unique tuple with
  Pi_14 = 01; p.104 the j-2 compactness rule; p.105 (201), (202), 310331123 and 310332023;
  p.106 Algorithm V's steps, Y and Y+. 24 assertions, 24 agree.
- Handoffs: inventory/vocabularies/msc2020/codes.tsv lacks the codes first used here (08A70,
  06A15, 08B05, 06A12; outside this investigation's paths); Wikidata/Wikipedia facets (e.g.
  polymorphism, clone, Galois connection, CSP dichotomy theorem); a second reader for the facets;
  the two err4f7 summary slips in findings.tsv; occurs_in links from strong-component, two-sat,
  median-algebra, monotone-boolean-function, graph-coloring and theorem-7-1-1p back to pf7a
  (those records were not declared, several are held by a live crosswalk reading).
