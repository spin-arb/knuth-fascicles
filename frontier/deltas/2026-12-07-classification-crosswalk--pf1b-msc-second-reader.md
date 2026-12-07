claim: classification-crosswalk--pf1b-msc-second-reader
by: claude-code
outcome: done
evidence: research/crosswalk/pf1b-msc-second-reader/{README.md,LOG.md,findings.tsv,data/verdicts.tsv,data/mechanical.tsv,tools/second_read.py}; inventory/concepts/ (44 pf1b records, facet lines only)

**What was asked:** take one, preferring to move a distinct fascicle's provisional records toward confirmed classifications from local sources; I took the MSC2020 placements of pre-fascicle 1b (Section 7.1.4, binary decision diagrams), all 82 provisional since 4 December.
**What I found:** all 82 codes and quoted labels agree with the pinned MSC_2020.csv; 80 placements pass a second reading of class scope and match strength, checked on the draft's pages where the placement depends on its framing. Two are disputed: family-algebra under 05A18 (partitions of sets, not families of subsets) and reliability-polynomial under 62N05 (statistical life testing, not the exact probability the draft computes).
**What changed:** 80 facets raised to observed with evidence naming this reading; the 2 disputed facets stay provisional with the reason in their evidence. No code, match strength or other field changed.
**What's next:** a further reading decides whether to drop the two disputed codes (no replacement proposed); the same second reading can take the other fascicles' provisional MSC facets (pf1a 94, pf4a 78, pf0b 63, pf6a 51 by count).
**Caveats:** the second reader saw the first reader's codes (unavoidable for a placement check) but not its build data; ACM CCS, OEIS, Wikidata and Wikipedia facets on these records were not read.
**Incidents:** none
**Utility:** 2 | the first pf1b classification set to reach observed, with a reusable verdict-driven apply tool.
