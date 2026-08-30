# T-055 — Line of sight

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-053, T-010
- **Requirements:** PA-COMBAT-021, PA-KNOW-002

## Goal
Require line of sight for relevant ranged attacks, spells, detection, and targeting, demonstrating obstruction by at least one solid object.

## Scope
- Implement a line-of-sight query between two positions against the Tile's static collision.
- Let action definitions declare whether they require line of sight.
- Feed line of sight into detection so an obstructed entity is not perceived.
- Keep the rule replaceable: the final line-of-sight design is deferred.

## Out of scope
- Cover, concealment degrees, and partial obstruction rules, which are deferred.

## Acceptance criteria
- [ ] A solid object blocks line of sight between two positions.
- [ ] An action declaring a line-of-sight requirement is Unavailable against an obstructed target, with a reason.
- [ ] Detection respects obstruction.
- [ ] The rule is isolated behind one query so it can be replaced.

## Verification
- Tests: obstruction blocking, unobstructed success, action unavailability with reason, and detection respecting obstruction.

## Invariants to preserve
- Line-of-sight rules must remain an extensible boundary, not a frozen formula.
