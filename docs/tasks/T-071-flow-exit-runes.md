# T-071 — Flow and exit Runes

- **Phase:** 6 — Rune content model
- **Depends on:** T-070
- **Architecture contracts:** RM-ARC-009
- **Requirements:** PA-EXEC-018, PA-EXEC-019, PA-EXEC-020, PA-WEAVE-011

## Goal
Author the flow and exit Runes that let a Weave call another Weave and terminate with defined semantics.

## Scope
- Author `Call Routine` as a flow Rune, and as the only definition of it anywhere in the Rune content model.
  It produces a Routine result the caller can branch on. It is not an Action Rune and does not present itself
  as a gameplay action.
- Reference the called Routine by stable `WeaveId` from T-072A, never by display name.
- Author the four pre-alpha exits: Return, Complete, Switch Focus, and Stop.
- Define exit semantics precisely: Return schedules fresh reevaluation of the receiver, never an
  instruction-pointer resume; Complete marks the objective done; Switch Focus selects another Focus by stable
  `WeaveId` and begins at its entry, with the UI displaying that Focus's current display name; Stop halts the
  entire runtime and alerts the player.
- Make each exit configurable and visible in the editor.

## Out of scope
- Runtime enforcement of these semantics (T-084).
- The stable identity model itself (T-072A).
- Recursion validation (T-075).

## Acceptance criteria
- [ ] All four exits and Call Routine exist as Runes with defined parameters.
- [ ] Return is documented and typed as fresh reevaluation, with no resume field anywhere in the model.
- [ ] Switch Focus references a Focus by stable `WeaveId`, never by display name or instruction position.
- [ ] Renaming the target Focus leaves the Switch Focus exit valid and resolving.
- [ ] `Call Routine` exists in exactly one Rune category and references its target by `WeaveId`.
- [ ] Exit configuration is exposed for the editor to display.

## Verification
- Tests: presence and parameters of each exit, absence of any instruction-pointer field, Switch Focus and
  Call Routine referencing by stable ID, rename safety, and a check that `Call Routine` is defined in only
  one Rune category.

## Invariants to preserve
- Return means fresh reevaluation of the receiving activity, never resuming an old program counter.
- No Weave reference is ever stored by display name.
