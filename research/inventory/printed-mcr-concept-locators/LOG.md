# Investigation log: fascicle-inventory--printed-mcr-concept-locators

Append-only. Acquired 2026-12-08T11:49Z (session f031a2c4a369), mechanism
`concept-locators:mcr-records-printed`; paths this directory and the 59 concept files in
`data/range.txt`. Peer in swarm run 20261208T114446Z-aa76a5 (preference: fascicle-inventory).
Budget: one session.

Draws on the four earlier printed-concept-locator investigations (printed-7-2-1, printed-pf0-pf1,
printed-pf5-pf6, printed-pf7a), whose rules this composes, and on the coverage synthesis
(`research/synthesis/coverage-feda89/tools/coverage.py`).

## Why this range

Rerunning the coverage tool on master 86af5b65 gives 107 concepts with no printed locator, down from
369: 45 sit only in unprinted drafts (pf8a, pf9b, pf9c, pf12a, pf14a), 3 have no locator at all,
and **59 name a draft unit whose printed counterpart already has a unit record**. 55 of those 59 were
created after the four locator investigations ran (missing-concept-records, 8 December: 48 terms
of the pf3b exercise-semantics sidecar and the formerly dangling relation targets), so no rule has
been applied to them yet; the other 4 (depth-first-search, union-find, strong-component,
knights-tour) carry draft section locators but no content page in those drafts, which is why
every earlier rule recorded them `unknown`.

## Frozen before editing records

**Range.** `data/range.txt`: the 59 concepts of
`coverage.py`'s `concepts-unlocated-in-print.tsv` whose printed_counterparts column is not empty.

**Rule** (`tools/locate.py`, deterministic). For every draft section locator DRAFT:SEC[:item] a
record lists, and every printed work W in {v4f0..v4f7, v4a, v4b} that has a unit record
`inventory/units/W/SEC.toml`, with no W:SEC locator already on the record:
- *pages*: the record's content `at` pages in DRAFT; if there are none, the pages of
  `data/term-pages.tsv` (the term found by me on that page of the pinned, digest-checked draft,
  confirmed by the draft's own index where the index was read);
- *carriers*, the integrated alignments, for (W, DRAFT, SEC): v4a and v4b observed segments
  (`v4a-printed-units`, `v4b-printed-units` segments.tsv); the v4f2, v4f3, v4f4, v4f5 page zones
  (section from the zone name; zone standing as recorded); the v4f0/v4f1 zones (provisional as a
  whole); the observed page identities pf6a = v4f6 (7.2.2.2, draft pp.1-291) and pf7a = v4f7
  (7.2.2.3, pp.1-261); finally, for v4a/v4b only, a draft page that holds an item of SEC aligned to
  a W item in that volume's items.tsv (the item survives into W:SEC, so the section is right even
  where no page offset is observed);
- the first page (in ascending order) that a carrier takes gives `W:SEC`, standing provisional
  (inferred position, printed text not read); it joins the list (defined_in or occurs_in) that
  holds the draft locator it mirrors; each changed record carries one comment naming
  `data/locators.tsv`;
- otherwise W is recorded `unknown` in `data/locators.tsv` with the reason, and nothing is added.

Item-level printed locators are not attempted: none of the 59 records names a draft item that an
items table aligns except through its pages (checked in the dry run).

**Checks before integration.** (a) every carried printed page lies in the W unit record's `pages`
or `answer_pages` span for SEC (consistency with the unit records); (b) independent printed
evidence: errata rows of the printed work (err4f3, err4a, err4f5, err4b, ...) whose printed page is
a carried page and whose text names the concept's label or an alias — agreement or contradiction;
(c) for the pf3b records linked from the 7.2.1.4 exercise-semantics sidecar, the linked exercise
number exists in the W exercises table for SEC. Stop test: every one of the 59 ends with at least
one printed locator or a stated reason; (a) has no failure; no contradiction in (b).

## Attempt 1 (2026-12-08)

Dry runs of the four earlier tools on the range first: each covers only its own drafts, the 7.2.1
tool adds v4a but not v4f3 (its records already had v4f3), and all four record the same seven
records as `unknown` for want of a page. `tools/locate.py` composes their carriers into one table
keyed by (printed work, draft, section).

