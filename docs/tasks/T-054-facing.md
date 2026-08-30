# T-054 — Facing

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-053
- **Requirements:** PA-COMBAT-019, PA-COMBAT-020, PA-ENTITY-003

## Goal
Track a facing direction per combatant, independent of identity and position, and expose the relationships future mechanics will need.

## Scope
- Store facing on the Entity and update it from movement and actions.
- Provide relative-position queries: front, side, rear, and relative angle between two combatants.
- Let an action declare a facing requirement or facing effect without hard-coding a formula.
- Do not implement final flanking or backstab bonuses.

## Out of scope
- Facing display (T-061).
- Final positional bonus values, which are deferred.

## Acceptance criteria
- [ ] Facing is tracked separately from position and is changed by movement and actions.
- [ ] Front, side, and rear relationships are queryable.
- [ ] An action can declare a facing requirement through data.
- [ ] No final flanking or backstab formula is committed.

## Verification
- Tests: facing updates, relative-position correctness in all quadrants, and data-declared facing requirements.

## Invariants to preserve
- Do not hard-code final formulas for facing, flanking, or backstab.
