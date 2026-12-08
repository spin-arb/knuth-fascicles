# exercise-preface-lists: investigation log (append-only)

Claim: `ontology-design--exercise-preface-lists` (across fascicle-inventory), acquired
2026-12-08T02:11Z by claude-code (re-acquired once within a minute to widen the declared paths
before any record was written); mechanism `schema:exercise-preface-lists`; paths
`inventory/README.md` and the 24 located exercise tables listed in the claim.

## Question

The located exercise tables (`inventory/units/<work>/<section>.exercises.tsv`) carry three columns
that inventory/README.md never defines: `research_level`, `knuth_lists` and `open_markers`. Can one
documented vocabulary carry every distinction the pinned prefaces actually make, re-derived from
the prefaces and migrated losslessly across every table, with `research_level` a deterministic
function of the printed rating and `open_markers` documented as lexical leads rather than status?

## Evidence from actual records motivating it (master at c1726c38f7)

- 58 exercise tables in six header shapes; the three columns are undocumented.
- `knuth_lists` is spelled 21 ways across 17 tables for four or five notions: e.g.
  `credit-wanted`, `preface:attribution-wanted` and `credit query (preface p.iv)` all mean "the
  preface asks who deserves credit"; `research-level` (pf2a-pf3b, pf12a, pf14a) and
  `preface:research-problem` (pf5b-pf9b) and `research problem (preface p.iv)` (pf0a, pf0b) all
  mean "named in the preface's research-problem list"; one value is a parse fragment
  (`part (m))`, pf0a ex-133). Part letters the prefaces print (pf6a 38(b), 105(c,e), ...) are
  dropped in the pf5-pf9 tables. pf0c, pf1a, pf1b and pf4a have the column but no value at all,
  although their prefaces print all four kinds of list.
- `research_level` follows three conventions for ratings 40-45: `true` (pf0c, pf1a, pf1b, pf4a,
  pf4b, v4f1), `false` (pf0b, pf12a, pf2a, pf2b, pf3a, pf3b, pf9c) and `project` (pf5a-pf9b). The
  open-questions programme reads this column as "research problem".
- `open_markers` are keyword hits ("unknown", "conjecture", "are open", ...) found in exercise or
  answer text. The public site prints them under "Marks" beside Knuth's lists. At least two are
  not open questions: pf8a ex-37 "are open" (the 4x8 tours are *open* tours; the answer gives
  their exact count) and pf8a ex-158 "unknown" (the answer's census determines the unknown minima).

## Frozen rule (2026-12-08T02:15Z, before any comparison or migration)

- **Sources:** the pinned pre-fascicle PostScript files (sources/registry.tsv; every digest
  re-checked on download 2026-12-08: all 22 agree), read with
  research/crosswalk/oeis-facets-second-reader/tools/pstext.py (show-strings joined; no renderer
  was available here, and installing one was refused). Only the preface page(s) (printed iii-iv)
  are read for the lists. Nothing else.
- **Curation:** for each draft, the lists are written by hand into `data/preface-lists.tsv`
  (numbers, part letters and names only; no prose transcribed), one row per (list, exercise),
  with whether Knuth's printed list ends in an ellipsis (open-ended: absence from it is not
  evidence of anything).
- **Vocabulary (frozen here, written into inventory/README.md):** `knuth_lists` is a `;`-separated
  set of tokens `name[(scope)][:people]` with names
  `research-problem`, `research-topic`, `unsolved-unrated`, `unsolved-in-answer`,
  `historical-question-in-answer`, `attribution-wanted`, `credited-unpublished`,
  `unpublished-cited-in-answer`; scope is the printed part letters (`b,c,d`) or `answer` when the
  preface names the answer (or a remark in it) rather than the exercise; people are surnames as
  printed, `+`-joined. A new name is admitted only if a preface makes a distinction none of these
  carries.
- **Migration rule:** every existing value must map to a token set; the map is written down
  (`data/token-map.tsv`) and the derived set must equal the preface-derived set for every row of
  every table, or the difference is listed and resolved by re-reading the preface. Nothing is
  dropped silently; a recorded value that the preface does not support is reported, not kept.
- **research_level:** `true` iff the rating's number is 46 or more, `project` iff 40-45, `false`
  below 40, `placeholder` for Knuth's `00` placeholder ratings, `unknown` where the rating is
  unknown. Applied to every table that has the column; the rating column is untouched.
