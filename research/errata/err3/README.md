# errata-resolution--err3: every entry of Knuth's Volume 3 errata

**Question.** Resolve every entry of `sources/knuth/errata/err3.textxt` (errata to Volume 3,
*Sorting and Searching*, 2nd ed., changes since 2021) into `inventory/errata/err3.textxt/` rows:
classified, summarised in our own words, and located in the units that exist.

**Frozen rule and budget (set before reading).** Source: the vendored file, SHA-256 `1f91ba76...a5cb`
(= `sources/registry.tsv:err3.textxt`; `tools/build_rows.py` asserts it). One row per entry except the
four page-0.666 worked examples. Kind from the macro, nature from the schema vocabulary. **Location rule:**
a row gets a section unit only when (a) its page lies inside the first-to-last page span of one section's
items on the Appendix C index sheet (`inventory/units/v3/`), or (b) the entry names the section or item
itself, or (c) the page matches a single indexed item. Otherwise the unit is `v3` (work level) with a
page/line item locator: Volume 3 section spans are not established, and no free page-to-section table
was found (informit sample pages: 404). Where the index sheet makes a section likely but not certain,
the row is `provisional`. Budget: one session.

## Result

55 rows (59 heads; ordinals 1-4 are the page-0.666 worked examples): 24 bugs, 19 amendments,
12 improvements, no plans. Zones: pp.46-251 (14), 252-583 (15), answers 584-700 (19), 701-759 (7).
Units: 21 rows in a section (17 `observed`; 4 provisional: the 5.1.4, 6.2.2 and 6.3 placements resting on a page match), 34 at work level `v3` for want of a section span.
Standing: 19 observed, 36 provisional. Concepts: one link (`optimum-binary-search-tree`, p.711);
the other 54 rows link none (no Volume 3 concept layer yet beyond the weighted-search slice).

**Incorporation.** The file says most corrections "have already been made in recent printings"; rows
dated before 2025 carry `recent printings (file note)`, 2025-2026 rows `unknown`, three rows
(17, 30, 50) say themselves which printings were affected. The file's trailing note says the next
printing is the 52nd; its index lines carry per-printing tags (48th-52nd) that could date incorporation
for the index entries only.

**Findings worth keeping.** Entry 27's head says "Program P" on pp.493-494 while the index sheet puts
Program 6.3T there: the row locates the page-matched item and says so. Entry 58 changes the Appendix C
"Where defined" column itself (pp.752-756). The file's trailer lists "not mentioned above" changes
(unnumbered pages) that are not entries and get no rows.

**Checks (author's, not a second reader).** An independent regex re-parse of all 55 heads agrees on
kind, page and date (0 mismatches); validator: 0 problems. Rows were written against the TeX body of each entry.

**Next lever.** A free page-to-section table for Volume 3 would upgrade 34 work-level rows to units
(the Appendix C sheet is incomplete for sections without algorithms: 5.1.3, 5.3.1, 5.4.7, 5.4.10, 5.5).
