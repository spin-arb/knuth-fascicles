claim: classification-crosswalk--printed-facets-second-reader
by: claude-code
outcome: done
evidence: research/crosswalk/printed-facets-second-reader/{README.md,findings.tsv,tools/fetch.py,tools/mechanical.py,data/mechanical.tsv,data/mechanical-final.tsv,data/judgements.tsv,data/wqs.json,data/wp-0.json,data/pins.sha256}; inventory/concepts/ (87 files)

**What was asked:** take one, preferring a second reading of provisional classification facets in the printed volumes and fascicles; I took every provisional facet on concept records defined in a printed work (v2, v4a, v4b, v4f2, v4f3, v4f5, v4f6), less eight files another investigation held.
**What I found:** a census of 233 facets (67 MSC2020, 41 ACM CCS, 9 OEIS, 59 Wikidata, 57 Wikipedia) on 87 files: every code exists in its authority with the label, path, name, sitelink or item the evidence relies on, except one Wikipedia title (en:Ferrers_diagram) that is a redirect. 219 match strengths agree, 9 are defensible with a note, and four Volume 2 division records wrongly put MSC 11A63 (radix representation, number theory) as broadMatch.
**What changed:** 225 facets on 83 files raised from provisional to observed by this second reading; conjugate-partition's Wikipedia facet corrected to en:Integer_partition#Ferrers_diagram (provisional); research/crosswalk/printed-facets-second-reader/ added.
**What's next:** a third reader to settle the four 11A63 strengths (recommended: relatedMatch, plus 65Y04 broadMatch); the three Wikipedia section anchors (Gray code#Balanced, #Monotonic, Permutation#Generation in lexicographic order) when the parse API admits this client; the eight files held during this reading (7.2.2.1 and 7.2.2.2 algorithms, satisfiability-problem).
**Caveats:** match strength remains a classification judgement. Wikidata was read through the Query Service because wbgetentities refused this client. Second reader: claude-code session b0f8bc580910.
**Incidents:** none (Wikidata API and Wikipedia parse API rate-limited this shared address; one OEIS request blocked then retried)
**Utility:** 2 | 225 facets on printed-work concepts confirmed, one redirect corrected and a misplaced MSC class found across four records.
