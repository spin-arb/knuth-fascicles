# exercise-semantics: investigation log (append-only)

Claim: `ontology-design--exercise-semantics` (across fascicle-inventory), acquired 2026-12-04T15:30Z
by claude-code; mechanisms `schema:exercise-semantics`, `semantics:pf3b:7.2.1.4`; paths
`inventory/README.md`, `inventory/units/pf3b/7.2.1.4.exercise-semantics.tsv`. Checkpoint branch
`claude/exercise-semantics`. Owner preference followed: docs/journal/2026-12-04-semantic-deepening
(semantic inventorying of already-located exercises, linked to concepts).

## Question

Can an exercise be recorded semantically (what problem it poses, what its answer establishes, and
which concepts, techniques and results it concerns, with evidenced typed links) by a minimal
schema addition that leaves every existing record valid, and does that form survive complete
application to every exercise of one located section?

## Evidence from actual records motivating it

- 23 `*.exercises.tsv` sidecars locate 2,929 exercises (page, rating, answer page) and say nothing
  about what any exercise is about.
- 22 concept records reach exercises only through `occurs_in` locators or a relation's evidence
  string (e.g. `pf8a:7.2.2.4:ex-210` inside `knights-tour`'s evidence), so "which exercises treat
  majorization?" or "what does exercise 24 prove?" is unanswerable from the inventory.
- ontology-design's own question list names "when an exercise is a concept of its own" as open.

## Frozen rule (2026-12-04T15:36Z, before writing any row)

- **Range:** every exercise of pf3b 7.2.1.4 (72, as located in
  `inventory/units/pf3b/7.2.1.4.exercises.tsv`), one row each; none skipped.
- **Sources allowed:** fasc3b.ps.gz as pinned (digest re-checked 2026-12-04: 27406c17...),
  rendered with Ghostscript to the gitignored cache and read with
  research/inventory/v1f1-mmix-draft/tools/pagetext.py; the exercise text (pp.17-25), the answers
  (pp.51-65) and the section body for equation numbers; err4f3.textxt (vendored) heads for the
  errata that later touched each exercise or answer. Nothing else; no secondary sources.
- **Form:** a sidecar `<section>.exercise-semantics.tsv` beside the located table, so located rows
  stay untouched and the semantic layer carries its own standing. Columns and vocabularies frozen
  as written into inventory/README.md in this contribution (task vocabulary; link relations
  concerns / uses / establishes / extends / refers; targets = concept id, `term:<kebab>` for a
  named notion with no concept record yet, an item locator, or a printed cross-reference).
- **Wording rule:** problem and result in our own words with formulas and values stated as facts;
  no exercise or answer transcribed; where extraction lost signs or symbols and the page image was
  not checked, state the result qualitatively rather than risk a wrong formula.
- **Standing rule:** a row is `observed` when its problem, result and unprefixed links are read in
  the pinned draft at the cited pages; a link prefixed `~` is a reading judgement (provisional).
  `result = unknown` where the draft prints no answer.
- **Completeness:** 72 rows, every item matching the located table; every concept-id target exists
  in inventory/concepts/; every locator target is a unit item of pf3b 7.2.1.4.
- **Accuracy check:** >= 10 assertions checked on rendered page images.
- **Budget:** about 2 hours.

## Attempts

### Attempt 1 (15:36Z)
Read all 72 exercises (pp.17-25) and every printed answer (pp.51-65) from the rendered draft;
wrote one row per exercise in tools/rows_pf3b_7214.py; tools/build.py merges them with the located
table, attaches err4f3 heads by printed exercise/answer number (exercise pages 53-61, answer pages
110-124; "answer 73 (formerly 72)" mapped to 72; heads without a number, the 4f3.124 "new answer"
and "lines 12--13", and 4f3.53 "bottom line" left unattached), and checks the frozen
vocabularies and every link target. First build failed on `:eq-65`: equations (64)-(65) are on
p.17 above the exercises; the checked range was widened to (0)-(65). Second build: 72 rows, 0
problems; validate.py 0 problems.

### Two draft answers found wrong by independent check, both confirmed by Knuth's errata
- Answer 53: the conjugate of 32 13 12 8 7 6 5 5 1^12 has four 8s and sums to 100; the draft
  prints three (sum 92). Page image p.59 confirms the draft's text; err4f3.textxt:161 (07.02.07)
  makes exactly this correction. The row states the correct partition and cites the erratum.
- Answer 11: the draft's product over all k >= 1 does not give the stated coefficients (computed
  here: 81 ways for 10, not 3); restricting k to powers of 10 gives 3, 7 (and 2, 4 for 9, 99),
  matching the claim; err4f3.textxt:141 (08.09.22) corrects the product to powers of 10.
These two are the only rows whose `errata` correspondence is checked in content; the other 54
attached ids rest on number matching through the page alignment.

### Accuracy check on rendered page images (frozen rule: >= 10)
p.59: answer 52's partition 14 11 9 6 4 3 2 1^15; answer 53's two partitions; answer 54(f)'s
counterexample (17 16 5 4 3 2) join (17 9 8 7 6) = (17 16 5 5 4) (4). p.52: answer 11's 4563 and 7
and the k >= 1 product (3). p.57: answer 35's mode -0.194, median 0.092, mean (gamma - ln C)/C ~
0.256, variance zeta(2)/C^2 = 1 (4). Formula checks by computation: answer 31's |n over 4|
nearest-integer formula for n = 4..7; answer 44's 2p(n) - p(n+1) for n = 3, 4 and the three-equal
formula for n = 3, 4 (signs lost in extraction, recovered and confirmed). 11 of 11 image
assertions agree; computed checks agree.

### What the form shows
- Every exercise fitted the ten-column form; no row needed a free-text escape. `task` needed all
  ten values (open: 51, 62, 63, 71; estimate: 25, 26, 33, 34, 45, 49).
- 49 distinct `term:` targets: notions the exercises turn on with no concept record. Most cited:
  majorization (6 exercises plus Fig. 32), generating-function (5), z-nomial-theorem,
  distinct-part-partition (3 each). The sidecars thereby rank missing concepts by use.
- Exercises carry most of the section's mathematics beyond the algorithms: majorization, the
  Gale-Ryser and Muirhead theorems, Ramanujan's congruences, Sylvester's and Franklin's
  bijections, Bulgarian solitaire and perfect partitions appear only there.
- 35 of 72 exercises (56 links) were later changed by err4f3 entries; the column makes those
  reachable from the exercise.

### Composition: majorization (claim fascicle-inventory--concept-majorization)
Created inventory/concepts/majorization.toml from exercises 54-58, 63, Fig. 32 and answers
(12 located content entries; Wikidata Q5290288 'dominance order' exactMatch and Q1994695
'majorization' broadMatch, with enwiki sitelinks, pinned in
research/inventory/concept-majorization/data/; MSC 05A17, 06A07 broadMatch provisional). The six
exercise rows now link `majorization` instead of `term:majorization`.

### Outcome
Schema: `<section>.exercise-semantics.tsv` written into inventory/README.md (optional; all existing
records valid unchanged). Records: 72 rows for pf3b 7.2.1.4; 1 concept record. Budget used: about
1 h 15 min.

### Not done (next)
- software/validate/validate.py does not yet read `*.exercise-semantics.tsv` (it is owned by the
  inventory-validator claim, PR #26 open); tools/build.py --check holds the rules meanwhile.
- The same form applied to pf3b 7.2.1.5 (82 exercises), pf3a 7.2.1.3 (110), and the other 20
  located sidecars; concept records for the next most-cited terms.
