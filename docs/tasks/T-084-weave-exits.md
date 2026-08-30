# T-084 — Weave exits

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-083, T-071, T-081A
- **Architecture contracts:** RM-ARC-005, RM-ARC-009
- **Requirements:** PA-EXEC-018, PA-EXEC-019, PA-EXEC-020, PA-WEAVE-006

## Goal
Implement runtime behavior for the four pre-alpha exits, with Return meaning fresh reevaluation and never an instruction-pointer resume.

## Scope
- Return: hand control back to the caller or previously interrupted activity and schedule a fresh evaluation
  of it from current state. Fresh reevaluation must still honor the current decision cycle's attempted-rule
  suppression: a rule already suppressed in the still-active cycle is not immediately reselected
  (RM-ARC-005).
- Complete: mark the current objective complete. If it is a Focus and no Switch occurs, keep automation active but idle and monitoring, and alert the player that no Focus is running.
- Switch Focus: select another Focus by stable `WeaveId` and begin at its entry point.
- Stop: halt the entire Automation Runtime and alert the player.
- Trace every exit taken with its receiving activity.

## Out of scope
- Editor exposure of exits (T-095).

## Acceptance criteria
- [ ] Return causes the receiver to reevaluate from current state, provably not from a stored position.
- [ ] Complete on a Focus leaves automation active, idle, and monitoring, with a player alert.
- [ ] Switch Focus starts the new Focus at its entry point, resolved by stable ID.
- [ ] Return after a suppressed soft failure does not immediately reselect the suppressed rule.
- [ ] Stop halts the runtime and alerts the player.
- [ ] Every exit is traced.

## Verification
- Tests: Return producing a fresh evaluation after a state change, Return not reselecting a rule suppressed
  in the active cycle, Complete idle state and alert, Switch Focus entry-point start by ID, Stop halting the
  runtime, and trace emission.

## Invariants to preserve
- Return must never mean continue at the Rune where execution was interrupted.
