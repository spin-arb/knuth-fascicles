# Log: concepts-backtracking

## 2026-12-04, session 2d5b3e76b20e

Rule and budget frozen in README.md before reading.

1. Fetched `fasc5b.ps.gz` into `sources/cache/`; SHA-256 0e8695be...0863ffb matches the
   `sources/registry.tsv` pin. Rendered with Ghostscript `pdfwrite` and Poppler `pdftotext -raw`
   (reading copy) and `-layout` (independent check copy). No glyph repair needed for 5b
   (research/inventory/prefascicles-5-7/LOG.md). PDF page index i = printed page i-4 for the
   main text.
2. Read main text pp.1-27 in full. Recorded what the text states as subject matter: the
   framework (domains, monotone and incremental cutoffs), Algorithms B, B*, W, L, C, E,
   Theorem E and Corollary E, the backtrack tree and its profile, dynamic ordering, lookahead
   and the poison list, sequential lists with inverse lists, reversible memory with stamping,
   Monte Carlo estimation of size and solution counts with the QN quality statistic, factoring
   into independent or homomorphic subproblems, and the four benchmark problems.
3. Schema: the existing concept schema has only a one-sentence `summary`, which cannot hold a
   contract, invariant or theorem with its own page and standing. Added the optional `content`
   array (inventory/README.md); no existing record changes meaning, the site loader ignores
   unknown keys (site/kfsite/load.py keeps the raw dict). Kinds were chosen from what the 7.2.2
   text actually needed, not speculatively.
4. Authorities. MSC2020: downloaded https://msc2020.org/MSC_2020.csv (sha256 in
   authorities.tsv) and verified every code used with its label. OEIS: entry JSON for
   A000170, A014552, A140518, A319235, A319283, A319284 pinned by digest; compared terms:
   A000170 terms 0-16 = Q(n) on p.5; A319283 a(4)=17, a(8)=2057, a(16)=1141190303 = pp.3-4;
   A319235 = the 8-queens profile on p.3; A140518 a(8) = the exact king-path count on p.23;
   A014552 counts up to reversal, so Knuth's n=4 count of 2 is 2 x a(4). Wikidata: search API
   gave four QIDs; entity fetches then returned HTTP 429 repeatedly (shared egress), so all
   Wikidata facets are provisional. ACM CCS: dl.acm.org returned 403; no CCS facet recorded
   (unknown, not absent).
5. Relation vocabulary used as documented; persons follow the existing `person:` convention
   with an unresolved-target comment.
6. Accuracy check (independent `-layout` rendering): 18 exact numbers searched (all present,
   once each) and 18 statements' page locators re-derived from the layout text's page split:
   18/18 agree (script inline in the session; output recorded here).

Not done (scope): Algorithms O and R (stated in answers, pp.41, 52) and the 79 exercises are
outside the frozen main-text range; `inventory/units/pf5b/7.2.2.toml` still lists only
`algorithm-7-2-2b` under `defines` (that file is not in this investigation's paths).
