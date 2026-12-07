# reproduce-and-verify--oeis-named-sequences-second-reader: second reading of the OEIS facets of #87

**Question.** Do the OEIS facets and the sequence/example-data verdicts written by
classification-crosswalk--oeis-named-sequences (#87, merged 2026-12-07 as 497d5a54) hold up when a
different reader re-derives every verdict blind from the concept text and re-compares every facet
against a freshly fetched OEIS entry?

**Frozen rule and budget (set before reading the first reader's verdicts or facets).**

1. *Candidate set, independently.* My own extractor (`tools/candidates.py`, written without reading
   the first reader's `tools/runs.py`) lists every concept record at the pre-merge master
   `f900b2a8` that has no OEIS facet and whose `content` text quotes a run of five or more integers
   separated by commas. The candidate set is compared with the first reader's 35.
2. *Blind verdicts.* For each candidate, before opening `data/verdicts.tsv` or `data/facets.tsv`
   of #87, I record my own verdict in `data/blind-verdicts.tsv`: *sequence* (the record indexes the
   run by a parameter or calls it a sequence) or *example data*, using #87's own rule 1 as the
   definition, since the question is whether that rule was applied faithfully.
3. *Fresh comparison.* For every facet #87 wrote, and every run I judge a sequence, the OEIS entry is
   fetched again by id (`/search?q=id:A......&fmt=json`) and pinned in `data/oeis/` with its
   SHA-256; every quoted term is compared contiguously, and the offset where the record gives one.
   Match strength is judged against #87's rule 3 (exactMatch/closeMatch/relatedMatch).
4. *Agreement.* A facet agrees when code, terms, offset and match strength all agree; a verdict
   agrees when the sequence/example-data class agrees. A disagreement is re-read once against the
   source text named in the record before it is reported. The concept records themselves are not
   edited by this investigation; a confirmed disagreement is recorded as a finding with both
   readings for the record's owner programme.

**Budget.** One session; at most 60 OEIS requests spaced at least 2 s apart; no other authority.
