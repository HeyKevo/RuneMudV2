# T-071 — Flow and exit Runes

- **Phase:** 6 — Rune content model
- **Depends on:** T-070
- **Requirements:** PA-EXEC-018, PA-EXEC-019, PA-EXEC-020, PA-WEAVE-011

## Goal
Author the flow and exit Runes that let a Weave call another Weave and terminate with defined semantics.

## Scope
- Author Call Routine as a flow Rune producing a result the caller can branch on.
- Author the four pre-alpha exits: Return, Complete, Switch Focus, and Stop.
- Define exit semantics precisely: Return schedules fresh reevaluation of the receiver, never an instruction-pointer resume; Complete marks the objective done; Switch Focus selects another named Focus and begins at its entry; Stop halts the entire runtime and alerts the player.
- Make each exit configurable and visible in the editor.

## Out of scope
- Runtime enforcement of these semantics (T-084).
- Recursion validation (T-075).

## Acceptance criteria
- [ ] All four exits and Call Routine exist as Runes with defined parameters.
- [ ] Return is documented and typed as fresh reevaluation, with no resume field anywhere in the model.
- [ ] Switch Focus references a named Focus rather than an instruction position.
- [ ] Exit configuration is exposed for the editor to display.

## Verification
- Tests: presence and parameters of each exit, absence of any instruction-pointer field, and Switch Focus referencing by name.

## Invariants to preserve
- Return means fresh reevaluation of the receiving activity, never resuming an old program counter.
