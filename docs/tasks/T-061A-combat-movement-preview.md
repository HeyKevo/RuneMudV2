# T-061A — Combat movement and facing preview

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-061, T-050, T-053, T-054
- **Requirements:** PA-UI-013, PA-UI-014, PA-COMBAT-014, PA-COMBAT-018

## Goal
Show the player exactly where they may move this turn and what it will cost, matching what the simulation
will actually permit.

## Scope
- Render the legal reachable area for the current actor from remaining Movement Allowance.
- Render the selected path and the allowance remaining after it.
- Show occupancy and collision restrictions, including where another combatant blocks the path.
- Show the destination facing the move will produce.
- Update the preview after each resolved movement segment and each resolved action within the turn.
- Source every value from the same legality checks the action layer uses, never a parallel calculation.

## Out of scope
- Initiative, current actor, AP, Movement Allowance, and facing display, owned by T-061.
- Action, target, line-of-sight previews and the manual Reaction prompt (T-061B).

## Acceptance criteria
- [ ] The reachable area matches exactly what the movement action will permit.
- [ ] A blocking combatant is visibly reflected in the reachable area and path.
- [ ] Remaining allowance after the previewed path is correct.
- [ ] Destination facing is shown before the move commits.
- [ ] The preview refreshes after every resolved segment and action within the turn.

## Verification
- Client run through a turn with a blocking combatant: compare the previewed reachable area, path cost, and
  destination facing against the resolved outcome after each segment. Tests for preview/legality parity.

## Invariants to preserve
- Previews must match what the simulation will actually permit.
- Movement may be split across a turn as often as legal until exhausted.
