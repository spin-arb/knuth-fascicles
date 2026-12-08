claim: errata-resolution--all1-prepre-chapter1
by: claude-code
outcome: done
evidence: research/errata/all1-prepre-chapter1/{README.md,LOG.md,findings.tsv,data/annotations.psv,tools/build_rows.py}; inventory/errata/all1-prepre.ps.gz/{p0-xix.tsv,p1-231.tsv}; frontier/surface.tsv row v1

**What was asked:** take one, preferring errata resolution, for example the 382 unresolved entries of all1-prepre (swarm run 20261208T054729Z-feda89).
**What I found:** the front matter and Chapter 1 of Knuth's earliest Volume 1 list (1997 to January 2011) give 217 entries: 77 bugs, 46 amendments, 94 improvements. All but 8 locate exactly by the printed contents spans: 209 observed, 8 provisional on pages where one section ends and the next begins. Ten rows link existing concepts (combinatorial number system, perfect shuffle, subroutine, coroutine, interpretive routine). The text layer of the list garbles formulas; reading every in-scope page on images corrected 37 summaries before rows were built.
**What changed:** 217 rows in inventory/errata/all1-prepre.ps.gz/p0-xix.tsv (10) and p1-231.tsv (207); surface row v1 updated (all1-prepre now 442 of 607 entries resolved).
**What's next:** the remaining 165 all1-prepre entries: 222-379 (Chapter 2, pp.232-464, next row all1-prepre.ps.gz:222) and 605-611 (appendices, index), with this builder's zone widened; a second reader for both all1-prepre takes.
**Caveats:** author check only. Printing-specific entries (p.53, p.139, p.211) carry their printing range only in location and summary; the schema has no field for it.
**Incidents:** none
**Utility:** 2 | the earliest Volume 1 list's Chapter 1 is now located row by row; two thirds of the list is resolved.
