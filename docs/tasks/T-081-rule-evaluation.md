# T-081 — Rule evaluation and priority selection

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-080, T-068
- **Architecture contracts:** RM-ARC-005
- **Requirements:** PA-EXEC-006, PA-EXEC-007, PA-EXEC-008, PA-EXEC-009, PA-EXEC-002

## Goal
Implement the ordered-rule evaluation semantics that make the Gambit-like model behave predictably.

## Scope
- Evaluate rules in explicit priority order against exactly one committed Known State snapshot, selecting the
  first highest-priority eligible rule.
- Treat a rule as eligible only when its trigger is active, all conditions pass, required target context
  exists, the action or called Routine is structurally valid, and a side-effect-free availability check
  reports it can currently be attempted (RM-ARC-005).
- Perform that availability check through the pure query from T-027A before selecting a rule, never by
  attempting the action and observing the failure.
- Resolve every condition to Pass or Fail against that snapshot.
- On a failed condition, skip its dependent behavior and continue to the next eligible rule rather than halting the Weave.
- Re-evaluate current state after an action or called Routine resolves.
- Treat a rule as not selectable when its action is unavailable or its target context is missing, allowing a lower-priority rule to run.
- Trace each rule evaluated, the values used, and the pass or fail outcome.

## Out of scope
- Attempted-rule suppression and same-cycle fallthrough after a soft result (T-081A).
- Result branching (T-083).

## Acceptance criteria
- [ ] The first highest-priority rule with a valid executable result is selected.
- [ ] A failed condition skips only its own behavior and evaluation continues.
- [ ] An unavailable higher-priority action lets a lower-priority rule proceed, decided by the pure
      availability check and without attempting the action.
- [ ] The availability check produces no observable side effect.
- [ ] All five eligibility conditions are required; failing any one makes a rule unselectable.
- [ ] State is re-evaluated after each resolved action or Routine.
- [ ] Traces show rule, values, and outcome.

## Verification
- Tests: priority selection, fallback on failed condition, fallback on unavailable action via the pure check,
  side-effect freedom of that check, each eligibility condition gating selection, post-action re-evaluation,
  and trace content.

## Invariants to preserve
- A condition failure must not halt the Weave by itself.
