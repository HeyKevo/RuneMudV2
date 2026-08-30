# T-085 — Reflex interruption and single action owner

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-084, T-074, T-027A, T-081A
- **Architecture contracts:** RM-ARC-004, RM-ARC-006, RM-ARC-021
- **Requirements:** PA-WEAVE-009, PA-WEAVE-010, PA-EXEC-014, PA-EXEC-019

## Goal
Allow a higher-priority Reflex to displace lower-priority work without corrupting action results or later resuming a discarded activation.

## Scope
- Permit a higher-priority eligible Reflex to interrupt lower-priority Focus/Reflex/Routine work at a legal boundary.
- If the displaced action is uncommitted, interrupt it with no cost.
- If it is committed and atomic, let it finish with its real result, then mark the displaced Weave activation Interrupted.
- Discard displaced Routine call frames and graph cursors; preserve only the current Focus identity and permitted logical objective state such as route progress.
- After the interrupting Reflex returns, freshly reevaluate the Focus. Do not resume a displaced Routine/call node.
- Interruption alone does not create a new decision boundary; authoritative effects do. A no-state-change return continues the current cycle with suppression intact.
- Enforce one action-producing Reflex owner.
- Trace both action and activity outcomes distinctly.

## Out of scope
- Manual takeover (T-092).

## Acceptance criteria
- [ ] A higher-priority Reflex displaces lower-priority work.
- [ ] Uncommitted action interruption consumes nothing.
- [ ] A committed atomic action finishes with Success/Failed as appropriate; the owning activation separately reports Interrupted.
- [ ] Displaced Routine/caller frames are not resumed after Reflex Return.
- [ ] Focus is freshly reevaluated using current state and permitted logical objective state.
- [ ] Interruption/Return without state change preserves cycle suppression.
- [ ] Only one action-producing Reflex owns the Character.

## Verification
- Tests: both commit states, separate results, discarded nested call frames, fresh Focus evaluation, suppression preservation, single-owner enforcement, and trace distinction.

## Invariants to preserve
- A completed action result is never relabeled to describe what happened to its owning Weave.
