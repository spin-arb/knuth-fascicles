# errata-resolution--err4f5-resolution: every entry of Knuth's Volume 4 Fascicle 5 errata, resolved

**Question.** Resolve every entry of `sources/knuth/errata/err4f5.textxt` (errata to Volume 4
Fascicle 5, *Mathematical preliminaries redux; introduction to backtracking; dancing links*, 2019;
closed 2022, folded into Volume 4B) into `inventory/errata/err4f5.textxt/` rows: located, classified,
linked to existing concept records, summarised in our own words. A first pass on an errata file at
0% (owner direction on coverage balance, 6 December 2026; launch preference for 0% files 5, 6, 7, 4B).

**Frozen rule and budget (set 2026-12-06T22:20Z, before reading the entry bodies).** Source: the
vendored file, SHA-256 `e7a1b178...2cb6` (= `sources/registry.tsv:err4f5.textxt`), all pages. Every
entry gets exactly one row except Knuth's worked examples on page 0.666 (ordinals 1-4). Each row is
located (unit and item, or `unknown` with the reason), classified (kind from the macro; nature from
the schema vocabulary), linked (existing concept ids, or `none`) and summarised without transcribing
the change. Allowed evidence: the vendored file; the free alpha-test drafts pf5a, pf5b, pf5c
(digest-checked against the registry, rendered with Ghostscript to text) and the existing pf5a-c
unit and exercise records. Standing `observed` only where the head names a numbered item whose
draft counterpart is identified, or the pre-correction wording is found in the draft at the page
the offset predicts; otherwise `provisional`. Check before integration: an independent re-parse of
every head agrees on kind, page and date; a re-read of 20 rows (seeded draw) against the TeX agrees
on location and kind. Budget: one session (about 3 hours of lease).
