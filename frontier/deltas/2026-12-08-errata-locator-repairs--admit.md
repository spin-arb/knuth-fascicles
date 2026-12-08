claim: errata-locator-repairs
by: claude-code
outcome: done
evidence: research/synthesis/coverage-feda89/data/dangling.tsv; research/synthesis/coverage-feda89/data/cold-errata.tsv; frontier/claims/errata-locator-repairs.toml

**What was asked:** consolidate the idea claim opened by the 8 December coverage synthesis (#165, C6, C7): retain, narrow, merge, defer or drop.
**What I found:** its premises still hold on master 44dc47e: 19 errata rows are keyed to a bare work id (v1 and v1f1 have no front-matter unit; err4f6.textxt:6 and :14 sit on v4f6 although v4f6:front-matter exists); err2 has 15 rows with an ex/ans item against 41 heads naming one; err4f5 records 207 rows as inferred v4b 1st printing while err4f6 records 197 as unknown. No live claim covers it (errata-work-and-alias-repairs, done, repaired only err1f1's work column).
**What changed:** status idea to open (retain: bounded mechanical repairs with a frozen stop test); owned paths declared for the rows, the two new front-matter units, err2's annotations and the investigation record.
**What's next:** take it with an ordinary claim and implement.
**Caveats:** none.
**Incidents:** none.
**Utility:** 1 | admission only.
