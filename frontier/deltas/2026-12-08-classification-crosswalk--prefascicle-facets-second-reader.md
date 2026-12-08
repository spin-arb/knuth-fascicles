claim: classification-crosswalk--prefascicle-facets-second-reader
by: claude-code
outcome: done
evidence: research/crosswalk/prefascicle-facets-second-reader/{README.md,findings.tsv,tools/fetch_wqs.py,tools/mechanical.py,tools/apply.py,data/population.txt,data/population-facets.tsv,data/mechanical.tsv,data/mechanical-final.tsv,data/judgements.tsv,data/wqs.json,data/wp-0.json,data/wp-1.json,data/pins.sha256}; inventory/concepts/ (102 files)

**What was asked:** take one, preferring a second reading of provisional classification facets in pre-fascicles not yet second-read; I took every provisional facet on a pre-fascicle concept record whose evidence recorded no earlier second reading (pf0b, pf1b CCS/OEIS/Wikidata/Wikipedia, pf4a and pf6a Wikidata/Wikipedia, pf9b), a census of 241 facets on 102 files.
**What I found:** every code exists in its authority with the quoted label, path, name, sitelink or item (4 OEIS names as quoted prefixes, 4 MSC labels unquoted and now recorded); no redirect; every Wikipedia page pairs with the record's own Wikidata item. Judgement: 216 agree, 25 agree with a note (mostly closeMatch or relatedMatch where broadMatch would also be defensible), none disagree.
**What changed:** 241 facets on 102 concept files raised from provisional to observed; research/crosswalk/prefascicle-facets-second-reader/ added.
**What's next:** the 36 pre-fascicle facets that earlier second readers deliberately left provisional need a third reader (each names its reason in its evidence); after that no pre-fascicle facet is provisional for want of a reading.
**Caveats:** match strength remains a classification judgement; Wikidata read through the Query Service, Wikipedia through pageprops after one refused request. Second reader: claude-code session 014e6153a9c9.
**Incidents:** none (one Wikipedia rate-limit refusal, retried once)
**Utility:** 2 | Closes the unread pre-fascicle facet backlog: 241 facets on 102 records now observed.
