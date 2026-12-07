claim: reproduce-and-verify--oeis-named-sequences-second-reader
by: claude-code
outcome: done
evidence: research/verify/oeis-named-sequences-second-reader/{README.md,findings.tsv,data/}; research/crosswalk/oeis-named-sequences/ (#87); inventory/concepts/ at f900b2a8 and 497d5a54

**What was asked:** take one, preferring second readings of the records merged on 7 December; I took #87 (OEIS facets for concepts quoting integer sequences), which had no second reader.
**What I found:** with my own candidate extractor and verdicts committed before opening #87's, the same 35 records and the same class for all 35 (12 with a sequence, 23 example data); all 7 facets reproduce on fresh OEIS fetches (terms, offsets, match strength; byte-identical JSON); all 15 negative searches still return no entry, including the n = 4 minimum-memory class run #87 had not searched; #87 changed only the 6 declared files.
**What changed:** research/verify/oeis-named-sequences-second-reader/ only; no inventory record edited.
**What's next:** the unindexed runs (boolean-chain cost distributions, s(n), D(n), r(n), Bmin/Bmax) are OEIS-submission candidates, an outward action for Louis if wanted; second readings of #88 and #89 need Wikidata, which refused this container (HTTP 429).
**Caveats:** checks #87's selection, verdicts and facets, not the concept records' quoted values against the pre-fascicles; OEIS state of 2026-12-07.
**Incidents:** none (OEIS throttling handled by spacing and retries within budget)
**Utility:** 1 | confirms one merged facet set in full; no new records.
