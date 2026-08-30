# T-056 — Target shape model

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-055
- **Requirements:** PA-COMBAT-022, PA-ENTITY-003, PA-EXEC-011

## Goal
Support abilities that affect more than one target through declarative spatial patterns rather than per-ability code.

## Scope
- Define target shapes as content: single target, self, radius around the caster, and a multi-target pattern such as chain, fork, line, or cone.
- Implement resolution of a shape against current positions to produce the affected target set.
- Ensure resolution respects line of sight and occupancy where the shape requires it.
- Provide a "how many known hostiles fit this pattern" query for Rune conditions.
- Implement the representative subset sufficient for Whirlwind and Forked Lightning.

## Out of scope
- Damage, resistance, and status formulas.
- Ability content itself (T-058).

## Acceptance criteria
- [ ] Single, self, radius, and one patterned multi-target shape all resolve correctly.
- [ ] A new shape can be added as content without changing ability code.
- [ ] The fit-count query returns only known hostiles.

## Verification
- Tests: each shape resolving against a fixed layout, new-shape addition, and exclusion of unknown entities from the fit count.

## Invariants to preserve
- Target patterns are an extensible data boundary; the representative set is not exhaustive.
