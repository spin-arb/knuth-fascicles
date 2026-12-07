# Second reading: MSC2020 and ACM CCS facets of the pre-fascicle 6a concepts

**Question.** Do the 85 provisional MSC2020 (51) and ACM CCS 2012 (34) facets on the 30 concepts
defined in pre-fascicle 6a (Section 7.2.2.2, satisfiability) hold when another participant
re-reads them against the pinned authority files and the pinned draft? The frozen rule and budget
are in [LOG.md](LOG.md).

**Result.** All 85 codes exist with the labels and CCS paths their evidence quotes, and every CCS
id is a `skos:narrower` chain (check A, against freshly fetched files whose digests equal the
pins). Every one of the 30 concepts was found on a located pf6a page. Of the 85 match judgements
(check B), 59 agree, 23 agree with a note, and **3 disagree**:

- **satisfiability-problem → MSC 68R07 exactMatch** breaks the MSC vocabulary rule that a concept
  is narrower than its subject class; 68R07 covers every computational aspect of
  satisfiability. Now **broadMatch**.
- **sat-threshold → MSC 68Q87 closeMatch** claimed near coextension with the whole of probability
  in computer science, which lists phase transitions as one topic. Now **broadMatch**.
- **conflict-driven-clause-learning → MSC 68R07 relatedMatch** understated a family of SAT solvers
  (p.62) whose siblings, DPLL and Algorithm C, carry broadMatch, as does the record's own CCS SAT
  facet. Now **broadMatch**.

**Notes (agree, not corrected).** Fourteen facets go to CCS "Hardware → Hardware validation →
Functional verification → Theorem proving and SAT solving", the scheme's only SAT-solving concept.
Its hardware home is narrower in context than Knuth's general treatment, but its own label names
SAT solving, so the placements stand. Four SAT-only notions (clause learning, unit propagation,
pure literal, autarky) take relatedMatch to 68R07 where broadMatch would also fit. Algorithm A's
68W40 is a weak secondary placement: the text compares running times without a general analysis.
Theorem B's 05C70 and Theorem C's 05C80 rest on the matching structure of the restricted pigeonhole
axioms (p.58) and the random implication digraph of the 2SAT proof (p.52); expanders (05C48) are
used by Theorem B but no facet names them.

**What changed.** 82 agreeing facets are raised to `standing = "observed"`, the route
`inventory/vocabularies/msc2020/README.md` gives a second reader who has checked the class's scope
in the pinned file, and inventory/README.md gives for checking the primary source. Each evidence
string names this reading and the draft page. The 3 corrected facets stay `provisional`: a
correction is a new judgement. After the edit, check A passes on all 85 (`data/check-a-after.tsv`).

**Files.** `data/concepts.txt` (the range), `data/check-a.tsv` (before), `data/verdicts.tsv`,
`data/check-a-after.tsv`; `tools/check_a.py` (takes the authority files as arguments and checks
their digests), `tools/verdicts.py` (judgements and pages), `tools/apply.py` (the record edit).
