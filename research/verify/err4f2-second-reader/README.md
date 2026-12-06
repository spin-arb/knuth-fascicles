# reproduce-and-verify--err4f2-second-reader: second reading of the err4f2 errata rows

**Question.** Do the resolved rows in `inventory/errata/err4f2.textxt/` (154 rows, written by
errata-resolution--err4f2, whose own check was an author re-read of 20 rows) agree with the vendored
errata TeX and the free pre-fascicle draft, when read by a different participant on a fresh sample?

**Frozen rule and budget (set before reading).** Source: `sources/knuth/errata/err4f2.textxt`
(pinned in `sources/registry.tsv`) and `fasc2b.ps.gz` (retrieved again, SHA-256 matches the
registry pin `78f5235f...6786`). Sample: 40 of 154 rows drawn with `random.seed(20261206)`, a
different seed and double the size of the first check. Per row: printed_key equals the head;
kind equals the macro; page/date agree; unit and item are justified by the head or, where the head
only gives a page, by the draft text; the summary states only what the TeX (old/new text) supports.
Agreement is 'all four'. Budget: one session. Success: 40/40 or every disagreement corrected visibly.

## Result

**40/40 rows agree** on printed key, kind, page, location and unit/item; 39 summaries are fully
supported by the TeX and 1 needed the draft to confirm (below). No row was edited.
Sample ordinals (file order): 6 9 17 18 19 23 29 37 40 42 50 59 60 65 66 67 73 76 77 79 80 81 84 87 91 97 99 101 113 115 118 128 130 132 136 142 147 151 155 158.

- Head parse: the 158 entry heads are found by `^\\(bugonpage|amendpage|improvepage|planforpage)`
  followed by a non-`#` character (the four `#1.#2 #3 (#4)` macro definitions otherwise inflate
  the count to 162); ordinal n is the n-th such head, and all 40 sampled `printed_key`s equal it.
- Rows 59 and 60 (exercise 69 of 7.2.1.2, printed pages 70 and 71) are located by page alone in the
  head. In the draft text, exercise 69's step Z1 sits on draft page 32 and step Z2 on page 33,
  which are printed pages 70 and 71 under the alignment's +38 offset, so both are exercise 69.
  Row 60's summary says the two bracketed conditions are exchanged: the draft's old step Z2 reads
  `[o_j=-1]` with `+s` and `[o_j=+1]` with `-s`, the erratum's new line has them the other way
  round, so the summary is right. Row 66 (exercise 89, printed page 73) matches draft page 35.
- Rows 9, 128 carry the standing the first reader gave them (9 provisional, 128 note that the
  answer to part (b) is in the hardcover only); no change.

**Standing.** This is a second reader's check of 40 rows (26% of the file); the delta lists them.
It does not upgrade the 114 unsampled rows. It does not test the `incorporated` or `concepts`
columns, which this check did not read against v4a or the concept records.

**Method note.** Re-reading against the TeX is cheap (a head plus a few lines) but only tests the
head-level claims; the unit/item column is only independently tested where the head names the item
or the draft text can be searched. The draft PostScript's text is split into show-strings with
dropped ligatures, but `grep -a -o '([^)]*)'` and joining recovers readable text for such lookups
without a PostScript renderer.
