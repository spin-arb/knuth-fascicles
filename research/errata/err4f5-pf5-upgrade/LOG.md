# Investigation log: errata-resolution--err4f5-pf5-upgrade

Append-only. Acquired 2026-12-08 00:28Z (session 077d5bae3526), paths
`research/errata/err4f5-pf5-upgrade/` and `inventory/errata/err4f5.textxt/`, mechanism
`errata:err4f5.textxt:provisional`. Peer in preference swarm run 20261208T002616Z-793c27
(preference: resolve the remaining errata against freely available drafts). Draws on
research/errata/err4f5-resolution and research/inventory/v4f5-printed-units at 66f125d9c.

## Why this range

errata-resolution--err4f5-resolution (6 Dec) left 44 of its 213 rows `provisional`: changes keyed
only to page and line (formulas, pictures, wording), front matter, preface, index and the page-384
Breaking News additions. Its rule raised a row only when the old wording was found by a plain-phrase
search or a same-numbered item sat near the predicted page; it did not read the mapped draft page
for formula or picture changes. Since then v4f5-printed-units measured all six draft-to-print zone
offsets as `observed` (data/page-zones.tsv), so a page/line head now maps to one draft page.

## Frozen before reading (2026-12-08 00:35Z)

**Range.** The 44 err4f5 rows with `standing = provisional` on origin/master 66f125d9c. The 169
observed rows are out of range.

**Sources.** The vendored `sources/knuth/errata/err4f5.textxt` (digest checked against the
registry); the pinned drafts `fasc5a.ps.gz`, `fasc5b.ps.gz`, `fasc5c.ps.gz` fetched into
`sources/cache/` and digest-checked (all three equal the registry). Conversion: Ghostscript pdfwrite,
pdftotext -layout and -raw; page images where the text layer is ambiguous. Folio = PDF page minus
6 (5a), 5 (5b), 6 (5c), as in err4f5-resolution/tools/draftfind.py. Nothing derived from the drafts
is committed. No other network.

**Rule.** For each row: read the TeX entry (matched by printed key), map its printed page to a draft
folio through the zone offset of page-zones.tsv, read that draft page (and one page either side for
line drift). Raise to `observed` only if (a) the head names a numbered item and the draft prints it
on the mapped page (within 1 folio), or (b) a reading that the entry replaces or amends (a phrase,
a formula fragment, a number, a picture caption) is found on the mapped draft page (within 1
folio). New material with nothing replaced (new exercises, new answers, Breaking News, contents and
copyright pages, index) stays `provisional` unless the draft shows the exact anchor the entry is
attached to (for example the preceding exercise or answer number). Front matter, preface and index
have draft counterparts only if the draft prints them: check, do not assume. Summary, nature, unit
and item are re-read and corrected where wrong; concepts gain an id only for an existing concept
record plainly about the material.

**Accuracy check.** Every changed row re-read against the TeX after editing by a separate script;
`software/validate/validate.py` 0 new problems; vendored file digest unchanged.

**Budget.** This session, lease to 03:28Z; no paid services.

## Attempt 1 (00:40-01:20Z): independent reading of the 44 rows

Pins: fasc5a.ps.gz 81293c62..., fasc5b.ps.gz 0e8695be..., fasc5c.ps.gz 1d0cb9e9..., err4f5.textxt
e7a1b178... (all equal to sources/registry.tsv). Converted with Ghostscript pdfwrite (installed
for this session) and pdftotext -layout/-raw. Each TeX entry was read by printed key; its printed
page was mapped with `tools/draftpage.py` (zone offsets from v4f5-printed-units, all observed) and
the mapped page read in the layout text, with page images (pdftoppm) wherever equation numbers,
tables or pictures mattered: the text layer prints every equation number as "()", and ligatures
(fi) break plain phrase search, which is why err4f5-resolution's `draftfind.py` missed several
replaced readings that are in fact present ("Further simpliﬁcations now arise", "ﬁnd a subset").

Result (`data/verdicts.tsv`, one row per erratum with the rule applied and what was read):
- 31 raised to `observed`: 25 by the replaced reading found on the mapped page (rule b), 6 by the
  named item printed there (rule a: eq. (23), display (9), Table 2, answer 421, Fig. A-5 twice, and
  the answer-416 picture slot on the puzzles-in-the-answers page, one folio from the mapped page).
  Every one lies on the mapped folio except :31 (folios 22-23 for a pages-48-49 entry), :204
  (answer 421 spans 242-243; the head says "originally page 347" = 243) and :213 (254 for 255).
- 13 stay `provisional`, each for a stated reason: no draft counterpart for the printed copyright
  page (:5), preface (:6), contents (:7), the combined index (:215) or MPR exercises/answers 132-134
  (:16, :96; pf5a stops at 131); post-print material with no anchor in any draft (:17, :18, :97,
  :216, :217); printed p.360 maps to the draft index (:214); and a picture replacement whose printed
  line cannot be read off the draft's tiling pictures (:143).
- One concept added: :59 is about Langford pairings minimising Sigma_1 and Sigma_2 (draft folio 48
  says so), so it links `langford-pairs` beside the existing `factoring-an-exact-cover-problem`.
- No unit, item, nature or summary needed correction on re-reading.

Checks: `tools/check.py` re-reads every verdict against the vendored TeX (page) and the zone table
(draft and folio within 1 of the mapped page for rules a and b): 44 verdicts, 0 problems; vendored
digest unchanged; `software/validate/validate.py` 0 problems.
