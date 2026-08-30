# T-088 — Actionless-loop and runaway protection

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-081A
- **Architecture contracts:** RM-ARC-005, RM-ARC-019
- **Requirements:** PA-EXEC-029, PA-EXEC-027, PA-DEBUG-007

## Goal
Detect repeated evaluation that produces no progress, and yield safely instead of freezing or burning processing time.

## Scope
- Track consecutive evaluations that produce no action, state change, wait, exit, or valid progression.
- On exceeding a configurable threshold, yield safely, report the problem in the trace, and inform the player.
- Distinguish a legitimately idle monitoring state, such as a completed Focus or a Rune Set that is only
  monitoring Reflexes, from an actionless runaway. A legitimate idle state is normal: report it once and then
  remain quiet rather than alerting repeatedly.
- Distinguish a rule correctly suppressed for the remainder of a decision cycle from a runaway. Suppression is
  progress, not a stall (RM-ARC-005).
- Never apply no-progress protection to a manually controlled human turn or a pending manual Reaction
  decision (RM-ARC-019).
- Ensure detection cannot be defeated by a Weave that alternates between two no-op rules.
- Keep the threshold configurable rather than a scattered constant.

## Out of scope
- Recursion rejection, which happens at validation time (T-075).

## Acceptance criteria
- [ ] An actionless evaluation cycle is detected and yields rather than freezing.
- [ ] The event is reported in the trace and surfaced to the player.
- [ ] A legitimately idle monitoring state is not falsely flagged, and does not produce repeated alerts.
- [ ] A soft failure suppressed for the current cycle is not counted as a runaway.
- [ ] Protection never fires against a manually controlled human turn or a pending manual Reaction decision.
- [ ] An alternating two-rule no-op cycle is still detected.

## Verification
- Tests: actionless cycle detection and yield, trace and player report, idle-state false-positive check with
  no repeated alerting, suppressed-rule cycle not flagged, human-turn and manual-Reaction immunity, and the
  alternating no-op case.

## Invariants to preserve
- Evaluation must have a safe yield and runaway guard when no action, wait, exit, or state progression occurs.
- No-progress protection must never end a manually controlled human turn.
