# errata-resolution--err2-2e-answer-pairing: log

Append-only. Times UTC, 8 December 2026. Swarm run 20261208T075708Z-9dcd00. Draws on
research/errata/err2-2e-resolution (#182, 7f71387ec0), whose handoff this takes.

## 08:15Z frozen rule (before any answer-page entry body or 3rd-edition errata body is read)

**Question.** (a) Place the answer-page rows of `inventory/errata/err2-2e.ps.gz/` (pages 516-658,
`v2e2:answers` unless they already name their section) in the sections whose exercises they answer.
(b) Decide, where a free source settles it, whether an err2-2e change reached the 3rd edition.

**Sources.** `err2-2e.ps.gz` (SHA-256 9796122b...8f11), `2-appc.ps.gz` (09977f54...28b8),
`all2-prepre.ps.gz` (19e5566f...cf23), `all2-pre.ps.gz` (8da7b170...2595), `all2.ps.gz`
(b626268b...54dd), all fetched 8 December 2026 into the gitignored `sources/cache/`, digests equal
to `sources/registry.tsv`; rendered `gs -sDEVICE=pdfwrite`, dumped `pdftotext -layout`.
`v2-contents-scan` and `v2e2-contents-scan` as pinned in the registry and read by earlier records
(research/errata/v1-v3-contents-units, research/errata/archival-edition-changes).

**(a) Anchors.** An anchor is (answer page p, section S) with evidence independent of position:
- A1 pair: an answer-page row naming answer N (new answer, replacement or correction of answer N)
  and a text-page row of err2-2e in section S naming exercise N (new exercise N, a change to
  exercise N), whose changes match in topic or date, judged by reading both entries. Recorded in
  `data/pairs.tsv` with the matching reason.
- A2: an answer-page row that names its section (the two rows already observed so, 3.6-7 and
  4.2.1-1).
T1 validation before use: anchors must be monotone (contents order of S never decreases as p
increases). A violation is recorded and both conflicting anchors are dropped from use.
**Rule S (strict sandwich):** a row on answer page p is placed in S, observed, when anchors of S
exist at pages a <= p <= b with a < b or the row is itself an anchor, and no anchor of another
section lies on any page in [a, b]. (A section's answers are contiguous, so pages between two pages
carrying S's answers carry only S's answers; the page condition excludes a section boundary.)
A row that is itself an A1 or A2 anchor is placed observed in its anchor's section.
**Rule P (provisional):** a row not placed by S, lying on a page whose candidate sections (the
sections from the last anchor's section at or before p to the next anchor's section at or after p,
in contents order) include exactly one section whose subject matches the row's body (a named
algorithm, method or topic of that section), is placed in that section, provisional. Otherwise the
row stays in `v2e2:answers`, observed, unchanged.
Items: `ans-N` when the head or body names the number, else the page item as now. Summaries keep
their wording; a placed row's summary gains nothing (the pairing is in `data/pairs.tsv`).

**(b) Incorporation.** `incorporated` changes from `unknown` only with a located free source:
- I1: the 3rd-edition contents (`v2-contents-scan`): a plan or correction about a section heading,
  section existence or start that the 3rd edition visibly does or does not carry.
- I2: the 3rd-edition Appendix C (`2-appc.ps.gz`): an algorithm or theorem named or renamed by an
  err2-2e row that the 3rd edition's index lists (or, for a renaming, lists under the old or new
  name).
- I3: the 3rd-edition errata lists (`all2-prepre`, `all2-pre`, `all2`): an entry that corrects or
  cites an item an err2-2e row introduced (same section, matching topic), which shows the item
  exists in the 3rd edition.
Value `v2 3rd edition (<basis>: <source and locator>)`, or `not in v2 3rd edition (<basis>)` only
for I1/I2 where the source is a complete list of what it covers. Absence from an errata list is
never evidence. Everything else stays `unknown`.

**Checks, frozen.** (1) an independent checker re-derives every rule-S placement from
`data/anchors.tsv` and the contents order and confirms the changed rows equal `data/changes.tsv`
exactly, with no row outside the answer pages or outside the declared fields (unit, item, standing,
incorporated) changed; (2) a seeded re-read (seed 20261208) of 10 pairs and every I-decision
sample of up to 10 against the rendered sources agrees in at least 9 of 10 each; (3) the validator
and `frontier.py check` pass; (4) err2-2e-resolution's own `tools/check.py` is run and any
disagreement it reports is explained by this rule.

**Budget.** This session (about five hours of the lease). No paid or non-free source.

## 09:20Z amendments while implementing, before any row is changed

- **Rule S end pages.** As frozen ("a <= p <= b, a < b") a page that is an end anchor page of S
  could also carry the previous or next section's answers (p.589 holds the last new answers of
  4.3.3 and answer 1 of 4.4). Rule S is applied in its strict form only: S anchored at pages
  a < p < b with no other section anchored on [a, b]. This only removes placements.
