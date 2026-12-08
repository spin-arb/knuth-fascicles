# errata-resolution--err1f1-draft-images: log

## Question

Which of the 11 provisional err1f1 rows can be raised to observed by reading the replaced text or
anchor on page images of the free 2004 MMIX draft (fasc1.ps.gz), whose pagination agrees with the
2005 printing; which stay provisional and why?

## Rule (adopted at acquisition, before reading; written down here after the reading)

The frozen rule of errata-resolution--err4f7-pf7a-upgrade (its LOG.md), with pf7a replaced by
fasc1 and the identity map printed page = draft folio (research/inventory/v1f1-mmix-draft: 38 of 38
tested locators agree). Range: the 11 err1f1 rows with `standing = provisional` on origin/master
8f8b6a9753. Sources: the vendored `sources/knuth/errata/err1f1.textxt` (digest checked by
`tools/check.py`), `fasc1.ps.gz` fetched and digest-checked (7df3c023..., equal to the registry),
Ghostscript pdfwrite, the v1f1-mmix-draft `pagetext.py` folio map, and `pdftoppm` page images at
90 and 150 dpi. Nothing derived from the draft is committed. Raise to `observed` only if (a) the
named item is printed on the mapped folio, or (b) a reading the entry replaces is found there at
the stated line; new material with nothing replaced stays `provisional` unless the draft prints the
exact anchor it attaches to (rule `anchor`). A correction to a printing fault the draft does not
share stays `provisional`. Budget: this session, lease to 07:02Z, no paid services.

## Attempt 1 (03:00-03:20Z): reading the 11 rows

Result (`data/verdicts.tsv`): 8 raised, 3 provisional.

- Rule b (4): :29 folio 14 lines -18..-7 hold the ORH..ANDNL bullets with exactly the eight old
  and/or symbols the entry counts; :57 folio 54 line -8 is display (6) with n in typewriter type;
  :71 folio 82 line 6 has 'f and #40' with the old symbol; :84 folio 91 line 4 has 'location #90'.
  Line counts by eye on the page images, counting display lines and continuation lines of the
  bullet list, not the running head.
- Rule a (2): :106 folio 113 carries the end of answer 34 of 1.3.2' before SECTION 1.4.1'. The
  reading it corrects ('delay' for 'delta') is not in the draft at all: it is in Knuth's own
  replacement answer 34 (err1f1 entry 1f1.111, dated 11.06.04) in the vendored file, which this row
  corrects. :114 folio 127 opens the Index and Glossary.
- Rule anchor (2): :10 folio v ends the preface with the closing quotation that the news note goes
  before. :39 folio 29 is in 1.3.2' and its last paragraphs discuss Program M's line 06 and
  location #100, the subject of the bracketed note added as the page's bottom two lines; the page
  bottom is the anchor. This is the weakest raise: it rests on page agreement plus topic.
- Provisional (3): :5 (copyright page line count; the draft's copyright page is 1999-dated and
  differs), :11 and :73 (2017-printing imposition and page-number faults).

Checks: `tools/apply.py` applied 11 verdicts (8 changed); `tools/check.py` 11/11 agree;
`software/validate/validate.py` 0 problems. Author's check, not a second reader's.
