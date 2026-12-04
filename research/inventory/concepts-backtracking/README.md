# Section 7.2.2 (Backtrack programming): condensed concept records

Investigation `fascicle-inventory--concepts-backtracking` (4 December 2026), also entering
`ontology-design` for one additive schema field.

**Question.** Can the mathematics of Section 7.2.2 be held in the inventory so that a reader can
*use* it without reopening the draft: each algorithm's contract and invariants, each theorem's
statement and hypotheses, the encodings, the reported costs and counts, the limitations, with a
page and standing on every statement?

**Frozen rule (before reading).** Range: pf5b (alpha-test Pre-Fascicle 5b, 11 Sep 2019) main text
pp.1-27; exercises and answers only as cited by the main text. Sources: the pinned `fasc5b.ps.gz`
(digest re-checked), MSC2020 CSV, OEIS entry JSON, Wikidata search (all pinned or marked
unpinned in `authorities.tsv`). Completeness: every named algorithm and theorem of the main text
(B, B*, W, L, C, E, Theorem E, Corollary E) and every problem, object or technique the text
treats as a subject in its own right gets a record or a `content` item in one; every statement
carries a page and standing; nothing invented, `unknown` where the source is silent; formulas and
numbers stated exactly, prose and steps never transcribed. Accuracy check: at least 10
statements re-read against an independent rendering (`pdftotext -layout`) before integration.
Budget: one session, about 3 hours of work, no software beyond small checks.

**Product.**

- Schema: an optional `content` array on concept records (inventory/README.md, "Content: the
  concept's mathematics, condensed"); old records stay valid; the public site ignores the field
  for now.
- 15 concept records (2 enriched, 13 new): `backtracking`, `backtrack-tree`,
  `algorithm-7-2-2b` (with B*), `algorithm-7-2-2w`, `algorithm-7-2-2l`, `algorithm-7-2-2c`,
  `algorithm-7-2-2e`, `theorem-7-2-2e` (with Corollary E), `backtrack-cost-estimation`,
  `dynamic-variable-ordering`, `reversible-memory-stack`, `n-queens-problem`, `langford-pairs`,
  `word-rectangle`, `commafree-code`; 101 located `content` items in all.
- Classification: MSC2020 codes verified against the pinned CSV (code existence observed; match
  strength our judgement), six OEIS entries pinned and their terms compared with the text,
  four Wikidata QIDs from search only (provisional; entity fetch refused with HTTP 429).

Method and checks: [`LOG.md`](LOG.md). Reusable statements: [`findings.tsv`](findings.tsv).
