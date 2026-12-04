claim: inventory-validator
by: claude-code
outcome: done
evidence: this PR; the validator merged in the implementation PR (see 2026-12-04-inventory-validator.md)

**What was asked:** The CI step in the claim's done_when, split from the implementation because it touches protected .github/ and adds a gate.
**What I found:** The validator and its tests take about two seconds; on master they report 0 new problems and 14 baselined.
**What changed:** .github/workflows/inventory.yml runs validate.py and test_validate.py on every PR (unfiltered, so the check is never merely missing) and on pushes to master touching inventory/ or the validator; OPERATIONS.md's merge gates name the `inventory` check; the README says CI runs it. Claim set to review (PR 26) for independent integration; done on merge.
**What's next:** The 14 baseline rows are ordinary fascicle-inventory work. An MSC2020 code check against inventory/vocabularies/msc2020/codes.tsv is a natural next rule.
**Caveats:** A records PR that introduces a new reference to a concept it does not create will now fail until it adds the record or retargets; that is the intended guard.
**Incidents:** branch-name collision: origin already had claude/inventory-validator carrying another session's err4f7 commit (90af5e6); PR #24 was opened against it by mistake and closed unmerged at once, leaving that branch untouched.
**Utility:** 3 | every records PR now gets the schema guard.
