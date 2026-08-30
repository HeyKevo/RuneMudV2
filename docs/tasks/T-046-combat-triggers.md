# T-046 — Combat triggers and participant activation

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-045, T-019, T-020
- **Requirements:** PA-COMBAT-003, PA-COMBAT-004, PA-COMBAT-005, PA-COMBAT-006, PA-COMBAT-008

## Goal
Start an encounter from any legitimate trigger and activate the correct participants, drawn only from the current Tile.

## Scope
- Support these triggers: the player attacks, automation elects to engage a known target, a hostile initiates, a concealed enemy attacks, or another explicit event begins hostilities.
- On start, activate all hostile enemies and player-controlled combatants currently in the Tile, including hidden and stealthed enemies internally.
- Allow an initially non-hostile Tile Entity to be drawn in later.
- Block any Entity from entering the Tile while combat is active.
- Suspend or cancel gathering, route movement, and other exploration actions when combat begins.

## Out of scope
- Initiative assignment (T-047).
- Automation engagement decisions (T-089).

## Acceptance criteria
- [ ] Each listed trigger starts an encounter.
- [ ] All eligible Tile occupants activate, including concealed ones internally.
- [ ] No Entity joins from another Tile while combat is active.
- [ ] An in-progress gather or route step suspends or cancels with an appropriate result.

## Verification
- Tests: each trigger, activation coverage including concealed entities, inter-Tile reinforcement rejection, and suspension of an in-progress exploration action.

## Invariants to preserve
- Neighboring Tiles do not send entities into the fight.
