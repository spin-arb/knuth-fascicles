# Second reading: the pre-fascicle 8a concept records

**Question.** Do the ten concept records defined in pre-fascicle 8a (Section 7.2.2.4, Hamiltonian
paths and cycles), with their 25 relations and 42 facets, hold up when another participant reads
them against the pinned draft and the authorities' own files, so that what checks out can move
from `provisional` to `observed`? Frozen rule, sources and budget: [LOG.md](LOG.md).

**Result.** Every facet code is in its authority with the label quoted (42/42). On reading the
cited pages, 41 placements agree and are now `observed`, with evidence that says what was checked
and that the match strength is still a classification judgement. Of the relations, two provisional
ones are now `observed` (Algorithm B is "a variant of Algorithm H", p.32; Algorithm C's step C2
gives the solver the clauses of a cycle cover, p.40), and one new observed relation records that
exercise 210 counts open knight's tours with Algorithm E+ (p.61).

**Corrections.**
- Algorithm H → ACM CCS Backtracking: relatedMatch → **broadMatch** (H is a backtrack search, with
  steps "Back up" and "Undo changes", pp.14-15); provisional until another reader agrees.
- Algorithm W "implements backtracking": observed → **provisional**. W1-W7 (p.7) are one greedy pass
  in linear time; only the paired program's name, BACK-WARNSDORF, says backtracking.
- Locators: the knight's tour enters on p.3 (its subsection starts on p.2); exercises 223-225 on
  SB(m, n) are all on p.63, not pp.62-63.

**Kept provisional.** "Solves the Hamiltonian cycle problem" for Algorithms F and W: both find
paths that are only hopefully Hamiltonian and neither decides the question (pp.7-11), so the
relation is our reading, not the text's.

**Added (provisional, one reader).** Algorithm E had only MSC 05A15; it now also has 05C45, 05C30,
CCS graph enumeration and the Hamiltonian cycle item and article, as its sibling E+ has. The
knight's tour gains Wikidata Q12524 (exactMatch) and MSC 05C45; the Hamiltonian cycle problem gains
Q987652 "Hamiltonian path problem" (closeMatch).

**Not done.** No new Wikidata lookups (the one call made was rate-limited); unit records and the
exercise table for 7.2.2.4 were outside this claim; there is no errata file for pre-fascicle 8a, so
no erratum was in range.

**Files.** `data/check-a.tsv` (mechanical check), `data/facet-verdicts.tsv`,
`data/relation-verdicts.tsv`; `tools/check.py` (takes the two authority files as arguments and
checks their digests), `tools/apply.py` (writes the verdicts, re-parses and compares every field).
