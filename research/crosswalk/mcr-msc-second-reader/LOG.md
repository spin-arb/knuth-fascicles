# classification-crosswalk--mcr-msc-second-reader: log

Append-only. Times UTC. Swarm run 20261208T071519Z-68abff, session 5484d0722007.

## 2026-12-08 07:35 frozen before reading

**Range.** The 87 MSC2020 facets that missing-concept-records (#176, master `e668a14d8a`) wrote on
its 55 new concept records (list in `data/concepts.txt`). Every facet is `provisional` with one
reader. These records carry no other facets. Content statements, relations, locators and unit
records are outside this investigation; a content error noticed while reading is listed, not fixed.

**Sources.** `MSC_2020.csv` from msc2020.org (pin f7c88935…) and the drafts the records cite:
fasc1a, fasc2b, fasc3a, fasc3b, fasc4a, fasc5c, fasc7a, fasc9b, each fetched from its
sources/registry.tsv URL and digest-checked against the row. Rendered locally (ghostscript
pdfwrite, then `research/inventory/v1f1-mmix-draft/tools/pagetext.py`) as a reading aid, not
committed; folios found with `research/inventory/missing-concept-records/tools/grep_pages.py`.

**Rule** (the MSC part of research/crosswalk/mpr-facets-second-reader's rule, with the convention
of inventory/vocabularies/msc2020/README.md that a concept is narrower than its MSC class):
- A facet goes from `provisional` to `observed` only if (a) its code and label are found by this
  reader in the pinned MSC_2020.csv, (b) a page of the draft that this reader cites says what the
  placement assumes about the concept, and (c) this reader agrees with the code and the match
  strength after reading that page.
- The evidence string then names the checked file and the page, and keeps the words "match
  strength is a classification judgement".
- A disagreement corrects the match or code and leaves the facet `provisional`; a facet whose basis
  is not on the pages stays `provisional` with a note.
- A new facet is written only from a code verified in the pinned file and is `provisional`.
- Nothing is guessed; what cannot be checked stays as it is and is listed.
- Before integration, all written facets are re-checked by script against the authority file.

**Budget.** About two and a half hours of reading inside the hold (until 11:25Z); no web lookups
beyond the pinned files.
