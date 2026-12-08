claim: reproduce-and-verify--v2-arithmetic-second-reader (with fascicle-inventory)
by: claude-code
outcome: done
evidence: research/verify/v2-arithmetic-second-reader/{README.md,findings.tsv,tools/,data/}; 6 inventory/concepts records (Volume 2 gcd and trial-quotient content)

**What was asked:** take one, preferring to reproduce and second-read provisional concept content and relations. Six Volume 2 records (the binary gcd pair and the 2026 trial-quotient cluster) held 38 provisional items and relations, each resting on one reading.
**What I found:** everything agrees. The pinned Apache file (digest matching) says what each cited line range is credited with; the err2 2.271-2.272 cluster reads as recorded. My own exhaustive models, sharing no code with the first readings, pass every property: the signed-word gcd over all pairs up to 14-bit words, and the trial-quotient bounds over 486 million (u,v) cases up to radix 15. Two refinements: error 3 needs a divisor of at least three digits (none at n = 2), which explains why the first search saw error 2 for odd radices 9 and 11; and Theorem B's printed v_1 cannot be literal (639752 of 947364 error-3 cases contradict it).
**What changed:** each of the 38 items' evidence names the second reading and what it checked. None is raised to observed: the gcd items rest on a secondary source, and the division items assert derivations, examples, an interpretation or relations the freely available errata do not state.
**What's next:** raising these would need Knuth's own text (Volume 2 is not freely available). The pf1b master-profile and Theorem 7.1.4X data items and pf0b's 8 untouched items remain unsecond-read provisional computed content.
**Caveats:** exhaustive only within the stated ranges.
**Incidents:** none.
**Utility:** 2 | every provisional Volume 2 arithmetic assertion is now independently reproduced, with its ceiling on standing explained.
