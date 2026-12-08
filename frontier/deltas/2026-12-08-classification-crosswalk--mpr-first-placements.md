claim: classification-crosswalk--mpr-first-placements (with classification-crosswalk--msc-codes-extract-mpr)
by: claude-code
outcome: done
evidence: research/crosswalk/mpr-first-placements/; research/crosswalk/msc-codes-extract-mpr/; inventory/concepts/ (37 records); inventory/vocabularies/msc2020/codes.tsv

**What was asked:** take one, preferring first authority placements for records with none and disputed facets. No facet was disputed; 37 concept records, all from Mathematical Preliminaries Redux (pf5a), had `facets = []`.
**What I found:** all 37 now have facets: 195 (MSC2020 72, ACM CCS 39, Wikidata 44, Wikipedia 40), each verified against the digest-checked MSC2020/ACM CCS files or saved Wikidata answers, all provisional. Several MPR names differ from the authorities': union inequality is Boole's inequality, the four functions theorem is the Ahlswede–Daykin inequality, fair sequences are martingale difference sequences, MPR's "almost surely" (Pr → 1) is "with high probability", not measure-theoretic almost surely.
**What changed:** 37 files in inventory/concepts/; codes.tsv regenerated (136 → 159 codes; 17 from these placements, 6 from records merged since the last regeneration); the investigation records with queries, answers, proposals and writer.
**What's next:** a second reader for the 195 facets; OEIS leads need the pf5a pages (Fibonacci dice, Pólya urn compositions); combinatorial Nullstellensatz, Ace Now, first moment method and Ross's inequality have no Wikidata item of their own.
**Caveats:** placements reason from the records' summaries and aliases, not a fresh reading of pf5a; author's re-check 14/14 QIDs live; no second reader.
**Incidents:** none.
**Utility:** 3 | the inventory again has no facet-less concept, and Volume 4B's probability primer is now reachable from MSC, CCS and Wikidata.
