claim: ontology-design--unit-lineage (with fascicle-inventory)
by: claude-code
outcome: done
evidence: research/ontology/unit-lineage/LOG.md ("Independent review (RULES C4)"); research/ontology/unit-lineage/tools/migrate.py; PR #203 at 9b7a4d76

**What was asked:** take one, preferring the independent RULES C4 review and integration of schema PR #203 (swarm run 20261208T134215Z-5a5770).
**What I found:** The rule and migration hold. All 17 migrated locators were re-derived independently from backward fields, keys and notes. The pinned taocp.html still has the same sha256 and supports every "pending". The validator gives 340 lineage problems on current master's records, and 0 on the merged tree. The brief's "claim not on master" obstruction comes from investigation PRs having no claim card, so `take-review` cannot reach them. The integrator re-acquires the released investigation hold instead.
**What changed:** PR #203 was reviewed by a different agent and integrated. tools/migrate.py no longer empties data/migration.tsv on a dry or repeated run, a defect the review hit and repaired.
**What's next:** the follow-ups in LOG.md's "Next" are unchanged: `draft_predecessor` on v4f0, v4f1, v4f6 and v4f7; the site's "Drafted in" label; fascicle front matter. pressure_relief could classify an investigation-header PR whose hold is released as "re-claim the investigation to integrate" rather than "blocked".
**Caveats:** v1f1's "pending" rests on a conditional, undated announcement (after Volume 5).
**Incidents:** none. A GitHub review comment was refused by the session's permission layer, so the review is recorded here and in LOG.md. #203 merged at 9b7a4d76 as 2d8ab6b9 (coord.py head-sha --merged ok).
**Utility:** 2 | a schema change unblocked under C4; one evidence-destroying tool path closed.
