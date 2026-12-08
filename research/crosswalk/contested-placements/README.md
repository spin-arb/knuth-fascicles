# Contested placements: ten facets settled, and an exit for placements readers reject

**Question** (frontier/claims/contested-placements.toml, from the 8 December synthesis's finding
R4). Ten classification facets stood contested across investigations and stayed `provisional`
because the schema had nothing weaker than `relatedMatch` and no withdrawn state. Give each a
further reading against the pinned authority and the located text, and decide how the schema
records a placement that readers reject. Frozen rule and budget: [LOG.md](LOG.md).

**Result.** All ten end in one of the three frozen outcomes.

| concept | facet | outcome | why |
|---|---|---|---|
| two-adic-integers | MSC 11E95 relatedMatch | **withdrawn** | 11E95 sits under 11Exx forms and linear algebraic groups; pf1a p.2 uses 2-adic integers as infinite bit strings for &, \|, xor. Two earlier readers and this one reject it. |
| two-adic-integers | MSC 11D88 relatedMatch | **withdrawn** | 11D88 sits under 11Dxx Diophantine equations; pf1a poses none. Same three readings. |
| family-algebra | MSC 05A18 relatedMatch | **withdrawn** | pf1b exercise 203 (p.70) defines union, join, meet and delta on families of subsets, not partitions. 06E30 stays. |
| multiple-precision-division | MSC 11A63 broadMatch | **corrected** to relatedMatch, plus 65Y04 broadMatch | 11A63 (radix representation; digital problems) does not contain a division step, but the record works on radix-b digits; 65Y04 (numerical algorithms for computer arithmetic) does contain it. |
| leading-digit-quotient-estimate | MSC 11A63 broadMatch | **corrected**, as above | err2.textxt 2.271 eq. (2) |
| two-leading-digit-quotient-estimate | MSC 11A63 broadMatch | **corrected**, as above | err2.textxt 2.271 eq. (3) |
| theorem-4-3-1b | MSC 11A63 broadMatch | **corrected**, as above | err2.textxt 2.271 Theorem B, 2.272 step D3 |
| reliability-polynomial | MSC 62N05 relatedMatch | **kept** (observed) | The objection is about containment; relatedMatch asserts association. pf1b p.9 calls F the reliability polynomial (the probability a random subgraph is connected), and 62N05 and 90B25 cross-refer in the authority's own descriptions. |
| n-queens-problem | en:Eight_queens_puzzle closeMatch | **kept**, raised to observed | en:N-queens_problem redirects to the article; its body has 'Existence of solutions' and 'Counting solutions for other sizes n'. Third reading agreeing with closeMatch. |
| n-queens-problem | Wikidata Q623317 closeMatch | **kept**, raised to observed | The item's aliases include 'N queens problem' and 'N queens puzzle'. pf5b p.3 poses n queens on an n x n board. |

**Rule** (now in [inventory/README.md](../../../inventory/README.md), under Standing): a facet that
two readers in separate readings judge outside the concept's subject is removed from the record,
and the withdrawing investigation copies the removed line verbatim with its reason into its own
`withdrawals.tsv` ([data/withdrawals.tsv](data/withdrawals.tsv)) and names it in its delta. No new
standing value, so no existing record migrates and the validator accepts it unchanged. One
reader's objection keeps the facet provisional; an objection answered on the merits keeps it.

**Not done.** 2-adic integers now has no MSC placement. 12J25 'Non-Archimedean valued fields' (read
in the pinned file) and 11S (local fields) are candidates for a first placement; not added here,
so as not to open a new one-reader placement inside a claim meant to close contests.

Files: [LOG.md](LOG.md), [findings.tsv](findings.tsv), [data/changes.tsv](data/changes.tsv) (every
edited facet line, before and after), [data/withdrawals.tsv](data/withdrawals.tsv),
[tools/settle.py](tools/settle.py) (the edit, reproducible from the claim's base).
