# fascicle-inventory--err4f0-draft-align (independent replication)

**Status.** A third, independent derivation of the err4f0-to-draft alignment. While this
investigation ran (claimed under fascicle-inventory at 21:15Z), the same campaign lead was
integrated twice on master under other claims: errata-resolution--err4f0-draft-align (#85,
research/errata/err4f0-draft-align/, the canonical table) and fascicle-inventory--draft-errata-align-4f0-4a
(#91, readings). This record was built without reading either. It is kept as replication evidence
for #85, whose delta notes that its checks were the author's own; it changes no surface row and
its table is named `replication-align-4f0.tsv` so the site keeps #85's page.

**Agreement with #85** (`tools/compare_85.py`): all 65 item-named rows agree on draft and verdict;
for the 6 rows #85 gives a draft page (equations 51, 60, 42, 43 and Table 1 twice) the page agrees
too. The only difference is bookkeeping: equation (43) is `off-by-one` here under the +97 text
offset taken from research/errata/err4f0/README.md and `exact` there under +96; both put it on
pf0c p.17, and both conclude the 7.1.2 text offset is +96 at printed p.113.

**Question.** Which err4f0 locators (exercise, answer, step, equation, table, algorithm) name an item
that the pre-fascicle drafts hold, on the draft page the printed-to-draft zone offsets predict?
Campaign lead 3 (docs/campaigns/2026-12-07.md), err4f0 part: err4f0 against pf0b and pf0c, in the
format of the 4f1/4f2/4f3 alignments. pf0a (Section 7) has no unit records; its items are located by
reading the rendered draft directly and are marked as such.

**Sources.** `sources/knuth/errata/err4f0.textxt` heads (locators only, through
research/inventory/initial-research-surface/data/errata-heads.tsv); the integrated pf0b/pf0c unit
records and exercise sidecars; and the pinned drafts fasc0a/fasc0b/fasc0c.ps.gz (digests re-checked
against sources/registry.tsv on 2026-12-07, all three equal), rendered locally with Ghostscript and
read with the unchanged research/inventory/v1f1-mmix-draft/tools/pagetext.py. The printed fascicle
is not freely available and was not read.

**Tools.** `tools/draft_items.py` reads the draft pages of the items no record carries a page for
(5 equations, Algorithm H, 9 pf0a exercises, 8 pf0a answers) into `data/draft-item-pages.tsv`; every
item had exactly one hit. `tools/align_4f0.py` writes `data/replication-align-4f0.tsv` (the 4f1 columns); `tools/compare_85.py` compares it with #85.

## Result

65 of the 95 err4f0 rows name an item; all 65 are aligned. **62 exact, 3 off by one page**, and none
of the three is a numbering divergence:

| zone (printed pages) | draft, offset | rows | exact |
|---|---|---|---|
| Section 7 text (1-35) | pf0a +0 | 3 (eq. 51, Algorithm H, eq. 60) | 3 |
| Section 7 exercises (36-46) | pf0a +0 | 9 | 9 |
| 7.1 opening, 7.1.1 text and exercises (47-96) | pf0b +46 | 6 (Table 1 twice, eq. 42, ex. 79, 80, 83) | 6 |
| 7.1.2 text and exercises (97-134) | pf0c +96 (exercises), +97 (text, from the err4f0 README) | 6 | 5 |
| answers for Section 7 (135-153) | pf0a +87 | 8 | 8 |
| answers for 7.1.1 (154-180) | pf0b +103 | 9 | 8 |
| answers for 7.1.2 (181-200) | pf0c +143 | 24 | 23 |

The three one-page rows, each read in the rendered draft:

- **err4f0.textxt:72** (p.180, final paragraph of answer 132) and **:79** (p.186, lines -6 and -5 of
  answer 36): the answer starts on the recorded draft page (pf0b p.76, pf0c p.42) and continues onto
  the next (pf0b p.77 opens mid-answer 132; pf0c p.43 carries answer 36 until answer 37 at its line
  46), so the keyed lines sit on draft page + offset exactly. Continuation, not drift.
- **err4f0.textxt:49** (p.113, equation (43)): pf0c prints (43) on draft p.17 (line 59 of 68), so
  printed = draft + 96 there, not the +97 the err4f0 README gives for 7.1.2's text. This is the only
  item anchor in 7.1.2's text; the +97 rests on no named item, so the text zone is at least locally
  +96, the same as its exercises. Where pf0c p.0 (the section opening) falls in print stays
  `unknown`.

**The introduction has a draft.** research/errata/err4f0/README.md (and its 26 provisional rows)
says the Chapter 7 introduction has no pre-fascicle and locates it by exclusion. pf0a is that draft:
all 20 item-named rows in pages 1-46 and 135-153 sit exactly on pf0a page + 0 (text, exercises) or
+ 87 (answers), and exercise and answer numbers agree (e.g. answer 133 on pf0a p.63 = printed
p.150). The err4f0 rows are the errata-resolution programme's records and are not edited here; this
is a finding for it, reached independently by #85 too.

**Records confirmed.** The 40 pf0b/pf0c exercise and answer rows were re-located independently by
pattern in the rendered drafts: 40 of 40 agree with the sidecar pages.

**Not aligned (no item named).** 30 rows locate a line only: 9 front/back/preface/index, 6 in
Section 7's text, 10 in 7.1.1, 2 in 7.1.2's text, 1 in 7.1.1's answers (p.174 line 2) and 2 in
7.1.2's answers (p.182 line 1, p.199 line -3). Their draft page is printed page minus the zone
offset, `provisional`, as in research/errata/err4f0.

**Not done.** pf0a unit records (Section 7, about 66 draft pages with 140+ exercises) do not exist;
this alignment gives the page frame for them. Printed pages beyond the errata anchors are not
established.
