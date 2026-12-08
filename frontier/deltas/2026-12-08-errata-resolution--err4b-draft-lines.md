claim: errata-resolution--err4b-draft-lines
by: claude-code
outcome: done
evidence: research/errata/err4b-draft-lines/{README.md,LOG.md,findings.tsv,data/verdicts.tsv,tools/}; inventory/errata/err4b.textxt/; frontier/surface.tsv row v4b; sources/registry.tsv fasc5a-c, fasc6a, err4b.textxt (digests match)

**What was asked:** take one, preferring to resolve the remaining errata against freely available drafts. err4b's one recorded obstruction was its 66 rows located only by a Volume 4B page and line, unchecked for want of the book; v4b-printed-units had since measured the per-section offsets that carry a 4B page onto a pf5/pf6 draft folio.
**What I found:** 46 of the 66 lines are on their mapped draft page. 43 are confirmed at or near the stated line, 38 of them exactly, so on these pages the hardcover keeps the drafts' line breaks as well as their page breaks. 3 more are found on the page: one head counts from a table, one names a theorem, and :8's Digges epigraph is pf5a's front page vi, which places 4B page xiv. 21 lines fall inside a numbered answer or exercise, and their items now name it. Each matches the v4b sidecar's page extent. 20 rows have no counterpart: the preface, contents, MPR answers past the draft's 131, Appendices B-E, the index, and one reference added after pf5c.
**What changed:** inventory/errata/err4b.textxt/: 21 items, and :8's standing from provisional to observed. err4b is now 238 observed and 2 provisional. Also surface row v4b's errata column, and the new research/errata/err4b-draft-lines/.
**What's next:** :77 and :78 could carry alg-C and thm-J items. The 20 unmatched rows need the printed 4B. Other provisional blocks with free drafts are err4a (36 rows) and all4a-pre (203). err4b still has no second reader.
**Caveats:** lines were counted on pdftotext layout text, without the running head, the draft footer and margin-only lines, and :199 was read on a page image. err4b-resolution's build_rows.py would undo these changes, so rerun this investigation's apply.py after any rebuild.
**Incidents:** none
**Utility:** 2 | this clears err4b's recorded hardcover obstruction for every row that a free draft can reach, and ties 21 more rows to numbered items.