Rescue for the seven records with no content page in the draft they name (`data/term-pages.tsv`):
the pinned drafts fasc0a, fasc0b, fasc2b, fasc5b, fasc5c, fasc6a, fasc7a were fetched afresh and
digest-checked against sources/registry.tsv, rendered with ghostscript and
`research/inventory/v1f1-mmix-draft/tools/pagetext.py` (gitignored cache, not committed), and the
term searched with `research/inventory/missing-concept-records/tools/grep_pages.py`. Folios were
read from the running heads by eye: grep_pages reports pf0a's p.23 as "p7", because pf0a's running
head starts with the chapter number. Nine pages, six of them confirmed by the draft's own index.
The pf7a hits on pp.vi-ix are the preface's foretaste of 7.4.1.2, not 7.2.2.3, so p.81 (index:
"Bad strong component, 81") was used.

`locate.py data/range.txt data/locators.tsv --apply`: 148 decisions on 59 records; 141 printed
section locators added (v4a 60, v4f3 54, v4b 9, v4f5 7, v4f0 3, v4f2 2, v4f6 2, v4f7 2, v4f1 1,
v4f4 1), all provisional; 7 `unknown`, none leaving a record without a printed locator:
pf0a:7 has no carrier into v4a or the v4f2/v4f3/v4f4 chapter-7 stubs, and pf12a:7.4.1.2 /
pf14a:7.5.1 have none into the v4f7 preface excerpts (those are aligned from pf7a, not from
pf12a/pf14a). 12 of the 141 come from the item fallback (pf3b answer pages 52-54 and 64, and the
shared page 25, which lie outside v4a's observed answer segment 55-63 or text segment 0-24 but hold
answers/exercises of 7.2.1.4 aligned in v4a items.tsv).

The validator then reported the inverse lists: the printed units' defines/uses did not name these
concepts. A second hold (`fascicle-inventory--printed-mcr-unit-mirror`, session 7c8ad6bc8ae2) on
the 22 unit files; `research/inventory/unit-concept-backfill/tools/backfill.py --write` added 14
defines and 127 uses entries and mirrored nothing back into concepts. Validator: 0 problems.

Checks (`tools/checks.py`):
(a) `data/check-a.tsv`: 141/141 carried pages inside the unit's pages, exercise_pages or
answer_pages. The first run failed one (bipartite-matching v4f6 p.150) because the check read
only pages and answer_pages; v4f6 keeps exercises in `exercise_pages = "133-184"`. The check was
corrected, not the data.
(b) `data/check-b.tsv`: 12 errata rows of the printed works name one of these concepts (concepts
column or label/alias in the summary) within the same printed section, over 7 locators. Two
agree to the page with an independent printed key: err4f3.textxt:81 at v4f3 p.61
(bulgarian-solitaire, carried 61) and err4f2.textxt:65 at v4f2 p.72 (knights-tour, carried 72,
from a page found in this rescue). The other ten are further occurrences of the concept in the
same section (answers, other text pages); none names another section. No contradiction.
(c) `data/check-c.tsv`: 96 locators of concepts linked from the pf3b 7.2.1.4 exercise-semantics
sidecar; every linked exercise exists in the v4f3/v4a 7.2.1.4 exercises tables; 73 carried pages
are a linked exercise's page or answer page, 23 come from a text occurrence. (a) and (c) share
offsets with the unit records, so they test consistency, not position; (b) is the independent one.

Stop test: every one of the 59 has a printed locator; (a) no failure; (b) no contradiction. Met.
Coverage rerun (`coverage.py`): unlocated in print 107 -> 48, of which 0 have a printed
counterpart; 45 are only in unprinted drafts and 3 have no locator.

## Not done (next steps)

- Second reader: `data/second-reader-sample.tsv`, 20 locators drawn with seed "aa76a5"; read each
  on the pinned draft page and confirm the carrier row (the printed text is not freely available).
- The v4f7 preface prints foretastes of 7.4.1.2 (pp.vi-ix, Algorithm T, Lemma S, Corollary S,
  Theorem T) and 7.5.1 (pp.ix-xi, Algorithm H), aligned from pf7a:7.4.1.2 and pf7a:7.5.1. The 45
  "unprinted" concepts include algorithm-7-4-1-2t, lemma-7-4-1-2s, corollary-7-4-1-2s,
  theorem-7-4-1-2t, algorithm-7-5-1h, theorem-7-5-1h and probably bipartite-matching,
  halls-marriage-theorem, augmenting-path, depth-first-search's pf12a use: they are keyed to the
  later pf12a/pf14a drafts, but the same items are printed in v4f7. An item-level carry
  (pf12a/pf14a item -> pf7a preface item -> v4f7 item) needs an item alignment between the drafts
  first; coverage.py would then count them as printed.
