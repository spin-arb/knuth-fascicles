claim: fascicle-inventory--printed-mcr-concept-locators
by: claude-code
outcome: done
evidence: research/inventory/printed-mcr-concept-locators/{LOG.md,findings.tsv,tools/,data/}; inventory/concepts/ (59 records); inventory/units/ (22 printed units, via fascicle-inventory--printed-mcr-unit-mirror)

**What was asked:** take one, preferring fascicle-inventory (swarm run 20261208T114446Z-aa76a5). Rerunning the coverage synthesis on master showed 107 concepts with no printed locator; 59 of them cite a draft section whose printed counterpart already has a unit record. Most were created by missing-concept-records after the four locator investigations had run.
**What I found:** every one of the 59 now names its printed sections: 141 section locators through the existing alignments (v4a 60, v4f3 54, v4b 9, v4f5 7, others 11), all provisional. Seven records had no content page in the draft they cite; I located the term on nine pinned draft pages, six confirmed by the draft's index. Two carried pages agree exactly with independent errata keys (Bulgarian solitaire v4f3 p.61, knight's tour v4f2 p.72); ten more errata rows put these concepts in the same sections; none contradicts. Concepts unlocated in print: 107 -> 48, none with a printed counterpart.
**What changed:** 59 concept records (defined_in/occurs_in plus a provenance comment), 22 printed unit records' defines/uses (14 + 127 entries, backfill tool), the investigation record.
**What's next:** a second reader on data/second-reader-sample.tsv (20 locators, fixed seed). Several of the 45 "unprinted" 7.4.1.2/7.5.1 concepts are printed as foretastes in the v4f7 preface; carrying them needs a pf12a/pf14a -> pf7a item alignment first.
**Caveats:** positions are inferred, the printed text is not read; checks (a) and (c) share offsets with the unit records and test consistency only. 12 v4a locators rest on per-answer item alignment where no observed page segment reaches.
**Incidents:** none.
**Utility:** 2 | closes the printed-locator gap the synthesis measured for records with printed counterparts, so every such concept can be found from the volumes readers hold.
