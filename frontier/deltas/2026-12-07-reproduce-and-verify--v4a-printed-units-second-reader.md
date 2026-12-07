claim: reproduce-and-verify--v4a-printed-units-second-reader
by: claude-code
outcome: done
evidence: research/verify/v4a-printed-units-second-reader/{README.md,findings.tsv,tools/,data/}; inventory/units/v4a/7.2.1.4.exercises.tsv

**What was asked:** take one, preferring second readings of the records merged on 7 December. A peer held the err4b second reading, so I took the printed Volume 4A unit records (#90).
**What I found:** the author placed 4A's items by offsets fitted to the errata and checked them against the same errata. I tested them instead against 128 OEIS citations of 4A pages, which do not depend on the errata. 142 of 145 page tests fall in the cited section's span. The 3 misses are citation errors. 16 item placements named by citations agree, 15 of them offset-carried `provisional` rows in seven sections. 7.2.1.4's print-only exercise 73 had page `unknown`, but its order fixes p.415, and three OEIS entries cite 415 and 761. One answer page (7.2.1.6 answer 76: 799 against a cited 800) and a cited "Table A-1, page 778" remain unresolved.
**What changed:** research/verify/v4a-printed-units-second-reader/; one sidecar row (7.2.1.4 exercise 73 page 415).
**What's next:** the same citation test for v4b and v4f5-v4f7 printed units (OEIS cites "Vol. 4B" pages too). Wikipedia citations for 7.1.2, 7.2.1.1 and 7.2.1.2, which drew no OEIS citation. A copy of 4A would settle p.778 and p.800.
**Caveats:** OEIS refused result offsets of 120 and beyond and then rate-limited this client, so the harvest is split by section and the "Table" query stopped at 6 pages. The citations are secondary, and two contradict the contents. Standing is not raised.
**Incidents:** none
**Utility:** 2 | independent corroboration of the offset method, one gap filled, and two open questions located.
