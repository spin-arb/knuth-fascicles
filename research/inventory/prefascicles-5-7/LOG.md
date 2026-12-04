# Investigation log: fascicle-inventory--prefascicles-5-7

Append-only. Session 377368d48714, lease acquired 2026-12-04 ~03:23Z, checkpoint branch
`inventory/prefascicles-5-7`. Peer in preference swarm run 20261204T032128Z-825321.

## Discovery that opened this range (2026-12-04, before reading)

The initial research surface recorded Fascicles 0-7 as "not freely available as text".
A HEAD probe of Knuth's site on 2026-12-04 found the alpha-test pre-fascicles still served:
fasc0a/0b/0c (2008-02-11), fasc1a/1b (2008-12-23), fasc2a (2004-12-11), fasc2b (2004-12-28),
fasc3a/3b (2005-04-01), fasc4a/4b (2005-10-29), fasc5a/5b/5c (2019-09-12), fasc6a (2015-09-24),
fasc7a (2024-12-05), fasc8b (2020-03-26), fasc9c (2026-11-02); fasc2c, fasc6b, fasc7b, fasc9a
return 404. This investigation pins and inventories 5a, 5b, 5c, 6a, 7a only; the rest are
left for other investigations (recorded in findings.tsv).

## Frozen before reading (2026-12-04)

**Range.** Pre-fascicles 5a, 5b, 5c, 6a, 7a as served on 2026-12-04: every section and
subsection heading with its printed page, every "Algorithm L (...)" header with page and step
labels, Knuth's programs named in the text, theorems/lemmas/corollaries with page, figures and
tables with page, every exercise the text shows (number, page, rating, recommended mark,
answer page where located), and cross-references to other sections.

**Sources allowed.** Only rows of `sources/registry.tsv` (the five files added with their
sha256, size and Last-Modified as fetched), fetched into `sources/cache/`, plus the existing
vendored errata and pinned catalogue pages. PostScript is converted locally with Ghostscript
(ps -> pdf) and Poppler pdftotext; the conversion is a reading aid, not a source. These are
drafts: every page cited is the draft's own pagination, and nothing is asserted about the
published fascicle/volume pages unless the draft itself prints it.

**Completeness rule.** Every section in range has a unit record; every named algorithm,
theorem and program the text shows is listed with page or `unknown`; exercise counts are what
the text shows (gaps in printed numbering recorded, not filled); incorporation into 4B/F7 is
asserted only as `provisional` by section number match unless the draft states it. Every
assertion carries standing and evidence. Copyright: locators, Knuth's names and our own
few-word descriptions only; no exercise, answer or prose transcribed.

**Accuracy check before integration.** At least 20 seeded random extracted assertions re-read
through an independent rendering path (`pdftotext -layout` page text or a rendered page image),
agreement recorded below.

**Budget.** One working session (about 5 hours wall clock), no paid services, network only for
Knuth's site. Stop on exhaustion with a precise continuation.

## Attempts

### Attempt 1 (2026-12-04, ~03:25-04:10Z): pin, convert, locate structure

