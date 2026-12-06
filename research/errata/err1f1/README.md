# errata-resolution--err1f1: every entry of Knuth's Volume 1 Fascicle 1 (MMIX) errata, resolved

**Question.** Resolve every entry of `sources/knuth/errata/err1f1.textxt` (errata to Volume 1
Fascicle 1, *MMIX*, 2005; the file is still being updated, last entry 2024) into
`inventory/errata/err1f1.textxt/` rows: located by unit and item, classified, linked to concept
records where one exists, summarised in our own words.

**Frozen rule and budget (set before reading the entries).** Source: the vendored file, SHA-256
checked against `sources/registry.tsv:err1f1.textxt` (`tools/build_rows.py` asserts it). Every
entry except Knuth's four page-0.666 worked examples gets exactly one row. Location comes from
the head's page and the page map of `research/inventory/v1f1-mmix-draft` (draft pagination agrees
with the 2005 printing on all 38 earlier-tested locators). A row is `observed` when a short probe
string from the entry's old text occurs on the same page of the rendered free 2004 draft
(`data/probe-check.tsv`) or the head's exercise/answer/step/program-line locator was tested in
`research/inventory/v1f1-mmix-draft/data/errata-pagecheck.tsv`; otherwise `provisional`
(typically a text change to a page the draft does not carry, or an insertion). Check before
integration: an independent re-parse of every head agrees on kind, page and date; a seeded
20-row re-read against the TeX. Budget: one session.

## Result

114 heads: ordinals 1-4 are the worked examples, so **110 rows**: 30 bugs, 54 amendments,
26 improvements, no plans. Units: 1.3.1´ 37, 1.4.3´ 27, 1.3.2´ 26, 1.4.1´ 9, 1.4.2´ 2, 1.3.3´ 1,
and 8 at work level (preface, page 1, index). Natures: wording 29, program 17, notation 15,
typo 12, math 10, new-text 7, cross-ref 6, history 4, figure 3, answer 2, table 2, exercise 1,
index 1, bibliography 1. 13 rows link a concept record (the bitwise operator symbol change
touches 11); the rest link none because MMIX, MMIXAL and its instructions have no concept
records yet.

Files by printed page: `pii-51.tsv` 50, `p52-93.tsv` 31, `p94-126.tsv` 28, `p127-134.tsv` 1.

**Standing.** 99 rows `observed`, 11 `provisional` (no probe possible: an insertion or a page
layout fix, or the draft's extracted text did not contain the probe).
**Incorporation.** The file itself states no destination volume; the `incorporated` column is
`unknown` except two rows whose heads say 'first printing' or '2017 printing'. MMIX moved to
Volume 1's third edition, but that is not established here from free sources.

## Checks

Vendored file matches its pin. Independent re-parse of all 114 heads (own regex): 0 mismatches
in kind, page or date. Probe check: 62 probes, 0 misses after removing 5 weak or failing ones.
Seeded re-read (seed 20261206) of rows 7, 12, 13, 36, 39, 44, 45, 49, 54, 63, 64, 74, 81, 86, 88,
99, 101, 108, 109, 111 against the TeX bodies: 20/20 agree on location and kind; one summary
(row 49) was reworded because it claimed more than the body shows. Author's check, not a second
reader's.

Reproduce: fetch `fasc1.ps.gz` per `research/inventory/v1f1-mmix-draft/README.md` to
`sources/cache/`, render with `gs` and `pagetext.py` to `sources/cache/fasc1.pages.json`, then
`python3 -I research/errata/err1f1/tools/build_rows.py`.
