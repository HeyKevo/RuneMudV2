# T-081 — Rule evaluation and priority selection

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-080, T-068
- **Architecture contracts:** RM-ARC-005
- **Requirements:** PA-EXEC-002, PA-EXEC-006, PA-EXEC-007, PA-EXEC-008, PA-EXEC-009, PA-EXEC-012

## Goal
Implement deterministic Gambit-like ordered rule selection without hiding meaningful runtime failures.

## Scope
- Evaluate rules in explicit priority order against one Known State snapshot.
- Treat a rule as eligible when its trigger and conditions pass, required dynamic target context exists, its Rune/action/Routine is structurally valid and owned, and it is not suppressed this cycle.
- Make a target-requiring rule ineligible when selector/trigger context produces no valid known target.
- Do **not** remove an eligible rule solely because preflight predicts missing tool, insufficient resource, zero charges, cooldown, task-path failure, or absent route exit. Select and submit it so the action returns its typed result.
- Resolve conditions to Pass/Fail and continue after Fail.
- After selection, hand the action result to T-081A/T-083 for fallthrough or branching.
- Trace every rule, value, target eligibility, and decision.

## Out of scope
- Same-cycle suppression/fallthrough (T-081A).
- Result branches (T-083).

## Acceptance criteria
- [ ] The highest-priority eligible rule is selected deterministically.
- [ ] Failed conditions skip only their dependent behavior.
- [ ] Missing target context makes a target-requiring rule ineligible.
- [ ] A No Pickaxe or Insufficient Mana rule is selected and produces its observable result rather than being silently skipped.
- [ ] A required missing route exit is attempted so Movement Stop can consume its result.
- [ ] Rule evaluation itself has no side effects and is fully traced.

## Verification
- Tests: priority, failed condition, missing target, No Pickaxe attempt, insufficient-resource attempt, required missing exit, and trace content.

## Invariants to preserve
- “First valid executable result” includes an observable soft/hard runtime result, not only predicted success.
