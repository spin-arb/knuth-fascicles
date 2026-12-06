claim: errata-resolution--err4f0
by: claude-code
outcome: done
evidence: branch claude/err4f0-resolution; research/errata/err4f0/{README.md,findings.tsv,tools/,data/annotations.psv}; inventory/errata/err4f0.textxt/; frontier/surface.tsv row v4f0

**What was asked:** take one; the launch preference (derived-BWT leads) points at material the programme claims number 18-20 and the lead document lives outside this repository's access scope, so the programme's coverage-balance rule applied: pick the least-covered row, v4f0 (0% errata resolved).
**What I found:** err4f0.textxt has 99 heads, 4 of them page-0.666 worked examples, so 95 errata: 30 bugs, 44 amendments, 21 improvements. All 95 are located in a v4f0 unit and item. The printed pages split into the Chapter 7 introduction (1-46, answers 135-153), 7.1.1 (47-96, answers 154-180), 7.1.2 (97-134, answers 181-200) and the index (201-); pf0b and pf0c draft pages map onto them by constant offsets that reproduce exercise ratings and answer pages exactly. 65 rows observed, 30 provisional (introduction and front matter).
**What changed:** inventory/errata/err4f0.textxt/ (5 TSVs, 95 rows); research/errata/err4f0/ (log, findings, build tool, annotations); surface row v4f0 errata-resolved 0% to 100%.
**What's next:** v4f0 unit records (inventoried is still 0%) using the page map; the introduction's unit; a second reader; confirm incorporation against err4a/v4a; concept records for the unrecorded subjects named in annotations.psv; the same method for err4f1 with pf1a/pf1b and err4f3.
**Caveats:** incorporation into v4a rests on the file's own note; the introduction's page span is inferred by exclusion; the section holding pages ix-x is unidentified; author checks only (head re-parse 0 mismatches; 20/20 sampled rows).
**Incidents:** none
**Utility:** 2 | a second errata file fully resolved and the first printed v4f0 page map, but no new concepts.
