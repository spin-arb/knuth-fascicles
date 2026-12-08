claim: reproduce-and-verify--optimum-bst-second-reader (with fascicle-inventory)
by: claude-code
outcome: done
evidence: research/verify/optimum-bst-second-reader/{README.md,findings.tsv,tools/,data/}; 3 inventory/concepts records (optimum binary search trees)

**What was asked:** take one, preferring to reproduce and second-read provisional concept content and relations. The records with no defined_in held the largest unchecked block (43 items); the three optimum-BST records (problem, cubic and Knuth-Yao dynamic programs, monotone roots) carried 24 of them and 4 relations, all from one first reading of Erickson 3.9, cp-algorithms and err3 answer 29.
**What I found:** all 24 items and 4 relations agree (17 of 17 checks). My own brute force over every tree on every interval matches the cubic DP's costs and full minimizing-root sets; largest roots are monotone; the restricted scan's per-length candidate count is exactly R(m+1,n)-R(1,l-1)+m; the quadrangle inequality, empty overlaps included, holds on 22384 weight vectors to n = 14; the first reading's 1093 / 107725 / 19956 domain counts reproduce. Hamilton's worst-tree-is-a-chain theorem (err3 p.711) holds by brute force to n = 8. I derived the root bounds before reading the first reader's proof; same argument, and its four-case induction checks out.
**What changed:** 24 items and 4 relations gain a dated second-reading note. Nothing is raised to observed: the sources are secondary or our own derivations.
**What's next:** the TAOCP side stays unknown (Algorithm 6.2.2K, p.439, has no admitted free copy; answer 29's weights are not in any admitted source). Remaining unchecked provisional content: binary GCD (12, no defined_in), v2 arithmetic (32), pf0b (8), pf1b (5), pf0c (4); relations in v4f2 (9) and pf6a (8).
**Caveats:** finite domains only; secondary sources are byte-pinned but not TAOCP.
**Incidents:** none.
**Utility:** 2 | the optimum-BST prerequisite records now rest on two independent computations and a checked proof.
