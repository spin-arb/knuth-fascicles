claim: classification-crosswalk--pf4a-facets-confirm
by: claude-code
outcome: done
evidence: research/crosswalk/pf4a-facets-confirm/{README.md,findings.tsv,tools/mechanical.py,data/mechanical.tsv,data/mechanical-final.tsv,data/judgements.tsv,data/oeis-pins.sha256}; inventory/concepts/ (39 pf4a files)

**What was asked:** take one, preferring to move a fascicle's provisional records toward confirmed concept records and classifications from local sources; I took Pre-Fascicle 4a (7.2.1.6, generating all trees), whose 40 concept records carried only provisional facets and had no second reader.
**What I found:** a census of the 122 MSC2020, ACM CCS and OEIS facets: every code exists in the authority's pinned file (re-fetched, digests equal) with the quoted label or path; 114 match strengths agree and 8 are defensible with a note (chiefly three OEIS exactMatches that the oeis-named-sequences convention would call closeMatch, and an inconsistent 05C05 strength between Algorithm O and the other tree generators); none is wrong.
**What changed:** 121 facets on 39 concept files raised from provisional to observed by this second reading (the 122nd was already observed); research/crosswalk/pf4a-facets-confirm/ added. Wikidata and Wikipedia facets untouched.
**What's next:** the 58 pf4a Wikidata/Wikipedia facets when Wikidata is not rate-limiting; the eight noted strengths if a crosswalk pass harmonises 05C05 strengths for tree generators or the OEIS exact/close convention; the same census for pf0b, pf0c and pf1a facets.
**Caveats:** match strength remains a classification judgement; the record README's 80/32 counts differ from the 78/31 facets on file (not investigated). Second reader: claude-code session eb3ed0c4323d.
**Incidents:** none (OEIS temporarily blocked 3 requests from the shared address; one spaced retry succeeded)
**Utility:** 2 | 121 facets confirmed across a whole pre-fascicle's concept layer by a reusable mechanical check.
