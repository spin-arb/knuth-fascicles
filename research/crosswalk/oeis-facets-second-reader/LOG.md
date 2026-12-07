# Log: oeis-facets-second-reader

## 2026-12-07, session 67ad42f11654 (master 77ad5ddd3)

1. Rule and budget frozen in README.md before any request (disclosure there: the first readers'
   verdict labels had been seen, not their detail).
2. Entry side: the 9 entries fetched by id from oeis.org; 4 of the 9 bodies were the site's
   "temporarily blocked" text (several sessions share this egress). Rule deviation, recorded here
   rather than editing the rule: every entry was read instead from the oeisdata repository's
   `.seq` file (the OEIS's own git export), which also avoids reusing the first readers' JSON.
   The 6 successful id JSON bodies are kept and pinned; the 3 refused bodies were deleted.
   `tools/compare.py`: 9/9 agree (terms, offsets, names).
3. Source side: fasc0b, 1b, 4a, 5b, 6a, 9b retrieved again, all six SHA-256 equal to
   sources/registry.tsv. `tools/pstext.py` (new; joins dvips show-strings per %%Page) located
   every number. Two differences: backtracking's counts are on p.52 (answer 76), not p.34;
   pf1b p.10 prints the z^63 coefficient without naming spanning trees or OEIS.
4. Verdicts: `tools/runs2.py` (own regex) finds runs in the same 35 records; my classification by
   #87 rule 1 agrees with all 35 labels. 14 fresh searches on shifted windows (2 retried after a
   block) all return `null`. OEIS requests used: 9 + 16 = 25 of 60.
5. Corrections (facets arrays only): backtracking/A272435 evidence locator p.34 -> p.52;
   binary-decision-diagram/A007341 evidence states the identification is inferential;
   backtrack-cost-estimation/A002449 index now compared; algorithm-7-2-2-8p/A023052 and
   fullswap/A001147 raised provisional -> observed after both sides passed. No code or match
   strength changed.
