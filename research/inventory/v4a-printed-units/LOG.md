# LOG: fascicle-inventory--v4a-printed-units

- 2026-12-07T21:15:10Z acquired (lease to 2026-12-08T03:15:10Z, session ece9c37bb2cb); v4a was the only printed row at 0% (surface.tsv at f900b2a).
- drafts fasc0a-fasc4b fetched: sha256 equal to the registry; Ghostscript installed, rendered (folio = PDF page minus 10/4/6/5/8/4/4/4/5/6/5 for 0a 0b 0c 1a 1b 2a 2b 3a 3b 4a 4b, from the running heads).
- publisher sample re-fetched: sha256 41b5b84a...ed8a2, equal to err4a's pin; contents start pages read; it holds printed pages 1-16 of Chapter 7.
- rule frozen in README.md before any errata anchor was compared with a draft.
- 21:3xZ rule addition before any comparison: figure numbers run through all of Chapter 7 and were renumbered between the 7.2.1.x drafts and 4A (err rows name 7.2.1.6 figures 61-62; pf4a's are 36-42), so a figure number is not an identity: figure rows are recorded as anchors of kind `fig` with verdict `fig-not-identity` and never enter a segment. Per-section numbers (exercises, answers, equations, tables, lettered algorithms/theorems) are matched by number and tested by the offsets.
- align.py first run: 316 anchors in span, none out of span or out of order; one text offset per section. Two fixes: (1) an item named by an in-span row is observed on the named page (the first draft had compared it with a neighbouring segment's prediction at split folios and called 12 answers divergences); (2) algorithm rows whose draft record lacks the letter are anchored by the step label in the rendered draft (alg-I of 7.1.1 = pf0b Subroutine I; alg-W of 7.2.1.1 = an unlettered pf2a procedure); 319 in span.
- section7_pages.py: pp.2-16 = pf0a folios 2-16, first and last lines.
- build_units.py; validate 0 problems.
- check20.py first run 16/20 (two split-folio answers given one page by the record); align.py now gives split folios both pages; second run 18/20, remaining two explained in README.
- site build, zensical --strict, --post, check_site, exposure, find.test 30/30 locally.
