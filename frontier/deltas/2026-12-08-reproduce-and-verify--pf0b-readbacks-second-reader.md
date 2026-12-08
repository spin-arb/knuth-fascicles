claim: reproduce-and-verify--pf0b-readbacks-second-reader (with fascicle-inventory)
by: claude-code
outcome: done
evidence: research/verify/pf0b-readbacks-second-reader/{README.md,findings.tsv,tools/,data/}; 7 inventory/concepts records (pf0b readback items)

**What was asked:** take one, preferring to reproduce and second-read provisional concept content and relations. The pf0b content second reading had left seven readback items unattempted (Algorithm C on the grammar clauses, the Horn core, Algorithm H, Corollary C, the median-graph examples, Theorem F's construction on Table 2, threshold (81)-(89)); the v2 arithmetic delta named them as what remained.
**What I found:** all seven agree. Every value was read on page renders (the PostScript text layer is empty here), and my own code, written without opening the first reading's tools, reproduces each: the 640 clauses give a core of 148 propositions with answer 46's 88 pairs, and that core equals what all 664840 expressions of length at most 7 realise; Algorithm H transcribed step by step matches distance-projection labels on every test graph and 200 random reduced 2CNF median sets, and Table 2's labels; Theorem F's construction reproduces the whole printed network (74), all 18 clusters with their inverters, not just the first four the text names; (89) equals the lexicographic test on all 2^20 inputs.
**What changed:** each of the seven items' evidence names the second reading and what it checked. None is raised: they record our executions, and the printed values they cite are observed elsewhere.
**What's next:** pf0b's provisional computed content is now fully second-read except the first reading's own limitation note (the n = 6 Horn, Krom and threshold rows of Tables 3-4 remain uncomputed). Remaining unsecond-read provisional content: pf1b master-profile and Theorem 7.1.4X data, the v4f2 relations (pf2a/pf2b page alignment), pf6a and pf7a items.
**Caveats:** the 2CNF median sets are random (seed recorded); the grammar check is exhaustive only to length 7. Two slips of mine were caught by the print and corrected before any verdict: a label orientation in (63) and three bars of (71) misread at 150 dpi.
**Incidents:** none.
**Utility:** 2 | closes the last unattempted pf0b readbacks with independent, stronger checks (exhaustive where the first reading sampled).
