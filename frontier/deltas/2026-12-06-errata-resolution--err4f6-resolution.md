claim: errata-resolution--err4f6-resolution
by: claude-code
outcome: done
evidence: research/errata/err4f6-resolution/{README.md,findings.tsv,tools/,data/annotations.tsv}; inventory/errata/err4f6.textxt/ (4 TSVs, 207 rows); frontier/surface.tsv row v4f6

**What was asked:** take one, preferring errata resolution for the 0% files (Fascicles 5, 6, 7, Volume 4B) and the repair of PR #61. PR #61's claim was live-held by another session, so I took err4f6, the smallest of the four 0% files.
**What I found:** err4f6.textxt has 211 heads: 4 page-0.666 worked examples and 207 errata (98 bugs including Knuth's `\bugoverall` figure renumbering, 80 amendments, 29 improvements). The pf6a alpha-test draft has exactly the printed fascicle's pagination at every anchor the errata name (125 exercise/answer citations, equations, algorithm steps, Theorem F, Table 3, two figures), so 200 rows are observed; 7 are provisional (title page, 3 preface lines that differ from the draft, 3 text lines the text layer could not show). 54 rows link concept records.
**What changed:** inventory/errata/err4f6.textxt/ (207 rows); research/errata/err4f6-resolution/ (README, findings, tools, annotations); surface row v4f6 errata column 0% to 100%.
**What's next:** a second reader for these rows; settle the incorporated column against err4b.textxt or a printed 4B; fix the err4f4 rows' work column (all 72 say v4f2; one-literal fix in its build_rows.py, see findings.tsv); err4f5, err4f7 and err4b remain at 0% unless their concurrent takes land.
**Caveats:** the identity of draft and printed pagination is inferred from the anchors, not a printed copy; preface lines are located only by the head; incorporation unknown; the 20-row re-read is the author's check, not a second reader's; no concept records were written.
**Incidents:** none
**Utility:** 3 | the whole Fascicle 6 errata file located, almost entirely observed, against a draft shown to share the printed pagination.