- **Candidates for rule P** are the sections from the latest one anchored strictly before p to the
  earliest one anchored strictly after p, in contents order (anchors on p itself lie between).
- **A1 by topic.** Four pairs match by number and topic with dates a few days apart (rows
  548/197, 561/220, 562/220, 706/456); the frozen A1 allows topic or date, so they are anchors.
- One candidate pair rejected on topic: answer 40 on p.633 with the same-day 4.5.3 exercise 40
  change (row 310), since answer 40 is about polynomial factors (4.6.2's new exercise 40, row 405).

## 09:35Z placement

`tools/pairs.py` lists 81 same-date pairs (one rejected above); with the 4 topic pairs,
`data/pairs.tsv` has 85 A1 anchors; with the 2 A2 rows, 87 anchors in 26 sections. T1: 0
monotonicity violations. `tools/place.py`: 170 of the 250 `v2e2:answers` rows placed: 85 anchors
themselves (observed), 44 by strict rule S (observed), 41 by rule P (provisional, each with its
basis in `data/provisional.tsv`, each checked to lie in the page's candidate sections). 80 rows stay
in `v2e2:answers`, observed (no decisive anchor, and no subject naming one section). One rule-P
draft (row 481, answer 19 pointing to Table 3.3.4-1) was withdrawn on re-reading: its subject does
not single out 3.2.1.2 among four candidates.

## 10:05Z incorporation, one further rule-P row, application and checks

**Rule P addition.** Row 593 (step Y6 of an answer's Algorithm Y, p.599, candidates 4.5.2 and
4.5.3): the 3rd edition's Appendix C lists Algorithm 4.5.2Y on an answer page, so Y is a 4.5.2
answer algorithm; placed 4.5.2, provisional. Final: 171 placed (85 anchors, 44 rule S, 42 rule P),
79 stay in `v2e2:answers`.

**Incorporation (b).** `data/incorporation.tsv`, 6 rows:
- I2 (2-appc.ps.gz, 3rd edition Appendix C): the plans to rename Algorithm 4.3.3C to T (row 252)
  and Theorem 4.3.3C to B (row 253) are carried out (T and B listed, no 4.3.3C); answer 4.7-8's
  algorithm G (row 706) is Algorithm 4.7G on answer page 720.
- I1 + I2: the plan to eliminate Section 4.2.3 (row 216) was not carried out: the 3rd-edition
  contents keep 4.2.3 (p.246) and Appendix C lists Programs 4.2.3A, D, M.
- I3 (`tools/third_refs.py`, 10 candidate heads in the three 3rd-edition lists naming an exercise
  number that err2-2e introduced or replaced in the same 3rd-edition section): two match in
  content and are used: all2-prepre rerates 3.1 exercise 21 from 42, the rating of err2-2e's new
  exercise 21 (row 18); all2-prepre corrects S_m to Q_m in line 3 of 4.5.4 exercise 43, the
  Blum-integer exercise of row 363. Eight are not used: 3.2.2-8 (3rd-edition text is a different
  exercise), 3.3.4-23 (a name spelling, no content link), 4.5.4-41 (3rd-edition line 11 has
  f(1000;10), absent from err2-2e's seven-line exercise 41), 4.6.2-20 (consistent notation but no
  content tie), 4.6.4-67 and 4.7-26 (bare symbol fixes), 4.6.4-68 (rating M45 against err2-2e's
  HM30), 4.2.2-28 (no content tie). So exercise numbers were not always kept between editions.

**Checks.** (1) `tools/check.py origin/master` (independent code, base rows read by `git show`):
171 placements re-derived, changes.tsv equal, no other field or row changed, 6 incorporation
values as tabled; 0 problems. Diagnostic: 0 answer-number inversions across pages within any
placed section. (2) Re-read, seed 20261208, 10 pairs 654/402, 503/87, 476/23, 668/405, 579/273,
569/236, 497/81, 637/360, 537/170, 655/403 against the rendered list: 10 of 10 agree in number and
topic; the 6 incorporation decisions re-read against 2-appc and all2-prepre renderings and the
contents table: 6 of 6. (3) Validator 0 problems; `frontier.py check` 0 errors. (4)
err2-2e-resolution's `tools/check.py`: 34 problems, all "answer placed in a section without an
answer item": its frozen rule only expected section placement for rows naming an answer number,
while this rule places page-item rows (e.g. `v2e2:p599`) by sandwich or subject; explained, not a
defect of either.

Corroboration noted, not used to raise standing: the 3rd-edition Appendix C places answer
algorithms 4.5.4F (p.659) and 4.6.4C, N (pp.713-714) where rows 616 (steps F2-F4) and 693-694
(steps N5, C2, C4, N2) were put by rule P and rule S respectively.
