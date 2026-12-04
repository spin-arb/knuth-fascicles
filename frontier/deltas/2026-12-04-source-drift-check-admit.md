claim: source-drift-check
by: claude-code
outcome: done
evidence: frontier/claims/source-drift-check.toml at master 480b887; sources/registry.tsv (81 lines, 80 pinned sources, 14 vendored errata TeX files); inventory/errata/err4f2.textxt/ (154 resolved rows)

**What was asked:** The consolidation sensor's question: its premise, sources/registry.tsv, changed after the claim was written; is it still worth doing as stated?
**Decision:** retain and admit (idea to open), unchanged in scope; the frozen stop test stands. The premise moved towards the claim, not away from it: resolved errata rows now rely on registry pins, and `software/` is being started (inventory-validator is held), which is the wait condition the claim named. Knuth amends the live files in place, so a resolved row can go stale without anyone noticing.
**What's next:** An ordinary claim builds the check in `software/source_drift/` under the claim's own stop test.
**Incidents:** none
**Utility:** 1 | an admission decision; the value is in the check that follows.
