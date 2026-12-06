# errata-resolution--err2: every entry of Knuth's Volume 2 errata (after 2021), resolved

**Question.** Resolve every entry of `sources/knuth/errata/err2.textxt` (changes to Volume 2,
*Seminumerical Algorithms*, 3rd edition, since 2022) into `inventory/errata/err2.textxt/` rows:
located (unit and item, or `unknown` with the reason), classified, linked to concept records
where one exists, summarised in our own words.

**Frozen rule and budget (set before reading the entries).** Source: the vendored file, SHA-256
`8faa2156...1962e` (= `sources/registry.tsv:err2.textxt`). Every entry gets exactly one row except
Knuth's worked examples on page 0.666. Volume 2 has no free page-faithful copy, so location rests
on two things only: the head's own words (page, "exercise N", "Lemma H", "step D3") and the
printed pages of the Appendix C index sheet (`research/inventory/initial-research-surface/data/
appc-index.tsv`), which bracket each section's pages. A row is `observed` only when its page lies
inside the index-page range of the section it is assigned to, or its head names the item; any
assignment resting on position or subject matter alone is `provisional`; where two sections are
possible it is `unit = unknown` with the page locator. No section's page span is asserted.
Check before integration: independent re-parse of every head; seeded manual re-read of 20 rows.
Budget: one session.

## Result

115 entry heads: ordinals 1-4 are the worked examples on page 0.666, so **111 rows**: 30 bugs,
66 amendments, 15 improvements, no plans. 33 rows `observed`, 78 `provisional`; 91 rows are
assigned a section unit, 20 are `unknown` (answers pages without a section anchor, the answers
chapter's front matter, appendices and index; page locators used).
Rows by zone (`inventory/errata/err2.textxt/`): pp3-190 (chapter 3) 20; pp198-330 31; pp354-505 18;
pp537-737 (answers, appendices, index) 42. Natures: math 25, bibliography 18, wording 15,
new-text 13, history 9, notation 8, exercise 6, cross-ref 4, typo 4, index 4, answer 2, table 1,
new-exercise 1, algorithm 1. 11 rows link existing concept records (the May 2026 division
estimates, Welford statistics and rounding, gcd); 29 rows name an unrecorded target in
`data/annotations.psv` (addition chains, Mersenne primes, tensor border rank, generator potency ...).

**Incorporation** is `unknown (file note: most already made in recent printings)` for every row:
the file's own banner says most corrections are in recent printings and it ends "The next
printing will be the 52nd", but it does not tie entries to printings.

**Checks.** The vendored file matches its pin (`tools/build_rows.py` asserts it). Independent
re-parse of all 111 heads with a separate regex: 0 mismatches in kind, page or date. Manual
re-read of 20 rows drawn with seed 20261206 (7, 12, 13, 36, 39, 44, 45, 49, 54, 63, 74, 81, 86,
88, 99, 101, 108, 109, 111, 115) against the TeX: location and kind agree for all 20; two
summaries and one item locator were sharpened (rows 12, 101). Author's check, not a second reader's.
