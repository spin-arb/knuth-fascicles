# errata-resolution--archival-edition-changes: the archival edition-change files are errata to the earlier editions

**Question.** Knuth's archival lists `err1-2e.ps.gz`, `err2-2e.ps.gz` and `err3-1e.ps.gz` had no
row set, and the coverage synthesis (research/synthesis/coverage-feda89, C5) left open whether they
are errata to a printed edition (in scope) or a description of the next edition. Decide from their
own text, and record what follows for rows. Idea claim `errata-v2-v3-earlier-changes`, mechanism
`errata:archival-edition-changes`.

**Rule and budget:** [LOG.md](LOG.md), frozen at 06:35Z before any entry body beyond page 4 of
err3-1e was read: D1 the file says it applies to printed copies of edition E; D2 its heads are keyed
to E's pages (against a free contents of E where one exists, otherwise internal tests); D3 they are
dated, marked changes (bug, amendment, plan).

## Decision

**All three are errata to a printed earlier edition, and in scope:** err1-2e to Volume 1, 2nd
edition; err2-2e to Volume 2, 2nd edition (copies printed since January 1981); err3-1e to Volume 3,
1st edition (copies printed since March 1975). Each is a transcript of Knuth's notes in his own copy,
1975 to 1997/98, with paid-bug dates, and each also records the changes behind the next edition;
their 54 plans (17 / 18 / 19) are next-edition intentions and keep `kind = plan`, as in every other
list. Nothing in them is keyed to next-edition pages.

| file | heads | entries | bug | amendment | plan | dates | D1 | D2 | D3 |
|---|---|---|---|---|---|---|---|---|---|
| err1-2e | 510 | 507 | 111 | 379 | 17 | 1975-03-03 .. 1997-04-20 | yes | internal + two named answers off 3e pages | yes |
| err2-2e | 728 | 725 | 215 | 492 | 18 | 1976-05-14 .. 1997-07-31 | yes | 2e contents: 200/200 answer heads in its Answers, 32 before 3e's | yes |
| err3-1e | 708 | 705 | 171 | 515 | 19 | 1975-02-07 .. 1998-02-24 | yes | internal; 20/216 answer heads before 2e's Answers | yes |

Heads come from the all1-prepre extractor, unchanged; entries exclude the three worked examples
(the first three ordinals: err2-2e has a real entry on page 666). Counts re-derived independently
from the layout text: lines ending in a date give 510 / 727 / 707, and both differences are heads
whose date poppler moved (err2-2e p.258, err3-1e p.243). Details and the D2 readings: LOG.md and
[data/decide.out](data/decide.out).

## What follows for rows (for the investigations that resolve these files)

- **Work ids** for the earlier editions, in the schema's form `[a-z0-9]+`: `v1e2`, `v2e2`, `v3e1`.
  A row's `work` and `page` are the earlier edition's; its `unit` is `v2e2:<section>` and so on.
  These editions are different units from the current ones (inventory/README.md: pages and
  numbering changed), so no row is placed in a current-edition unit by page.
- **Volume 2, 2nd edition, has a free pagination source:** the contents scan pinned as
  `v2e2-contents-scan` ([data/contents-v2e2.tsv](data/contents-v2e2.tsv), 45 entries). Its section
  numbers and titles match the 3rd edition's contents one for one (research/errata/
  v1-v3-contents-units/data/contents-v2.tsv; the 3rd edition adds only Appendix C); every start
  page after p.1 is earlier in the 2nd edition. So err2-2e can be resolved by the contents-span rules R1-R3 of
  v1-v3-contents-units with units `v2e2:<section>`, and joined to `v2:<section>` by section number.
- **Volume 1, 2nd edition, and Volume 3, 1st edition, have no free pagination source found** (GVK
  union catalogue: enrichment scans for no 1968-1981 Volume 1 record and no 1973-1978 Volume 3
  record). Their rows can be located only where an entry names its section or exercise (answer
  heads often do: "exercise 1.2.2-3"), by an anchor-and-order rule like rule S of
  all1-prepre-resolution, or `unknown` with that reason.
- **`incorporated`:** err1-2e's introduction implies its listed changes went into the 3rd edition
  (it calls the 3rd edition's other changes "additional"): `v1 3rd ed.` at `provisional` for bugs
  and amendments. err2-2e and err3-1e do not say so: `unknown` until a row is checked against the
  next edition. Plans: `unknown`, except where a free source settles one; err3-1e's plan for new
  Sections 6.2.5 and 6.6 (p.x) was not carried out in the 2nd edition, whose contents end
  Chapter 6 at 6.5 (`not incorporated`, observed in v3-contents-scan).

## Findings for others

- 1,937 entries in total (507 + 725 + 705), each larger than any current-edition list; err2-2e is
  the most tractable (full section pagination).
- The extractor's `improvement` test (head P narrower than 7.0pt) never fires here: these lists
  predate the improvement level. Their heads have two P widths (7.8pt in the text, 7.2pt on most
  answer pages), so width is not a kind signal in these files.
- The `\improvepage` kind is absent from all three; kinds are bug / amendment / plan only.

## Handoff

Resolve err2-2e by sections (next row `err2-2e.ps.gz:4`, p.v), then err3-1e and err1-2e by named
anchors; also look for free contents of Volume 1 (2nd ed.) and Volume 3 (1st ed.) in other
catalogues (DNB, SWB, HEBIS, Library of Congress tables of contents). Heads tables for all three:
`data/<file>.heads.tsv`.

## Rebuild

From the repository root, after fetching and digest-checking the three files into
`sources/cache/`: `zcat F.ps.gz > F.ps; gs -q -dNOPAUSE -dBATCH -sDEVICE=pdfwrite
-sOutputFile=sources/cache/F.pdf F.ps; pdftotext -layout sources/cache/F.pdf
sources/cache/F.layout.txt`, then
`python3 -I research/errata/all1-prepre-resolution/tools/heads.py sources/cache/F.pdf --tsv
research/errata/archival-edition-changes/data/F.heads.tsv` and
`python3 -I research/errata/archival-edition-changes/tools/decide.py`.
