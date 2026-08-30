# T-057 — Ability model, costs, and preflight

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-056, T-049, T-028, T-047A, T-020A
- **Architecture contracts:** RM-ARC-003, RM-ARC-004, RM-ARC-005, RM-ARC-006, RM-ARC-010
- **Requirements:** PA-COMBAT-015, PA-COMBAT-026, PA-ENTITY-003, PA-RUNE-003, PA-EXEC-017

## Goal
Define data-driven combat abilities that use the shared action lifecycle and expose observable Unavailable results.

## Scope
- Define Ability data: AP/resource cost, range, target shape, LOS/facing requirements, Skill/ownership prerequisite, and effect definitions.
- Resolve through the shared action pipeline for manual and automated use.
- Require turn authority before Commit.
- Treat a valid target context with insufficient Mana/resource, zero charges, cooldown, or unmet mutable prerequisite as addressable but preflight-blocked. A submitted request returns Unavailable with the reason and consumes nothing.
- Keep a target-requiring Ability without a valid known target context unaddressable.
- Expose the same preflight preview to UI and Rune explanations.
- Publish ability-resource, cooldown, and availability changes through the authoritative state transaction so Rune decisions see one final Known State version.

## Out of scope
- Generic effects (T-057A).
- Specific abilities (T-058/T-058A).
- Final formulas and tuning.

## Acceptance criteria
- [ ] An Ability is described by data and needs no bespoke pipeline branch.
- [ ] Insufficient resources return observable Unavailable and consume nothing.
- [ ] Missing target context makes the request unaddressable rather than producing a fabricated target.
- [ ] Manual and automated Ability use resolve identically.
- [ ] A non-current actor is rejected by turn authority.
- [ ] UI preflight and submitted-action result agree.
- [ ] Ability resource/cooldown changes produce one Known State refresh with no partial availability state.

## Verification
- Tests: data-driven registration, insufficient-resource attempt, missing target, caller parity, authority rejection, preview/result agreement, and one-boundary resource/cooldown refresh.

## Invariants to preserve
- Ability prerequisites may make an action unavailable, but must never freeze or silently vanish from an otherwise eligible rule.
