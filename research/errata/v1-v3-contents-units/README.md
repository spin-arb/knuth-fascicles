# errata-resolution--v1-v3-contents-units: Volume 1-3 errata located by the printed contents

**Question.** The first resolutions of err1, err2 and err3 classified and summarised every row but
could not place most of them in a section: no free source gave the section page spans of Volumes
1-3, so 267 rows were `provisional` or `unknown` (err1 153, err2 78, err3 36, counting the err1
second reader's corrections). Do the volumes' printed contents pages, if freely available, settle
them?

**Source.** The GBV document server publishes, as catalogue enrichment, scans of the title and
contents pages of the TU Ilmenau library copies of Volume 1 (3rd ed.), Volume 2 (3rd ed.) and
Volume 3 (2nd ed.): `sources/registry.tsv` rows `v1-contents-scan`, `v2-contents-scan`,
`v3-contents-scan` (3-page PDFs with an OCR text layer). Every start page was read from the text
layer and checked by eye on the page image; two OCR misreads were corrected (v1 1.2.11.2 is p.111,
v2 Chapter 3 is p.1). `data/contents-v<n>.tsv` holds only section number, short title and start
page. Earlier searches had tried the publisher's sample pages (404) and the Bowker contents lists
(titles without pages).

**Rule, frozen before any row changed** ([LOG.md](LOG.md)). A section owns the pages from its
start to the start of the next entry not inside it; sections run on within a page, so that end
page is shared, while chapters, the Answers, the appendices and the index begin a new page.
R1: a page inside one span, not shared: unit observed. R2: a shared page keeps its unit and stays
provisional, unless the row names an exercise of the earlier section (exercises close a section,
and the later section runs on for pages). R3: Answers pages get `v<n>:answers` where the row had
no section; answers already placed in a section keep it, since the contents do not split the
Answers. Named overrides, each with its reason: `data/overrides.tsv`.

**Test of the assumption that pagination is fixed across printings.** All 67 rows that earlier
work had observed on independent evidence on text pages (Appendix C anchors, named items, paired
entries) fall in the span the contents give their section: 0 conflicts. The boundary rule is
confirmed by the rows themselves: exercises 22-23 of 1.2.10 sit on p.107 where 1.2.11 starts,
exercises 6-7 of 1.2.11.2 on p.116 where 1.2.11.3 starts, exercise 9 of 1.4.3.1 on p.212.

## Result

181 rows changed (`data/changes.tsv`: old and new unit, item, standing and the rule). By volume
after this investigation:

| file | observed | provisional | unknown | before (obs/prov/unk) |
|---|---|---|---|---|
| err1.textxt (186) | 123 | 63 | 0 | 33 / 146 / 7 |
| err2.textxt (111) | 88 | 23 | 0 | 33 / 78 / 0 (20 with unit unknown) |
| err3.textxt (55) | 49 | 6 | 0 | 19 / 36 / 0 (34 at work level) |

Every text-page row of err3 is now observed in its section. What stays provisional: answers whose
section rests on numbering and topic only (v1 52, v2 16, v3 6: the contents give the Answers as
one block), shared boundary pages without a deciding item (v1 9, v2 6), and the three quotations
on the page before the first answer page (v1 p.465, v2 p.537), which the contents' start page
for the Answers does not cover; v2 p.537 moved from `unknown` to the Answers by the Volume 1
parallel.

Corrections to earlier placements (the contents contradicted them): err1:91 (p.297) is exercise 8
of 2.2.5, not 2.2.6, which starts on p.298. err1:107 (p.408, exercise 2, unit unknown) is
2.3.4.6's exercise. err3:13, the new exercise on p.197, is exercise 37 of 5.3.1, so its answer
err3:47 on p.658 is 5.3.1's answer 37 (observed), and the three answers just before it on p.657
(28, 31, 32: Stappers' sorting results) are placed in 5.3.1 provisionally.

**Unit records** (companion investigation fascicle-inventory--v1-v3-contents-spans,
`research/inventory/v1-v3-contents-spans/tools/units.py`): all 147 contents entries of the
three volumes now have a record with title, parent and printed span; 47 were created (chapters,
section introductions such as 1.2, 2.2, 5.1, sections without Appendix C items such as 5.1.3,
5.3.1, 5.4.7, 5.5, 6.2.4, 6.5, and the Answers, appendices and index of Volumes 2-3) and 100
existing stubs gained the fields they had as `unknown`. Items stay as Appendix C gave them.

## Checks

`tools/check.py` (independent of `spans.py` and `apply.py`; it reads the unit records'
`pages`): 338 rows lie in their unit's span, 203 observed text rows on shared pages carry a
deciding item or head, and `data/changes.tsv` matches the diff against the base exactly
(`python3 -I research/errata/v1-v3-contents-units/tools/check.py 9a4fe01025`: 0 problems). Validator:
0 problems. No second reader.

## Rebuild

From the base commit: `python3 -I research/errata/v1-v3-contents-units/tools/apply.py`, then
`python3 -I research/inventory/v1-v3-contents-spans/tools/units.py` (both idempotent), then
`check.py` as above.
