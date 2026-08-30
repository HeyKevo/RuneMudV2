# T-067 — Trigger and detected-state Runes

- **Phase:** 6 — Rune content model
- **Depends on:** T-065, T-021, T-020
- **Requirements:** PA-KNOW-003, PA-EXEC-003, PA-EXEC-004

## Goal
Author the trigger and detected-state Runes that let a Weave respond to current state, reading exclusively from Known State.

## Scope
- Author at minimum: Tile Entered or current Tile evaluation, Hostile Detected, Node Detected with Type selection, Combat Started, Character Turn, and Health state.
- Bind each to the corresponding Known State query or simulation event, never to raw world state.
- Ensure a detection trigger yields typed context usable by a target-requiring action.
- Emit trace entries when a trigger evaluates.

## Out of scope
- Conditions and operators (T-068).
- Runtime evaluation scheduling (T-080).

## Acceptance criteria
- [ ] Each listed trigger exists as a registered Rune.
- [ ] Detection triggers produce typed target context.
- [ ] No trigger can observe a concealed or undiscovered entity.
- [ ] Trigger evaluation is traced.

## Verification
- Tests: each trigger firing on the correct state, typed context production, exclusion of concealed entities, and trace emission.

## Invariants to preserve
- Rune triggers consume the Character-facing knowledge model, not simulation internals.
