claim: errata-resolution--err4f4-work-column
by: claude-code
outcome: done
evidence: research/errata/err4f4-work-column/README.md; research/errata/err4f4-resolution/tools/build_rows.py; inventory/errata/err4f4.textxt/ (72 rows, column work)

**What was asked:** take one (continuation after err4f6): repair the defect found in integrated err4f4 rows.
**What I found:** all 72 err4f4 rows said work = v4f2, from a literal copied into err4f4's builder from err4f2's.
**What changed:** the literal is v4f4 and the rows are rebuilt; only the work column changed (checked field by field); validate.py clean.
**What's next:** optionally a validator rule tying an errata row's work to its source file, allowing as-printed codes (err1f1, one err4f1 row); a schema decision.
**Caveats:** none beyond the above.
**Incidents:** none
**Utility:** 1 | a mechanical repair of a wrong work id on 72 records.
