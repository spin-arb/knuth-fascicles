# errata-resolution--err4b-locator-repair

**Question.** Repair the err4b rows whose item turns a locator relative to a table or footnote
into an absolute page-line item that the head does not establish (found by
reproduce-and-verify--err4b-second-reader, `research/verify/err4b-second-reader/README.md`).

**Rule.** Change only the `item` column, only where the head's location counts lines from
something other than the page; the new item is the page alone. Nothing else in the rows changes.

| row | location (head) | item before | item after |
|---|---|---|---|
| err4b.textxt:21 | line 2 after Table 2 (p.43) | `v4b:p43:l2` | `v4b:p43` |
| err4b.textxt:24 | line $-2$ before the footnote (p.50) | `v4b:p50:l-2` | `v4b:p50` |
| err4b.textxt:28 | line 2 after Table 1 (p.68) | `v4b:p68:l2` | `v4b:p68` |

`software/validate/validate.py`: 0 problems after the change. Equation-relative locators (rows 33,
35, 41, 82) are left as they are: other files differ on that convention.
