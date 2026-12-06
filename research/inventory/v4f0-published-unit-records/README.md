# fascicle-inventory--v4f0-published-unit-records

**Question.** Which sections, algorithms, theorems and exercise ranges of the printed Volume 4
Fascicle 0 (2008; sections 7-7.1.2) can be located, using the pinned pre-fascicle drafts pf0a, pf0b,
pf0c and the page keys of `sources/knuth/errata/err4f0.textxt`, with every page, count or item not
established by a pinned source left `unknown`?

**Frozen rule and budget (set before reading).** Sources: the three vendored drafts (digests in
`sources/registry.tsv`, re-checked after download) rendered locally with Ghostscript and pdftotext
(a reading aid; the pinned PostScript stays the cited source), and err4f0.textxt. The printed
fascicle is not freely available and was not read. Completeness rule: a unit record for each section
the drafts and errata jointly show (7, 7.1.1, 7.1.2; the 7.1 opening is part of 7.1.1's draft);
printed page spans are given only where an anchor ties a printed page to a draft page, as lower and
upper bounds with standing `provisional`; item lists (algorithms, theorems, counts) are *not*
restated from the drafts into the printed unit, because the draft-to-print correspondence of items is
not established beyond the anchors; the units point at the draft records instead. Check: every anchor
in `data/page-zones.tsv` was read in the rendered draft text. Budget: one session.

## Result

Eight page zones of the printed fascicle (pp. 1-200 plus the index changes from 201) tied to draft
pages by thirteen anchors, with a constant offset per zone (zone 3 and 6 drift by 1 within the zone;
page 8 sits 3 pages from its zone offset). The 95 errata entries distribute across the zones as in
`data/errata-zone-counts.tsv` (30 bugs, 44 amendments, 21 improvements). Notable structural
observations, all `provisional` until the printed text is read:

- The printed fascicle carries Section 7's introduction with 133+ exercises (rated exercises at
  pp.36-44, answer 133 at p.150), which no `inventory/units/pf0a/` record yet covers: pf0a has no unit
  records, so the Section 7 unit here is the first inventory of that text.
- Zone offsets show 7.1.1 starting on p.47 and its 133 exercises' answers occupying roughly pp.156-180.
- The step U6 replacement at p.182 locates Algorithm U (the answer to 7.1.2 exercise 11) in print.

Not done (recorded as unknown, not guessed): exact printed spans of each section's text vs exercises,
printed algorithm/theorem lettering and counts where they differ from the drafts, the index sheets,
and the resolution of the 95 errata rows (the `errata-resolution` programme's range).
