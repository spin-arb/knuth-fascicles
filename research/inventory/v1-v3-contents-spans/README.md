# fascicle-inventory--v1-v3-contents-spans

Companion of [errata-resolution--v1-v3-contents-units](../../errata/v1-v3-contents-units/README.md),
which pins the free scanned contents pages of Volumes 1-3 and their start-page tables.
`tools/units.py` gives every listed entry a unit record in `inventory/units/v1/`, `v2/`, `v3/`:
title, parent and printed span (start page to the start of the next entry outside it; that end
page is shared unless the next entry is a chapter, the Answers, an appendix or the index). 47
records were created (chapters, section introductions, sections with no Appendix C items, and the
Answers, appendices and index of Volumes 2-3); 100 existing records gained title, parent and
pages where they were `unknown`, the scan in `evidence` and one appended sentence in `notes`.
Nothing else in an existing record changed. Item lists, exercise counts and defines/uses remain
what Appendix C gave or unknown. Run from the repository root: `python3 -I research/inventory/v1-v3-contents-spans/tools/units.py`
(idempotent).
