# fascicle-inventory--exercise-content-7-2-2: what the 7.2.2 exercises establish

Question (as claimed): what mathematics do pre-fascicle 5b's 79 exercises on Section 7.2.2
(backtrack programming) and their answers establish, and how do they connect the section's
concepts? Under the current schema: exercise-located `content` items and evidenced relations on
the 7.2.2 concept records, the unit's `uses` list, and a per-exercise semantic reading table here
(`exercises.tsv`) for the exercise-semantics schema (`ontology-design--exercise-semantics`, a
peer's live investigation on pf3b 7.2.1.4) to absorb. This investigation does not change the
schema or the exercise sidecar; it is the complementary content/linking side.

Owner preference followed: docs/journal/2026-12-04-semantic-deepening/README.md (pref swarm 2).

## Frozen rule (written before reading, 2026-12-04 ~15:35Z)

**Range.** pf5b exercises 1-79 (pp.27-35) and their answers (pp.36-53), from
`sources/registry.tsv:fasc5b.ps.gz` only (sha256 0e8695be...63ffb, re-checked on fetch).
Rendering: `gs -sDEVICE=pdfwrite` then `pdftotext -layout`, the path used and checked by
research/inventory/prefascicles-5-7.

**Completeness.** Every one of the 79 exercises gets one row in `exercises.tsv`: a task type
(closed list below), the existing concept ids it concerns (or none), and a one-sentence
own-words description of the mathematical question or result; `unknown` where the rendering
does not let me tell. No row may be skipped. A row's concept links are `observed` when the
exercise or its answer names or plainly works on that concept, `provisional` when it is my
classification judgement.

Task types: `prove`, `derive` (a formula, bound or identity), `compute` (a number, count or
table, typically by program), `design` (an algorithm, data structure or program change),
`analyse` (cost or behaviour), `construct` (an object or encoding), `explain`, `experiment`,
`open` (research problem stated as such). Comma-separated when an exercise has several parts.

**Promotion to records.** A result goes into a concept record's `content` only when it is a
definite mathematical fact, construction, count or cost stated in the exercise/answer that
the concept's reader needs, with `at` the exercise page and the evidence naming exercise and
answer page. Counts and formulas may be stated exactly; no exercise or answer prose is
transcribed. New relations only between existing concepts (or to new records only where the
claim declares the path; none planned). Exercise-only items Knuth names (Algorithms O and R in
the answers) are recorded only in the table unless already concept records.

**Accuracy check before integration.** At least 15 seeded-random rows of `exercises.tsv` and
every promoted content item numbering 10 or fewer (else a seeded sample of 10) re-read
against a rendered page image (`gs -sDEVICE=png16m`) rather than the text extraction, agreement
recorded here.

**Budget.** One working session, about 3 hours wall clock; network only for Knuth's site and
the pinned sources. Stop on exhaustion with an exact continuation.

## Attempts

### Attempt 1 (2026-12-04, ~15:35-16:40Z): read, table, promote, check

Source fetched to `sources/cache/` and digest re-checked (sha256 0e8695be...63ffb, matches the
pin); `gs -sDEVICE=pdfwrite` then `pdftotext -layout`; PDF page = book page + 5. Read every
exercise (pp.27-35) and every answer (pp.36-53).

Results:
- `exercises.tsv`: 79/79 rows. Task types: compute 21, prove 20, design 20, construct 13,
  derive 10, explain 9, experiment 3, open 3 (a row may carry several). 73 rows link at
  least one concept as observed; 6 only provisionally (exercises 40, 63, 64, 72, 77, 78), mostly
  where the subject has no record yet (see `targets`: Instant Insanity, self-referential
  questionnaires, sequential set representations, connected-subset generation, Algorithm O).
  Every linked id resolves to an existing record.
- 41 content items promoted into 9 concept records (n-queens-problem 8, backtrack-cost-estimation
  10, word-rectangle 6, backtracking 6, commafree-code 5, langford-pairs 3, backtrack-tree 1,
  reversible-memory-stack 1, dynamic-variable-ordering 1), each at its exercise page with the
  answer page in evidence; 4 new relations (commafree-code reduces-to satisfiability-problem;
  backtrack-cost-estimation applied-to n-queens-problem and requires theorem-7-2-2e;
  backtracking applied-to polyomino).
- `inventory/units/pf5b/7.2.2.toml`: `defines` now lists the 14 concept records whose
  `defined_in` names the unit or its items (was 1); `uses` lists 12 records relied on (was empty).
- Not promoted (outside the owned records): exercise results about Algorithms 7.2.2B/C/E/L/W and
  Theorem 7.2.2E themselves (exercises 5, 10, 17-21, 44-45, 51-57) are attached to the
  technique/problem records instead or left in the table. The algorithm records are a natural
  next take.

Accuracy check (frozen rule: 15 seeded rows plus 10 seeded promoted items, against rendered page
images, not the text extraction). Seed 20261204. Rows 2, 3, 10, 11, 13, 23, 27, 43, 46, 48, 63,
68, 70, 74, 75: page, answer page and description agree on images of pp.27, 28, 30, 31, 32, 34,
36-39, 41-44, 47-52 (15/15). Items (exercise numbers) 28, 21, 1, 22, 50, 11, 16, 17, 5, 27: 10/10
agree after one correction made during the check: item 50 said "tree level l", while the answer
says level l+1 (depth l); the text now says depth l (Knuth's level l+1). Also corrected before
the check from re-reading answers 9, 13, 14 and 76: four wordings that went beyond what the
answers state (residue classes in answer 13, the colour-count cases of exercise 9, the
interleaving in answer 14, and "fixed polyomino" in answer 76, which counts n-omino placements in
the n x n grid).

Observation for errata/second readers: answer 22 says loose Langford pairs have no solutions when
n mod 4 = 3 by parity, and also that n = 15 (which is 3 mod 4) was proved impossible by a
397-million-node search. Both are recorded as stated; whether the search was confirmation or the
residue is misprinted is not settled by this draft (the 4B text is not a free source).

Budget: about 65 minutes of the 3 hours. Stop: done for the stated range.
