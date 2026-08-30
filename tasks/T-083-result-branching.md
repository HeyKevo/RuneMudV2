# T-083 — Action and Routine result branching

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-082, T-072, T-081A
- **Architecture contracts:** RM-ARC-004, RM-ARC-005, RM-ARC-006, RM-ARC-021
- **Requirements:** PA-EXEC-014, PA-EXEC-015, PA-EXEC-016, PA-EXEC-017

## Goal
Let advanced Weaves branch on real action and Routine outcomes while simple rules retain automatic fallthrough.

## Scope
- Propagate Success, Failed, Unavailable, Interrupted, and Cancelled with reasons.
- Allow an action node to route each result through a configured output.
- Implement synchronous Call Routine result routing:
  - create the transient call frame defined by T-072;
  - run the Routine;
  - on normal Return, deliver its result to the caller's Call Routine node;
  - traverse the matching result branch exactly once.
- Keep Routine result routing separate from resuming a discarded interrupted activation.
- When a simple rule has no explicit result branch, apply default soft fallthrough from T-081A.
- Continue within the same decision cycle after a no-state-change result/Return; create a new boundary only from authoritative state change.
- Ensure action outcome is not overwritten by a later activity interruption.

## Out of scope
- Exit effects after the branch (T-084).
- Higher-priority interruption (T-085).

## Acceptance criteria
- [ ] Every standard result and reason propagates.
- [ ] An advanced action branch selects the correct result output.
- [ ] A nested Routine returns its result to the active Call Routine node and takes the correct branch.
- [ ] This normal return does not revive any activation previously discarded by interruption or Stop.
- [ ] A simple No Pickaxe or Insufficient Mana rule falls through without explicit branch authoring.
- [ ] No-state-change branches remain in the current cycle; state-changing results create the next boundary.
- [ ] A successful committed action followed by activity interruption remains Success at the action level.

## Verification
- Tests: all result outputs, nested Routine Success/Failed returns, interrupted-frame absence, simple fallthrough, boundary behavior, and action-outcome preservation.

## Invariants to preserve
- Branchable results and no-resume-after-interruption must coexist in one model.
