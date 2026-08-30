# T-049 — Action Points and Movement Allowance

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-047A
- **Architecture contracts:** RM-ARC-010
- **Requirements:** PA-COMBAT-013, PA-COMBAT-015

## Goal
Give each combatant two separate per-turn resources, so movement and actions can never silently consume each other.

## Scope
- Model Movement Allowance and Action Points as distinct pools on the combat state.
- Refresh both at the start of each of that combatant's turns.
- Have actions declare their Action Point and other resource costs through the action definition from T-028.
- Deduct movement from the Movement Allowance and actions from Action Points, never interchangeably.
- Treat all values as replaceable tuning placeholders.

## Out of scope
- Split-movement mechanics (T-050).
- Final cost balance.

## Acceptance criteria
- [ ] Movement Allowance and Action Points are separate fields and separately consumed.
- [ ] Both refresh at the start of the combatant's turn.
- [ ] An action with insufficient Action Points returns Unavailable rather than partially executing.
- [ ] Costs live in data, not in code constants.

## Verification
- Tests: independent consumption, refresh, insufficient-AP Unavailable, and data-sourced costs.

## Invariants to preserve
- Movement Allowance is separate from Action Points in the combat state model.
