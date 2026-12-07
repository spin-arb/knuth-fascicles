# First placements for the 22 facet-less concepts

Campaign lead 5 (docs/campaigns/2026-12-07.md) noted 22 concept records with no facet at all.
This investigation gives each its first placements in MSC2020, ACM CCS 2012, Wikidata, Wikipedia
and, where a located TAOCP page prints numbers an entry lists, OEIS. The frozen rule, sources and
budget are in [LOG.md](LOG.md).

**Result.** 115 facets on 22 concepts (MSC2020 46, ACM CCS 21, Wikidata 26, Wikipedia 20, OEIS 2),
every code verified against the pinned authority file or a saved query answer by
[tools/apply.py](tools/apply.py), all `provisional` (classification judgements). The inventory
has no facet-less concept left.

**Notable placements.**
- *fullswap* → OEIS A001147: pf9b p.1 counts the fullswaps on 26 letters as 25·23·…·1 =
  7,905,853,580,625, which is A001147's a(13); so A001147(n) counts fullswaps on 2n letters.
- *Algorithm 7.2.2.8P* → OEIS A023052 (perfect digital invariants of any fixed order), not
  A005188 (narcissistic numbers, order equal to the digit count): pf9b p.11 fixes the order m
  independently of the number's length, and its examples 153, 370, 371, 407, 8208 are A023052 terms.
- *cycle cover* → Wikidata Q17090992 "vertex cycle cover" (exactMatch); Q5198154 "Cycle cover" is a
  disambiguation page.
- *Algorithm 7.2.2.4C* → Wikidata Q127513779 (CEGAR) as broadMatch: pf8a p.37 names the method.
- *SB(m,n)* → De Bruijn sequence (relatedMatch) through answer 223 (pf8a p.109).

**Not settled.** No Wikidata item exists for Warnsdorf's rule or for survey propagation as a
method (only the broader knight's tour and the related belief propagation / SAT items are used);
no Wikipedia facet for delta tree, dancing cells or SIMPATH beyond related articles; no ACM CCS
facet for SB(m,n) or cycle cover beyond their MSC classes, and no OEIS facet where no located page
prints a sequence (rookwise connectivity's dissection counts on pf9b p.21 are single values, not a
sequence an entry lists).

**Files.** `data/proposals.tsv` (concept, scheme, code, match, basis), saved Wikidata queries and
answers, `data/oeis/`, `data/recheck-*` (the 12-item re-verification).
