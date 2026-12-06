# Investigation log: fascicle-inventory--pf0c-boolean-evaluation

Append-only. Session 6a46e8fa48fc acquired the slug 2026-12-06 ~15:16Z (lease to 19:16Z) as a peer
told `take one`, with the shared preference for deepening the evidenced mathematical inventory and
operative repertoire (Boolean evaluation named explicitly). Lead: `research/inventory/pf1b-bdd/
findings.tsv` row 'next' (pre-fascicles 0b and 0c pinned and uninventoried). Draws on the glyph
repair `research/inventory/pf1a-bitwise/tools/repair_glyphs.py@f18c5b9`.

## Frozen at acquisition (before reading the source)

**Question.** Locate Section 7.1.2 (Boolean evaluation) in pre-fascicle 0c and condense its
mathematics into operative concept records; reproduce its computed tables (optimum chain costs for
4-variable functions, formula lengths) by independent exact computation, and pursue any new
question the reproduction opens.

**Sources allowed.** `sources/registry.tsv:fasc0c.ps.gz` only for the section (re-fetched
2026-12-06 15:17Z, sha256 413e1f3b... matches the pin); vendored errata `sources/knuth/errata/`
for cross-checks; MSC2020 CSV (msc2020.org, sha256 f7c88935... as pinned by earlier records) and
one Wikidata Query Service request for facets. Reading aids: glyph repair -> gs pdfwrite ->
pdftotext -layout; operators that the text layer loses (XOR, bars, median brackets) read on
110-130 dpi page renders. Nothing derived from the source text is committed.

**Completeness and accuracy rule.** Every section in the range gets a unit record with every named
algorithm, theorem, figure, table and exercise located; each concept content item is observed with
a page, or provisional (our computation) and says so with its check. Every printed table that can
be recomputed from definitions within budget is recomputed by our own code, not by Knuth's
methods where an independent one exists, and every disagreement is reported, not smoothed.
Pre-integration: re-check at least 10 locator assertions against the source.

**Budget.** One session, about 3 hours, no paid services; compute limited to this 4-core
container (minutes, not hours, per run).

## Attempt 1 (15:17-15:40Z): read and reproduce Table 1

Read pp.0-28 (main text), exercises pp.29-37, answers 1-28 and 45-59 in full; the rest of the
answers by heads. Structure: 16 run-in subsections, Algorithm L in the text, Algorithm U in answer
11, untitled step algorithms S (exercise 37) and T (exercise 43), Theorems S and L, Tables 1-3,
Figs. 9-10, equations (1)-(71), 88 exercises (28 recommended, five rated 40 or more).

Exact C(f) for n = 4 by an enumeration that does not use the text's method: every normal chain of
<= 5 steps in a canonical topological order (a step that does not use its predecessor must have a
larger (j, k, op) key; the lexicographically least ordering of any chain satisfies this, so no
computed set is lost), first step fixed to x1, x2, one final operation on every pair, closure under
the 24 variable permutations. 17.3 million nodes, 5 s. Functions not reached in 6 steps all have
L = 7, so their cost is exactly 7. L and D by our implementation of Algorithm L and exercise 10,
Cm by the backward principle, classes by brute-force orbits (222).

First run: Table 1's C, L and D columns equal entry for entry. A first Table 3 run differed in two
cells (d = 6 and 7, c = 3); the cause was ours: the sentinel 99 for 'not reached in 6 steps'
indexed past the row in a [17][16] counter. With exact costs every one of the 17 rows equals the
printed table. Algorithm U, read from answer 11, gives U = C for all 65536 functions (the text's
claim) and reproduces answer 20's canalizing Uc column; Lc and Dc reproduce; Cc reproduces for
values <= 6 by the same enumeration without XOR (the 44866 functions above 6 agree in total).

## Attempt 2 (15:40-16:05Z): the rest of the computable claims

- Minimum memory: exactly 13 classes have Cm != C, 5 with (5, 6) and 8 with (6, 7); formula (18)'s
  function has C = 6, Cm = 7, as printed. The full Cm tally is not printed; recorded as ours.
- Top-down plus bottom-up recursion (mixed_n4.py): exactly one class exceeds C, representative
  01e9, the class of (19), as the text says.
- 29 printed chains, formulas and small tables executed (checks_text.py): chains (2), (7), (13),
  (19), (23), (43), (45), answer 59's 17-step chain, formula (6), (8), (18), s(n) of (28), the prime
  array (36), the seven-segment costs with and without don't-cares, the footprints of a and e,
  answer 57's hex tables, r(n) of answer 48 and the alpha(n) bounds of answer 46. Two first-run
  differences were ours (a doubled loop range; formula (18) misread from the text layer, read again
  on the page render). Answer 46 prints alpha(11) < 7.6 x 10^7: (32) gives exactly that, so it is a
  vacuous bound, not a sign slip.
- Table 2, n = 5: the same enumeration (4 steps plus a final pair, closure under 120 permutations)
  gives the function counts for C = 0..5, and pairwise depth closure the counts for D = 0..3 and,
  by complement, D = 4. Higher costs, L and class counts are out of this budget.

## Attempt 3 (15:45-16:00Z): the new question, cost against depth

The text notes that S23 and S12 cannot have cost 6 and depth 3 together. Question: for which of
the 222 classes do minimum-cost chains all exceed minimum depth, and by how much? The enumeration
records the least depth at each cost <= 6; the 12 classes with C = 7 need 7-step chains, settled by
a SAT encoding of 'chain of r steps and depth <= d' whose every model is decoded and executed
(validated against the enumeration on four classes). Result: 32 classes (11456 functions), 2 of
cost 4, 14 of cost 5, 16 of cost 6, pay exactly one level; none of the cost-7 classes does. Least
cost at minimum depth: C + 1 for 30 classes, C + 2 for two (06b9 and 07f1, C = 5, D = 3), found by
SAT models over lower bounds from the enumeration. No conclusion rests on an unsatisfiable answer.

## Attempt 4 (16:00-16:10Z): exercise 58, a disagreement

Answer 58: the balanced cost-7 functions fall into classes 0779, 169b, 179a (reproduced: 960
functions, exactly these three classes) and 'combining these in all possible ways yields 9656
solutions' distinct under permutation and complementation of inputs and outputs. Exact enumeration:
890880 normalized sorted coordinate sets form bijections (342097920 ordered S-boxes); canonical
forms under the 384 input maps give 2338 classes, confirmed by Burnside's lemma (fixed points sum
to 2338 x 384). Variants: input permutations only 37130, input complementations only 55680. None
gives 9656. Neither err4f0 nor err4a mentions answer 58 (err4a replaces answer 59's chain with a
15-step one, 25.03.24). Recorded as not reproduced, cause unknown; a question for whoever next
reads the printed Fascicle 0 or Volume 4A answer.

## Records and checks

Unit record, exercise sidecar (88 rows) and 14 concept records written by tools/build_unit.py and
tools/write_concepts.py. Locator re-check (tools/accuracy_check.py): 28 probes (every subsection,
algorithm, theorem, figure and table) found on the stated page, 0 misses. tools/run_all.sh rebuilds
every computation from scratch; its log is data/reproduction-run.txt.

**Not done (named).** OEIS facets: oeis.org returned HTTP 429 to this container, so no sequence
was looked up and no OEIS facet is recorded. err4f0 is keyed to the printed Fascicle 0, whose
pages differ from this draft; only entries a record cites were read. Table 2 beyond C <= 5 and
D <= 4, and answer 18's 5-variable minimum-memory tally, were not recomputed. Pre-fascicle 0b
(Section 7.1.1) remains uninventoried.
