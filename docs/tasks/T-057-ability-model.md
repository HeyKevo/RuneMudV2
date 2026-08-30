# T-057 — Ability model and costs

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-056, T-049, T-028
- **Requirements:** PA-COMBAT-015, PA-COMBAT-026, PA-ENTITY-003, PA-RUNE-003

## Goal
Define abilities as content built on the shared action model, declaring their costs, range, target shape, and requirements.

## Scope
- Define an ability definition: Action Point cost, resource cost, range, required target shape, line-of-sight requirement, facing requirement, and Skill or ownership prerequisite.
- Resolve abilities through the shared action pipeline so manual and automated use are identical.
- Return Unavailable with a reason when a cost or prerequisite is unmet, without consuming anything.
- Expose the availability query the combat UI and Rune palette will use.

## Out of scope
- Specific abilities (T-058).
- Final damage and balance values.

## Acceptance criteria
- [ ] An ability is fully described by data and needs no bespoke pipeline code.
- [ ] Insufficient resources return Unavailable with a reason and consume nothing.
- [ ] Manual and automated use resolve identically.
- [ ] A new ability can be added through data alone.

## Verification
- Tests: data-driven ability resolution, Unavailable with no consumption, manual/automation parity, data-only ability addition.

## Invariants to preserve
- Abilities and Entities expose properties for future mechanics without freezing current formulas.
