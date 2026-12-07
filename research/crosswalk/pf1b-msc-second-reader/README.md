# Second reading of the pre-fascicle 1b MSC2020 placements

Investigation `classification-crosswalk--pf1b-msc-second-reader` (7 December 2026). Subject: every
`msc2020` facet on the 44 concept records first defined in `pf1b:7.1.4` (Knuth's free draft of
Section 7.1.4, binary decision diagrams; `sources/registry.tsv:fasc1b.ps.gz`), all placed by
`fascicle-inventory--pf1b-bdd` on 4 December and all `provisional`. The vocabulary notes
(`inventory/vocabularies/msc2020/README.md`) allow a second reader who agrees with a placement,
having checked the class's scope against the authority file, to raise it.

## Rule (frozen before any verdict)

Authority: `MSC_2020.csv` fetched again into the gitignored `sources/cache/` on 2026-12-07,
SHA-256 `f7c889354c202551fe01f89bad2ae95ccadec4c57ac1f6f9de38bbd658d3c78c` (equal to the pin).
Source: `fasc1b.ps.gz` fetched again, SHA-256 equal to the registry pin, read through the
glyph repair, `gs` and `pdftotext -layout` route in `research/inventory/pf1b-bdd/README.md`.

For each facet:

1. **Code**: the code exists in the pinned file and the record's quoted label equals its `text`
   field (mechanical, `tools/second_read.py`).
2. **Scope**: the class heading, its parent headings (two-digit and three-character), and the
   file's own description and cross-references cover the concept's subject as the record's
   located content statements describe it; where a placement turns on what the draft actually
   discusses (complexity framing, costs, applications), the draft page is re-read.
3. **Match strength** follows the vocabulary notes: `broadMatch` for the primary placement,
   `relatedMatch` for a secondary one, `closeMatch` only where class and concept nearly coincide;
   never `exactMatch`.

Verdicts: `agree` (1-3 pass) raises the facet to `observed`, with evidence naming this second
reading; `dispute` (scope fails) leaves it `provisional`, records the reason in the facet's
evidence and in `findings.tsv`, and changes no code; nothing is deleted or added on one reading.
No other field of any record is touched.

Budget: the 44 records and their facets (about 90), one session, at most 3 hours; no network
authority beyond the two pinned files (no OEIS or Wikidata queries).
