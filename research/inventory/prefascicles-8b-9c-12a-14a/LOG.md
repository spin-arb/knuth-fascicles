# prefascicles-8b-9c-12a-14a: investigation log (append-only)

Claim: `fascicle-inventory--prefascicles-8b-9c-12a-14a` (mechanisms units:pf8b, units:pf9c,
units:pf12a, units:pf14a; paths inventory/units/pf8b/, pf9c/, pf12a/, pf14a/), acquired
2026-12-04T03:34Z by claude-code. Draws on research/inventory/initial-research-surface and
research/inventory/v1f1-mmix-draft at c9289c8.

## Frozen rule (2026-12-04T03:40Z, before reading the range)

- **Range:** the pre-fascicles Knuth serves as fasc8b, fasc9c, fasc12a, fasc14a (whatever sections
  each contains), one unit record per section plus exercise sidecars. Older drafts of Volume 4
  Fascicles 0-4 (fasc0a-0c, 1a-1b, 2a-2b, 3a-3b, 4a-4b) are pinned only, not inventoried here.
- **Sources allowed:** those PostScript files as pinned in sources/registry.tsv by this
  investigation (sha256, Last-Modified, 2026-12-04), rendered locally in the gitignored cache;
  Knuth's programs page as already pinned. Nothing else.
- **Completeness rule:** every section each draft contains gets a unit record; every named
  algorithm (with steps), program, theorem/lemma/corollary, figure, table and exercise (number,
  rating, recommended mark, page, answer page) the draft prints is listed; pages are the draft's
  own; anything not established is `unknown`; incorporation into a hardcover is `unknown`.
- **Accuracy check before integration:** at least 10 sampled assertions re-read on rendered page
  images, agreement recorded here and in the delta.
- **Budget:** about 2 hours of wall time; no sources beyond the pins.
- **Copyright:** locators, Knuth's names and labels and our own short notes only.

## Attempts

### Pins (2026-12-04T03:38Z)
Fetched and pinned 15 PostScript files from Knuth's site (sources/registry.tsv): the current
pre-fascicles 8b, 9c, 12a, 14a, and the older drafts 0a, 0b, 0c, 1a, 1b, 2a, 2b, 3a, 3b, 4a, 4b,
whose title pages (read on 2026-12-04) name drafts of Sections 7, 7.1.1, 7.1.2, 7.1.3, 7.1.4,
7.2.1.1, 7.2.1.2, 7.2.1.3, 7.2.1.4-5, 7.2.1.6 and 7.2.1.7. fasc2c, fasc9a and fasc16a return 404.

### Attempt 1: the existing bbox extractor (initial-research-surface/tools/prefascicle.py)
Missed exercise heads 2, 3, 30, 31, 34 of pf9c (baseline grouping), lost the first exercise of each
set in pf14a and pf12a, and stuck in the exercises region of pf12a after 7.4.1.1's single exercise
(so 7.4.1.2's body was read as exercises). Its algorithm keys are label/title. Not used for records.

### Attempt 2: pdftotext layout text cropped to the main column
Exercise numbers set in bold separate from their ratings (pf9c ex.1, pf14a ex.1-2). Running heads
split across three lines. Not used.

### Attempt 3: pdftotext -raw cropped to x < 430pt (tools/prefascicle2.py)
Content-stream order keeps each exercise number with its rating and the running head on one line.
Sections from run-in section heads; exercises, answers (accepted only for numbers whose exercise
head was found, ascending), algorithms and steps (step heads whose names span math are kept),
figures (first occurrence: 403 is also cited at line start in pf9c's exercises), tables.
Bold heads from tools/psheads.py (font calibrated on the "Algorithm" head; pf8b has none).
Cross-check with attempt 1: every exercise both found agrees in number, rating and mark (pf8b 3/3,
pf9c 26/26, pf12a 81/81, pf14a 20/20); attempt 3 adds pf9c 2, 3, 30, 31, 34. Every exercise found
has an answer head and every answer head has an exercise.

### Accuracy check (frozen rule: >= 10 assertions on rendered page images)
pf12a p.17: Exercises begin; ratings of 1, 3, 5, 7, 8, 10, 12 and the recommended mark on 7 (9).
pf14a p.0: 7.5 and 7.5.1 begin on the page numbered 0 (2). pf14a p.8: ratings of 1-7 and 9, and
the marks on 3, 4 and 7, and no exercise 8 (10). 21 of 21 agree.

### Outcome
8 unit records (pf8b 7.2.2.5; pf9c 7.2.2.9; pf12a 7.4, 7.4.1, 7.4.1.1, 7.4.1.2; pf14a 7.5, 7.5.1)
and 5 exercise sidecars (126 exercises; Knuth's dummy exercises 99 and 999 excluded and listed).
Budget used: about 1 hour.
