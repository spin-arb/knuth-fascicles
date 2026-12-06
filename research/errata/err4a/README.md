# errata-resolution--err4a: every entry of Knuth's Volume 4A errata (after 2021), resolved

**Question.** Resolve every entry of `sources/knuth/errata/err4a.textxt` (changes to the Volume 4A
hardcover, kept since its 2022 printing; the earlier list `all4a-pre.ps` is not covered) into
`inventory/errata/err4a.textxt/` rows: located, classified, linked, summarised in our own words.

**Frozen rule and budget (set before reading the entries).** Source: the vendored file, SHA-256
`31d42478...1e3c` (= `sources/registry.tsv:err4a.textxt`), all pages. One row per entry except the
four page-0.666 worked examples. Located = unit and item, or a page locator with the reason;
classified = kind from the macro, nature from the schema vocabulary; linked = existing concept ids
or `none`; summarised without transcribing. Allowed evidence: the vendored file; the free
publisher sample of Volume 4A front matter (contents with section start pages, below); existing
inventory records (cross-references to units and concepts already recorded for the pre-fascicles
and err4f2 rows). Check before integration: an independent re-parse of every head agrees on kind,
page and date; a re-read of 20 random rows against the TeX agrees on location and kind. Budget: one
session.

## Evidence for page-to-section location

Text pages: the Contents of the Volume 4A sample pages, pinned in `data/sources.tsv`
(`9780201038040_v4A_pages_i-16.pdf`, SHA-256 `41b5b84a...ed8a2`): 7 (Chapter 7 opening) p.1;
7.1.1 p.47; 7.1.2 p.96; 7.1.3 p.133; 7.1.4 p.202; 7.2.1.1 p.281; 7.2.1.2 p.319; 7.2.1.3 p.355;
7.2.1.4 p.390; 7.2.1.5 p.415; 7.2.1.6 p.440; 7.2.1.7 p.486; Answers p.514; Appendices A-D p.818,
822, 828, 830; Index p.834. Preface starts p.v, Notes on the Exercises p.xi. Rows on those pages are
`observed`.

Answer pages: the contents give only the start of the Answers (p.514), not each section's answers.
Section is inferred from (a) answer numbers restarting at 1 between sections, (b) exercises that the
errata themselves amend in text pages whose section is known (answer 11 p.562 = 7.1.2: the pf0c unit
records Algorithm U inside answer 11; answers 45 p.627 and 206 p.662 = 7.1.4 through exercises 45
and 206 on p.262 and p.274; answer 110 p.746 = 7.2.1.3 through exercise 110 p.389; answers 122-123
p.810 = 7.2.1.6 through exercise 122 p.484; answer 27 p.707 = 7.2.1.2 through the alphametic
concept, whose recorded occurrence is v4f2 7.2.1.2 answer 27; answer 71 p.738 = 7.2.1.3 through
Theorem K), which are `observed`; the rest are bracketed between those anchors by numbering and
topic and recorded `provisional`.

## Result

98 rows (102 heads, 4 worked examples): 23 bugs, 58 amendments, 17 improvements, no plans. 62 rows
`observed`, 36 `provisional` (all in the answers region). Rows by file: `pv-280.tsv` 26,
`p281-513.tsv` 18, `p514-817.tsv` 46, `p818-834.tsv` 8. 26 of 98 rows link a concept record; the rest
have no record yet for their subject. Incorporation into later printings is `unknown` per row (the
file says only that most corrections are already in recent printings).
Reproduce: `python3 research/errata/err4a/tools/build_rows.py` from the repository root.