- **open_markers:** not migrated (each is a located lexical lead); documented as such. The five
  pf8a markers on exercises below 40 are classified by reading their answers, as a sample of the
  false-positive rate; reported, not deleted.
- **Done when:** validate.py 0 new problems, `frontier.py check` passes, every table re-derived
  equal to the preface curation, README section written. **Budget:** about 2.5 hours.

## Attempt 1 (02:15-03:05Z)

**Curation.** `tools/curated.py` holds every preface list of the 22 pre-fascicle drafts as read
(numbers, part letters and surnames only) and writes `data/preface-lists.tsv`: 983 entries, all
rows of which correspond to a located exercise. Lists ending in an ellipsis are marked
open-ended (pf5b, pf6a research/unsolved/attribution, pf8a, pf9b, pf12a, pf14a). Two drafts
print only placeholder lists (pf8b, pf9c: every list is an ellipsis) and contribute nothing.
pf1b's preface also asks for credit for Theorem P, which is not an exercise; it is noted here and
not put in an exercise row.

Two readings made on the pinned text beyond the preface sentence itself:
- "credited exercises 45 and 54 to unpublished work of Tom Rokicki and Bill Gosper" (pf1a) and
  "exercises 25 and 117 ... of Ira Gessel and Nikolai Beluhov" (pf7a) are read respectively:
  pf1a exercise 54's head credits Gosper (1985) and answer 45 names Rokicki; pf7a answer 25
  (p.162) credits the construction to Gessel, leaving 117 to Beluhov. The existing pf7a rows had
  already made this reading.
- pf5c's "cited unpublished work of Pemantle, Pittel, Randall, and Katz in answers 39, 262, and
  394" is a citation inside answers, not a credit for the exercise; it gets its own name
  (`unpublished-cited-in-answer`) rather than `credited-unpublished` with a scope.

**Comparison before migration** (`tools/migrate.py` against master c1726c38f7; outputs
`data/token-map.tsv`, `data/knuth-lists-diff.tsv`, `data/research-level-changes.tsv`):
- every one of the 21 recorded spellings maps to the vocabulary (token-map.tsv; none unmapped);
- list **membership** agrees with the preface curation on every row of the 17 tables that had
  values, except one: pf0b answer 125's remark is in the attribution request but had no token;
- 30 further rows differed only in scope or people: part letters dropped (pf5c 137(b,c,d),
  pf6a 38(b), pf7a 306(e,f), ...), pf0b 41's "Solution 2", pf14a 19's missing surname;
- the four drafts with an empty column (pf0c, pf1a, pf1b, pf4a) gain 202 rows of list tokens
  that their prefaces print;
- `research_level`: 44 cells change, all ratings 40-45 (`true` -> `project` in pf0c, pf1a,
  pf1b, pf4a, pf4b and both v4f1 tables; `false` -> `project` in pf0b, pf12a, pf2a, pf2b, pf3a,
  pf3b, pf9c).

**Amendment to the frozen rule, made before writing:** the rule said `placeholder` for a `00`
rating. The data showed pf0a exercise 39 is a real exercise rated M00 while the two existing
`placeholder` rows are dummy exercises numbered 999. The rule applied is therefore: keep
`placeholder` where it marks a dummy exercise, and derive everything else from the rating number
(pf0a ex-39 stays `false`).

**Migration** (`migrate.py --write`): only the `knuth_lists` and `research_level` cells of 24
tables changed (960 lines); no other cell, row or line ending. `tools/check.py` after migration:
26 tables, 4,060 rows, 983 tokens, 0 problems (every token in the vocabulary, every curated
table equal to the preface derivation, every research_level equal to the function of its
rating). validate.py: 0 problems, 10 accepted by the baseline (unchanged). site/build.py builds.

**open_markers sample (pf8a, the five markers on exercises rated below 40), read in the answers:**

| item | marker | what the word refers to | an open question? |
|---|---|---|---|
| ex-24 | unsolved | the answer's pointer to the literature on perfect 1-factorisations, which has many unsolved problems | not the exercise; a lead to open literature |
| ex-27 | conjecture | Tait's conjecture, refuted by Tutte (1946), in the historical notes | no |
| ex-37 | are open | the 4x8 knight's tours are *open* tours; the answer counts them exactly | no |
| ex-158 | unknown | the minima a census determines; the answer reports them | no |
| ex-160 | conjectured | Knuth's earlier conjecture that a tour was essentially unique, refuted in the answer | no |

So the column is documented as lexical leads, not status, and no marker is edited or deleted.

Budget used: about 50 minutes of the 2.5 hours.
