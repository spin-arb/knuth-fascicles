# err1f1: the provisional rows settled from page images of the free MMIX draft

Investigation `errata-resolution--err1f1-draft-images` (8 December 2026). errata-resolution--err1f1
left 11 of its 110 rows `provisional` because its text probe could not run (an insertion, a layout
fix) or the extracted text lost the symbol in question. The free 2004 draft `fasc1.ps.gz` shares
the 2005 printing's pagination (research/inventory/v1f1-mmix-draft), so each row was read on the
same-numbered draft folio from page images. **8 rows rose to `observed`; 3 stay provisional**
because the draft cannot show what they correct. err1f1 is now 107 of 110 observed (was 99).

| product | content |
|---|---|
| `inventory/errata/err1f1.textxt/*.tsv` | standing column of 8 rows only |
| `data/verdicts.tsv` | per row: rule, draft folio, what was read there, resulting standing |
| `tools/apply.py` | applies the verdicts' standing to the TSVs, nothing else (idempotent) |
| `tools/check.py` | re-checks the vendored file's pin and every verdict against the inventory (11/11) |

Remaining provisional: `err1f1.textxt:5` (a line added after line 6 of the copyright page; the
draft's copyright page is its own 1999-dated one, so the printed line count is not available),
`:11` and `:73` (page-imposition and page-number placement faults of the 2017 printing, which no
draft can show). They need the printed fascicle; no free copy is known.

Method, rule and accounting: [`LOG.md`](LOG.md). Statements: [`findings.tsv`](findings.tsv).
Rebuild: fetch `fasc1.ps.gz` into `sources/cache/`, check its digest against `sources/registry.tsv`,
`gunzip -k`, `gs -sDEVICE=pdfwrite -o fasc1.pdf fasc1.ps`, `pdftoppm -r 150 -png` (PDF page =
draft index + 1; folio map from `research/inventory/v1f1-mmix-draft/tools/pagetext.py`: folio n of
the main text is PDF page n + 5). Then, from the repository root,
`python3 -I research/errata/err1f1-draft-images/tools/apply.py research/errata/err1f1-draft-images/data/verdicts.tsv inventory/errata/err1f1.textxt`
and `python3 -I research/errata/err1f1-draft-images/tools/check.py`.
