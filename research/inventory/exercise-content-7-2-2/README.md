# Exercise content for Section 7.2.2 (pre-fascicle 5b)

Investigation `fascicle-inventory--exercise-content-7-2-2`: the semantic side of the 79 located
exercises of `pf5b:7.2.2` (backtrack programming), done under the current schema while a peer
investigation (`ontology-design--exercise-semantics`) designs the canonical exercise-semantics
record on pf3b 7.2.1.4. Owner preference: docs/journal/2026-12-04-semantic-deepening/README.md.

| file | what |
|---|---|
| `LOG.md` | frozen rule, attempt, accuracy check |
| `exercises.tsv` | one row per exercise: task type, linked concepts, own-words description |
| `promote.py` | the exercise-derived content items and relations, as written into the concept records (idempotent) |
| `findings.tsv` | reusable findings |

`exercises.tsv` columns: `item`, `n`, `rating`, `page`, `answer_page` (copied from the located
sidecar `inventory/units/pf5b/7.2.2.exercises.tsv`); `task` (closed list in LOG.md, comma-separated
for multi-part exercises); `concerns` (existing concept ids the exercise or its answer names or
plainly works on: observed); `related` (existing concept ids linked by classification judgement:
provisional); `targets` (concepts the exercise needs that have no record yet: candidate ids, not
references); `about` (one sentence in our own words: the mathematical question or result, never
the exercise's wording); `standing`/`evidence` for the row's reading. It is shaped so that the
canonical exercise-semantics schema can absorb it without re-reading the source.
