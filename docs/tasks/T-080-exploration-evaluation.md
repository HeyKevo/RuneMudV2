# T-080 — Exploration evaluation model

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-079, T-020A
- **Architecture contracts:** RM-ARC-002, RM-ARC-003, RM-ARC-004, RM-ARC-021
- **Requirements:** PA-EXEC-003, PA-EXEC-005, PA-CORE-005

## Goal
Drive exploration automation from committed current-state changes while allowing active Routines to continue coherently.

## Scope
- Consume committed decision boundaries, never per-object low-level detection events.
- Recognize boundaries from Tile/perception changes, action transactions, Character self-state changes, combat start/end, and other registered authoritative state changes.
- Do not create a new boundary merely because a Reflex or Routine returns without changing authoritative state; continue the current cycle and preserve suppression.
- At every new boundary, evaluate eligible Reflexes before continuing an active Routine or the current Focus.
- If no Reflex interrupts, allow an active uninterrupted Routine to continue from its transient next node under RM-ARC-021.
- Coalesce one transaction's reasons and evaluate one immutable Known State version.
- Avoid timed busy-spin and keep decisions deterministic.
- Trace trigger reasons, active activation type, and continuation choice.

## Out of scope
- Priority/condition selection details (T-081/T-081A).
- Combat turn evaluation (T-089).
- Runaway thresholds (T-088).

## Acceptance criteria
- [ ] Every authoritative change produces one boundary and one snapshot version.
- [ ] A no-state-change Routine/Reflex return does not reset suppression or create a new cycle.
- [ ] Reflexes evaluate before active Routine continuation and before Focus.
- [ ] An uninterrupted multi-step Routine can continue across state-change boundaries when no higher Reflex interrupts it.
- [ ] Detection enumeration order cannot outrank rule priority.
- [ ] No polling/busy-spin path exists.

## Verification
- Tests: coalescing, no-state-change Return, Reflex-before-Routine/Focus, multi-step Routine continuation, atomic dual detection, and determinism.

## Invariants to preserve
- The abandoned millisecond Rune polling model must not return.
