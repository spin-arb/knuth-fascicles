# exercise-preface-lists

> Investigation research/ontology/exercise-preface-lists/ of the knuth-fascicles inventory: 5 recorded findings, 3 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/research/ontology/exercise-preface-lists/

Investigation `research/ontology/exercise-preface-lists/`.

# exercise-preface-lists

- **Record**: [`research/ontology/exercise-preface-lists/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/ontology/exercise-preface-lists/)
- **Programme**: `ontology-design`
- **Log**: [`research/ontology/exercise-preface-lists/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/ontology/exercise-preface-lists/LOG.md)
- **Data files**: 4

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/ontology/exercise-preface-lists/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/ontology/exercise-preface-lists/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | schema | The located exercise tables' derived columns now have one documented meaning (inventory/README.md, "Located exercises"): research_level is a function of the printed rating (46+ true, 40-45 project, below 40 false; placeholder only for dummy exercises); knuth_lists is a set of tokens name[(scope)][:people] from eight names for the lists Knuth's prefaces print; open_markers are lexical leads, not status | [`inventory/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/README.md); tools/check.py (26 tables, 4,060 rows, 983 tokens, 0 problems) — Assumes: the eight names are the distinctions the 22 pinned prefaces make; a new name needs a preface that makes another |
| [2](#finding-2) | observation | The 21 recorded spellings of knuth_lists across 17 tables all map onto the eight names, and membership agreed with an independent re-reading of every preface on every row but one (pf0b answer 125's remark, now attribution-wanted(answer)); 30 rows had lost part letters, a qualifier or a surname | data/token-map.tsv; data/knuth-lists-diff.tsv; data/preface-lists.tsv — Assumes: prefaces read with a show-string extractor, not a renderer: numbers and letters survive, layout does not |
| [3](#finding-3) | observation | pf0c, pf1a, pf1b and pf4a had a knuth_lists column but no values although their prefaces print research-problem, unsolved-in-answer, attribution-wanted and (pf1a) credited-unpublished lists: 202 rows now carry them, which widens the open-questions programme's located list (e.g. pf1b 121(c), 237; pf4a 34, 37, 46, 59, 103 as unsolved-in-answer) | data/knuth-lists-diff.tsv (rows of those four tables); tools/curated.py |
| [4](#finding-4) | observation | research_level followed three conventions for ratings 40-45 (true in 7 tables, false in 8, project in 9); 44 cells now read project | data/research-level-changes.tsv — Assumes: Knuth's scale: 40-45 term project, 46+ research problem (as the prefaces' 'rated 46 or higher' confirms) |
| [5](#finding-5) | observation | open_markers are often not open questions: of the five pf8a markers on exercises rated below 40, four refer to something else (open tours, minima a census determines, Tait's refuted conjecture, Knuth's own refuted conjecture) and one points to open problems in cited literature | LOG.md (open_markers sample table); fasc8a.ps.gz answers 24, 27, 37, 158, 160 — Assumes: a five-row sample from one draft, not a rate for the whole column |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/ontology/exercise-preface-lists/tools/check.py)
- [`tools/curated.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/ontology/exercise-preface-lists/tools/curated.py)
- [`tools/migrate.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/ontology/exercise-preface-lists/tools/migrate.py)
