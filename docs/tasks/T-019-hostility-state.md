# T-019 — Hostility and relationship state

- **Phase:** 2 — Entities, Items, Nodes, Skills
- **Depends on:** T-018
- **Requirements:** PA-ENTITY-004, PA-COMBAT-005

## Goal
Make hostility a queryable current relationship state rather than something inferred from species or Type.

## Scope
- Model an Entity's current relationship state toward the Character: hostile, friendly, neutral, or other future values.
- Allow the state to change at runtime, so a neutral Entity can become hostile and be drawn into an active encounter.
- Route all hostility questions through this state, so detection, selectors, and combat never infer hostility from a definition Type.

## Out of scope
- Combat participation rules (T-046).
- AI behavior for enemies (T-116).

## Acceptance criteria
- [ ] Two Entities of the same definition Type can hold different current relationship states.
- [ ] Relationship state can change at runtime and the change is observable.
- [ ] No detection, selector, or combat code branches on species or definition Type to decide hostility.

## Verification
- Tests: same-Type entities with differing states, runtime transition to hostile, and a code check that hostility is read only from relationship state.

## Invariants to preserve
- Hostility is state, not species.
