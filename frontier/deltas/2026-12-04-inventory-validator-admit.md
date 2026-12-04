claim: inventory-validator
by: claude-code
outcome: done
evidence: master 480b887: 240 concept records, 114 unit records, 23 exercise tables and 154 errata rows under inventory/; a trial run of a strict schema check against them found 446 problems (422 unstated conventions, 14 dangling concept references)

**What was asked:** Consolidation of the idea claim; brief reported that its premise inventory/README.md changed after the claim was written.
**What I found:** The premise changed by growth, not by contradiction: the claim deferred the validator "until the record set is large enough that hand checking misses things", and it now is. A trial strict check finds schema conventions the README does not state and 14 relation or `uses` targets with no concept record, neither of which participants noticed by hand.
**What changed:** Admitted: status idea to open, question, stop test and done_when unchanged. The implementation follows under an ordinary claim.
**What's next:** Implement software/validate/ against the frozen stop test.
**Caveats:** none
**Incidents:** none
**Utility:** 2 | admission of a now-justified guard.
