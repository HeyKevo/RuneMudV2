# T-080 — Exploration evaluation model

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-079
- **Requirements:** PA-EXEC-003, PA-EXEC-005, PA-CORE-005

## Goal
Drive automation outside combat from meaningful events and state changes, never from a millisecond polling loop.

## Scope
- Define the decision points that trigger evaluation: entering a Tile, detecting content, completing an action, health changing, inventory changing, and a Reflex finishing.
- At each decision point, evaluate eligible Reflexes in priority order before continuing the current Focus.
- Ensure no busy-spin loop exists; evaluation responds to events and state changes.
- Make evaluation deterministic: the same Known State, Rune Set, and priorities produce the same decision.
- Trace each decision point with its trigger.

## Out of scope
- Combat evaluation (T-089).
- Runaway protection (T-088).

## Acceptance criteria
- [ ] Each listed event produces exactly one decision point.
- [ ] Reflexes evaluate before the Focus at every decision point.
- [ ] No polling loop or busy-spin exists in the runtime.
- [ ] Repeating the same state produces the same decision.

## Verification
- Tests: decision point per event, Reflex-before-Focus ordering, absence of a timed polling path, and determinism across repeated runs.

## Invariants to preserve
- The abandoned per-Rune millisecond polling model must not be reintroduced.
