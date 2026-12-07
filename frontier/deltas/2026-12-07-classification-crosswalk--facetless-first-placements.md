claim: classification-crosswalk--facetless-first-placements (with classification-crosswalk--msc-codes-extract-facetless)
by: claude-code
outcome: done
evidence: research/crosswalk/facetless-first-placements/{LOG.md,README.md,data/,tools/apply.py}; research/crosswalk/msc-codes-extract-facetless/README.md; inventory/concepts/ (22 records); inventory/vocabularies/msc2020/codes.tsv

**What was asked:** campaign lead 5 (docs/campaigns/2026-12-07.md): give the 22 concept records with no facet their first placements, with SKOS match strength, standing and evidence.
**What I found:** every one has a defensible placement. 115 facets (MSC2020 46, ACM CCS 21, Wikidata 26, Wikipedia 20, OEIS 2), each code verified by tools/apply.py against the digest-checked MSC2020 and ACM CCS files or a saved Wikidata/OEIS answer. Two OEIS placements rest on located pages: fullswap → A001147 (pf9b p.1's count of fullswaps on 26 letters, 7,905,853,580,625, is a(13)); Algorithm 7.2.2.8P → A023052 rather than A005188, because pf9b p.11 fixes the power m independently of the digit count. Cycle cover maps exactly to Wikidata Q17090992 (Q5198154 is a disambiguation page); Algorithm 7.2.2.4C sits under CEGAR (Q127513779), which pf8a p.37 names; SB(m,n) relates to de Bruijn sequences through answer 223 (pf8a p.109).
**What changed:** facets on the 22 records; inventory/vocabularies/msc2020/codes.tsv regenerated. It was already stale on master (82 rows against 112 codes in use, so the site showed no label for 30 codes); it now lists all 119, 7 of them new with this work.
**What's next:** the rest of lead 5 is depth, not first placement: concepts with a Wikidata facet (now 144 of 408), an ACM CCS facet (117) and an OEIS facet (54) towards the MSC2020 level (403), and an OEIS sweep of concepts whose located pages print integer sequences.
**Caveats:** all placements are one reader's classification judgements (provisional). No Wikidata item exists for Warnsdorf's rule or for survey propagation as a method, so those algorithms carry only related items. The Wikipedia API refused this client (HTTP 429); Wikipedia codes come from enwiki sitelinks returned by the Wikidata Query Service.
**Accuracy:** 12 Wikidata QIDs re-queried live, 12/12 labels and sitelinks agree; all 115 codes re-read against the authorities by apply.py --check; the five page facts the OEIS and Wikidata bases cite were read on the rendered pf8a/pf9b pages.
**Incidents:** none
**Utility:** 3 | the inventory has no facet-less concept left, and the MSC labels the site shows are complete again.
