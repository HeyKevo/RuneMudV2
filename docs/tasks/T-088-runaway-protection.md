# T-088 — Actionless-loop and runaway protection

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-081
- **Requirements:** PA-EXEC-029, PA-EXEC-027, PA-DEBUG-007

## Goal
Detect repeated evaluation that produces no progress, and yield safely instead of freezing or burning processing time.

## Scope
- Track consecutive evaluations that produce no action, state change, wait, exit, or valid progression.
- On exceeding a configurable threshold, yield safely, report the problem in the trace, and inform the player.
- Distinguish a legitimately idle monitoring state, such as a completed Focus, from an actionless runaway.
- Ensure detection cannot be defeated by a Weave that alternates between two no-op rules.
- Keep the threshold configurable rather than a scattered constant.

## Out of scope
- Recursion rejection, which happens at validation time (T-075).

## Acceptance criteria
- [ ] An actionless evaluation cycle is detected and yields rather than freezing.
- [ ] The event is reported in the trace and surfaced to the player.
- [ ] A legitimately idle monitoring state is not falsely flagged.
- [ ] An alternating two-rule no-op cycle is still detected.

## Verification
- Tests: actionless cycle detection and yield, trace and player report, idle-state false-positive check, and the alternating no-op case.

## Invariants to preserve
- Evaluation must have a safe yield and runaway guard when no action, wait, exit, or state progression occurs.
