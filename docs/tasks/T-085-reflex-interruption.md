# T-085 — Reflex interruption and single action owner

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-084, T-074, T-027A, T-081A
- **Architecture contracts:** RM-ARC-004, RM-ARC-006
- **Requirements:** PA-WEAVE-009, PA-WEAVE-010, PA-EXEC-014, PA-EXEC-019

## Goal
Let a higher-priority Reflex interrupt lower-priority work, and guarantee the interrupted work is never resumed at its old position.

## Scope
- Allow a higher-priority Reflex to interrupt a lower-priority Focus, Reflex, or Routine when its trigger requires immediate handling.
- Interrupt the displaced work through the shared action lifecycle: cancel an uncommitted action with no cost
  consumed, and let an already committed atomic action resolve before reporting `Interrupted` (RM-ARC-006).
- Return Interrupted from the displaced work, with a reason.
- Discard the interrupted activity's execution position entirely.
- Schedule a new decision boundary only after the interrupting action changes authoritative state or exits;
  interruption alone is not a state change (RM-ARC-004).
- When control returns, reevaluate the receiving activity from its entry or current logical state.
- Enforce that only one action-producing Reflex controls the Character at a time.
- Trace every interruption with the interrupting and interrupted Weaves.

## Out of scope
- Manual takeover, which is a separate hard stop (T-092).

## Acceptance criteria
- [ ] A higher-priority Reflex interrupts lower-priority work.
- [ ] The interrupted work returns Interrupted with a reason.
- [ ] Nothing resumes at the interrupted instruction.
- [ ] An uncommitted interrupted action consumes no cost, Item, or limited-use charge.
- [ ] Interruption alone does not schedule a new decision boundary; the interrupting action's state change or
      exit does.
- [ ] Only one action-producing Reflex owns the Character at a time.

## Verification
- Tests: interruption by priority, Interrupted result, absence of resume, single-owner enforcement, and trace emission.

## Invariants to preserve
- Interrupted work is not resumed at its old instruction pointer.
