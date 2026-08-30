# T-050 — Split movement and in-turn re-evaluation

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-049, T-014
- **Architecture contracts:** RM-ARC-010
- **Requirements:** PA-COMBAT-014, PA-COMBAT-016, PA-COMBAT-002

## Goal
Allow a combatant to divide its movement freely before, between, and after actions within one turn.

## Scope
- Represent movement consumption as repeated segments drawn from the remaining allowance.
- Permit any number of movement segments while allowance remains and each path is legal.
- Provide a decision point after each resolved movement segment and each resolved action, so the actor may continue.
- Validate every segment against current collision and occupancy at the moment it is requested.
- Validate the actor's turn authority for every segment, so a non-current actor cannot move even by
  constructing the request directly (RM-ARC-010).

## Out of scope
- Automated turn control (T-089).
- Movement preview UI (T-061).

## Acceptance criteria
- [ ] A combatant can move, act, and move again in one turn while allowance remains.
- [ ] Total consumed movement never exceeds the allowance.
- [ ] Each segment is validated against state at request time, not at turn start.
- [ ] A decision point is exposed after every resolved movement and action.
- [ ] A movement segment requested by a non-current actor is rejected with an authority reason.

## Verification
- Tests: move-act-move sequence, allowance exhaustion, mid-turn state change invalidating a later segment, and decision-point emission.

## Invariants to preserve
- Movement may be split across a turn as often as legal until exhausted.
