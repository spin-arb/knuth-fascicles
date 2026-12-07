claim: reproduce-and-verify--wikidata-7-2-1-second-reader
by: claude-code
outcome: done
evidence: research/verify/wikidata-7-2-1-second-reader/{README.md,findings.tsv,data/mechanical.tsv,data/judgements.tsv,data/entities/,data/search/}; research/crosswalk/wikidata-7-2-1-generation/data/placements.tsv; inventory/concepts/ at 77ad5ddd3

**What was asked:** take one, preferring second readings of the records merged on 7 December; I took the Wikidata facets merged in #89, whose own check re-fetched 12 placements mechanically and did not test the match judgements.
**What I found:** all 44 placements agree mechanically on a fresh fetch by a different route (EntityData, not the query service); of the match strengths, 37 agree and 7 are defensible with a note (chiefly Algorithm 7.2.1.2V's broadMatch to topological sorting, a topic rather than a class, and multiset-combination's closeMatch to an item whose aliases make it the narrower unbounded case); none is wrong. 21 of the 34 "no item found" concepts were searched again with no item found; 13 searches were refused by Wikidata's rate limit.
**What changed:** research/verify/wikidata-7-2-1-second-reader/ only; no concept file edited.
**What's next:** 13 no-item searches (data/search-terms.tsv minus data/search-done.txt) when Wikidata is not rate-limiting; the seven noted placements are candidates if a later crosswalk pass revisits Section 7.2.1 match strengths; the other #87/#88 facet sets can take the same census.
**Caveats:** match strengths stay provisional; the 31 enwiki sitelink facets were checked only through the 12 mirrors.
**Incidents:** none (Wikidata HTTP 429 rate limiting recorded as a finding)
**Utility:** 2 | an independent census of a full facet set and a reusable EntityData check tool.
