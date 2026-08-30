# T-080 — Exploration evaluation model

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-079, T-020A
- **Architecture contracts:** RM-ARC-002, RM-ARC-004
- **Requirements:** PA-EXEC-003, PA-EXEC-005, PA-CORE-005

## Goal
Drive automation outside combat from meaningful events and state changes, never from a millisecond polling loop.

## Scope
- Consume the committed decision boundaries published by T-020A. Do not subscribe to individual low-level
  detection events and evaluate once per event.
- Define the state changes that produce a boundary: entering a Tile, perception committing a change, an
  action completing, health changing, inventory changing, and a Reflex finishing.
- Coalesce every trigger arising from one authoritative simulation transaction into one decision boundary
  carrying multiple reasons, evaluated against exactly one committed Known State version (RM-ARC-004).
- At each decision boundary, evaluate eligible Reflexes in priority order before continuing the current Focus.
- Ensure no busy-spin loop exists; evaluation responds to events and state changes.
- Make evaluation deterministic: the same Known State, Rune Set, and priorities produce the same decision.
- Trace each decision point with its trigger.

## Out of scope
- Perception commit and boundary publication (T-020A).
- Attempted-rule suppression and fallthrough (T-081A).
- Combat evaluation (T-089).
- Runaway protection (T-088).

## Acceptance criteria
- [ ] Each listed state change produces exactly one decision boundary.
- [ ] One gather action changing inventory, Node availability, Skill experience, and Known State produces one
      boundary carrying several reasons, not several boundaries.
- [ ] A Tile holding both an Iron Node and a hostile evaluates both against one committed snapshot, and the
      outcome depends only on rule priority, never on detection order.
- [ ] Reflexes evaluate before the Focus at every decision boundary.
- [ ] No polling loop or busy-spin exists in the runtime.
- [ ] Repeating the same state produces the same decision.

## Verification
- Tests: one boundary per state change, coalescing of a multi-effect action, order independence for the
  dual-detection Tile, Reflex-before-Focus ordering, absence of a timed polling path, and determinism across
  repeated runs.

## Invariants to preserve
- The abandoned per-Rune millisecond polling model must not be reintroduced.
