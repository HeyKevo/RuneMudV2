# T-032A — Engage action and combat-initiation intent

- **Phase:** 3 — Shared action layer
- **Depends on:** T-032, T-019, T-021, T-027A
- **Architecture contracts:** RM-ARC-005, RM-ARC-006
- **Requirements:** PA-CTRL-002, PA-CTRL-003, PA-COMBAT-003, PA-EXEC-012

## Goal
Provide one normal gameplay command by which manual input, Rune automation, or non-player behavior can intentionally start combat with a known target.

## Scope
- Implement an exploration-context `Engage` action through the shared action pipeline.
- Require a current known target context identifying a combat-capable Entity in the current Tile. A request with no target is not addressable and cannot execute.
- For the representative pre-alpha path, allow automated Engage only against a known hostile selector result. Keep the relationship/confirmation policy replaceable for future neutral or friendly targets.
- On successful Commit, publish one typed `CombatInitiationIntent` carrying initiator, target, source, Tile, and reason. Do not deal damage or execute a combat Ability outside an encounter.
- Make manual, Rune, and non-player requests use the same action and event.
- Return a typed soft result when the target is lost or no longer legally engageable before Commit.
- Trace the request, resolved target, source, and emitted intent.

## Out of scope
- Creating the encounter and enrolling Tile participants (T-046).
- Combat abilities and turn actions (T-057 onward).
- Final rules for attacking non-hostile Entities.

## Acceptance criteria
- [ ] Manual and automated Engage requests against the same known hostile emit the same `CombatInitiationIntent`.
- [ ] Engage cannot be issued without a valid known target context.
- [ ] Engage never applies damage or bypasses the later encounter/turn-authority systems.
- [ ] A target lost before Commit returns a specific result and emits no combat intent.
- [ ] The emitted intent contains initiator, target, source, Tile, and reason.

## Verification
- Tests: manual/automation parity, missing-target rejection, target-loss path, no damage outside combat, one emitted intent per committed request, and trace contents.

## Invariants to preserve
- Entering combat is a shared gameplay action, not a debug command or a side effect hidden inside a specific Rune.
