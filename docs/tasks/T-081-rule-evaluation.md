# T-081 — Rule evaluation and priority selection

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-080, T-068
- **Requirements:** PA-EXEC-006, PA-EXEC-007, PA-EXEC-008, PA-EXEC-009, PA-EXEC-002

## Goal
Implement the ordered-rule evaluation semantics that make the Gambit-like model behave predictably.

## Scope
- Evaluate rules in explicit priority order and select the first highest-priority rule with a valid, executable result.
- Resolve every condition to Pass or Fail against current Known State.
- On a failed condition, skip its dependent behavior and continue to the next eligible rule rather than halting the Weave.
- Re-evaluate current state after an action or called Routine resolves.
- Treat a rule as not selectable when its action is unavailable or its target context is missing, allowing a lower-priority rule to run.
- Trace each rule evaluated, the values used, and the pass or fail outcome.

## Out of scope
- Result branching (T-083).

## Acceptance criteria
- [ ] The first highest-priority rule with a valid executable result is selected.
- [ ] A failed condition skips only its own behavior and evaluation continues.
- [ ] An unavailable higher-priority action lets a lower-priority rule proceed.
- [ ] State is re-evaluated after each resolved action or Routine.
- [ ] Traces show rule, values, and outcome.

## Verification
- Tests: priority selection, fallback on failed condition, fallback on unavailable action, post-action re-evaluation, and trace content.

## Invariants to preserve
- A condition failure must not halt the Weave by itself.