Pins (fetched 2026-12-04 from https://www-cs-faculty.stanford.edu/~knuth/, sha256):
fasc5a.ps.gz 358784 B 81293c62503bb15746d8936e069e7fdab0476181457d54f69a28d3d1aeb44675 (LM 2019-09-12);
fasc5b.ps.gz 469721 B 0e8695be6ab17f95feb79fd09eca40d4eb3de3e95b6c91656dc2fef740863ffb (LM 2019-09-12);
fasc5c.ps.gz 5027215 B 1d0cb9e96f5066e05836fefe70157f13b9de244da0ce95b6884cb110d7b256ca (LM 2019-09-12);
fasc6a.ps.gz 7082867 B a200492143d9717988041b83cbc1ceab9ee837d8c8f2e393b91d9dbe9e634cbf (LM 2015-09-24);
fasc7a.ps.gz 1761307 B 24ab2d899b0ab91c25c1d760b3ba5afef09e89dbc7c80c94047fed26cfcb255d (LM 2024-12-05).
Title pages: 5a "Mathematical Preliminaries Redux", 5b "Introduction to Backtracking", 5c
"Dancing Links" (all dated September 11, 2019); 6a "A draft of Section 7.2.2.2: Satisfiability"
(September 23, 2015); 7a "A draft of Section 7.2.2.3: Constraint Satisfaction" (December 5, 2024).
PDF pages: 61, 63, 276, 318, 295.

Failure 1 and repair (changed method). fasc6a and fasc7a, read through gs -> pdfwrite ->
pdftotext, lose every lowercase "c" and the fi/fl ligatures. Cause: dvips names bitmap glyphs
by base-36 of (code+360); code 99 ('c') becomes the glyph name "cr", which Poppler maps to a
carriage return. Repair: a derived local copy (`*.fixed.ps`, never committed; the pinned file
is unchanged) whose `IEn` encoding names glyphs `gNNN` (numeric names Poppler maps to the code)
and names codes 11-15 ff/fi/fl/ffi/ffl. 5a/5b/5c render correctly without it.

Failure 2 and repair. The PDF text layer cannot tell bold from roman (all fonts are anonymous
Type 3), so run-in subsection headings were invisible. Repair: `tools/psbold.py` reads the
PostScript directly, where dvips labels each font (`%DVIPSBitmapFont: Fx cmbx10 10`), and lists
bold runs per page; `tools/subheads.py` filters item labels and recovers word spacing from the
text layer. First run misassigned pages: embedded EPS figures carry their own `%%Page: 1 1`
comments; fixed by splitting only on pages followed by `TeXDict begin`.

Structure located (printed pages): 5a main text 1-12, exercises 13-26, answers from pdf p.33
(folio absent on the opening page) to 50; 5b 1-27, 28-35, 36-53; 5c 1-60, 61-119, 120-255;
6a 1-132, 133-184, 185-291 (contents page viii agrees: exercises 133, answers 185, index of
algorithms 292); 7a 1-112, 113-157, 158-261 (contents xii-xiii agree). 6a and 7a print an
"Index to Algorithms and Theorems" (6a p.292, 7a p.262), used as an independent oracle.
7a's preface region also prints "foretastes" of Sections 7.4.1.2 (Algorithm T, pp.vi-ix) and
7.5.1 (Algorithm H, pp.ix-xi).

### Attempt 2 (2026-12-04, ~04:10-05:00Z): items, exercises, records

Items. Titled algorithms from initial-research-surface's prefascicle.py; every step block
(`tools/stepblocks.py`, maximal runs L1, L2, ... including starred steps B1*) for algorithms
stated inside exercises and answers; theorem, lemma, corollary and definition labels from the
bold runs; variants named only in the text (B*, X$, C$, M$, P+, L+, C', C+, O+) at their first
mention. Oracle: the drafts' own Index to Algorithms and Theorems. pf6a (p.292): all 19 indexed
7.2.2.2 algorithms recorded (15 by header or step block; A', F, L', P' from the index, their
answers giving modifications rather than full step lists), all 16 theorems, lemmas and
corollaries at the indexed page, Program P' from the index; Algorithm Y (p.46, Y1-Y8) is printed
but absent from that index. pf7a (p.262): all 20 indexed 7.2.2.3 algorithms (18 by header or
step block; C+ and O+ from the index), all 14 theorems, lemmas, corollaries and Definition V,
and the 7 foretaste items of 7.4.1.2 and 7.5.1, at the indexed pages; Algorithm B's span is
the index's 227-228 (its step list starts on 228).

Failure 3 and repair. Line grouping (prefascicle.py) missed exercise heads whose rating bracket
sits up to 2 pt off the number's baseline (57 in pf7a, 25 in pf6a) and those on the last text
page when the exercises begin part-way down it (pf5b 1-14). Repair: `tools/ex_heads.py` word scan
with a 3 pt tolerance plus a layout-text scan, merged per number (first located head; a
recommended mark found by any method on the same page counts). Result: complete numbering
1-131, 1-79, 1-450, 1-526, 1-486 (999 is Knuth's placeholder number and is excluded).
Answers located for 129/131, 79/79, 444/450, 525/526, 478/486 (the rest: no answer head found,
recorded as "none found").

Failure 4 and repair. A preface mention of Algorithm T (the 7.4.1.2 foretaste) first leaked
into 7.2.2.3's variant list; variant mentions are now taken from arabic-numbered pages only.

Subsections. pf5a-pf5c have no contents page: run-in bold headings are the subsections. pf6a's
contents page (viii) lists 17 parts plus Exercises (level 1); its 33 further run-in headings are
level 2 (8 with small-caps words recovered from the text layer). pf7a's contents (xii-xiii)
lists every run-in heading of the main text; the bold runs agree with all 34.

Accuracy check (frozen rule: >= 20 seeded random assertions on an independent path). Seed
20261204, 30 assertions stratified (15 exercises: page, rating, recommended mark, answer page;
5 algorithms, 5 theorem-like labels, 5 subsection headings), each re-read on its printed page in
the `pdftotext -layout` rendering (`tools/accuracy_check.py`; output in
`data/accuracy-check-seed20261204.tsv`): 30/30 agree. A first run crashed at item 23 (a regex
flag error in the checker, 22/22 agreeing so far) and was rerun stratified with the same seed.
Visual check: pf7a p.113 rendered at 90 dpi shows recommended triangles on exercises 6, 8, 9,
11, 13 and ratings 01 21 18 15 M05 M16 15 M25 25 20 M12 HM34 20, exactly the sidecar's rows.
Preface cross-check: the research-problem lists equal the exercises rated 46+ exactly in all
four drafts that have them.

Budget used: about 1.75 of the 5 hours. Stopping because the frozen range is complete.
Not done here (next steps, findings.tsv): concept records still say 7.2.2.1/7.2.2.2 locations
are unknown; pre-fascicles 0a-4b, 8b, 9c and 12a are served but unpinned; draft-to-print
correspondence of pages and exercise numbers is untested (errata for v4f5-v4f7 could test it).
