claim: classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader
by: claude-code
outcome: done
evidence: research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/{README.md,LOG.md,findings.tsv,data/,tools/}; inventory/concepts/ (70 files)

**What was asked:** take one (swarm run 20261208T054729Z-feda89), preferring second readings of provisional classification facets; I took the 165 Wikidata, Wikipedia and OEIS facets #161 placed on 70 Section 7.1 records, which had one reader.
**What I found:** all 165 codes verify (42 QIDs and their sitelinks in a fresh Query Service answer; the 5 OEIS entries re-fetched, their terms equal to pf0b p.33's Tables 3-5 as printed). Reading pf0b, pf0c, pf1a and pf1b, 149 placements agree. Six facet pairs are corrected: median graph to partial cube and bead to truth table become broadMatch (pf0b answer 80(b) shows C2m is a partial cube without medians; a bead is a truth table that is not a square), and boolean-normal-forms' DNF, CNF, canonical normal form and Blake canonical form become narrowMatch. The two Clos-network pairs are held: neither record nor pf1a names Clos; they rest on enwiki's Beneš redirect.
**What changed:** 149 facets provisional to observed; 12 matches corrected (provisional); 4 held with notes; the first reader's evidence kept in front of each.
**What's next:** a further reader for the 16 provisional facets; the median-graph record's alias 'partial cube' is contradicted by answer 80(b) and wants a record-level fix; the 31 no-item records of #161 were not searched again.
**Caveats:** match strength remains a classification judgement; Wikidata's wbgetentities API rate-limited this reader (HTTP 429), so the Query Service was used instead.
**Incidents:** none
**Utility:** 2 | Section 7.1's Wikidata/OEIS layer now has a second-read standing, and the reading found two missed superclass relations and four narrower-than-record items.
Accuracy: 165/165 codes before and after writing; 91/91 scripted page probes. Inventory: 0 problems, 10 baseline accepted. Frontier: 0 errors/warnings.
