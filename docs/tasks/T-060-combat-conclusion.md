# T-060 — Combat conclusion and placeholder defeat

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-051, T-025
- **Architecture contracts:** RM-ARC-001, RM-ARC-004, RM-ARC-014
- **Requirements:** PA-COMBAT-030, PA-COMBAT-031, PA-ITEM-004

## Goal
End an encounter cleanly when no living hostile remains, and provide a non-punishing placeholder defeat state.

## Scope
- End combat when no living hostile participant remains, tear down encounter state, and return to exploration.
- Emit exactly one clean, coalesced decision boundary on conclusion so automation re-evaluates from a single
  committed Known State version, not once per teardown effect (RM-ARC-004).
- Apply any world change deferred during the encounter, such as a Node respawn or population replenishment
  that became due mid-combat, as part of conclusion (RM-ARC-001).
- Discard the encounter's automation configuration snapshot and make queued Weave edits and Rune Set
  selections active (RM-ARC-014).
- Make defeated enemies lootable through T-025.
- On the Character reaching zero health, produce a clear defeat state, stop automation, and return the player to a safe playable state with no permanent loss.
- Keep death and recovery rules isolated so the deferred final design can replace them.

## Out of scope
- The snapshot mechanism itself (T-091) and the non-player turn driver (T-060A).
- Final death penalties, corpse recovery, and respawn design, which are deferred.

## Acceptance criteria
- [ ] Combat ends when the last living hostile is removed and exploration resumes.
- [ ] Exactly one coalesced re-evaluation boundary is emitted on conclusion, not one per teardown effect.
- [ ] A world change deferred during combat applies at conclusion.
- [ ] The encounter snapshot is discarded and queued edits and selections become active.
- [ ] Character defeat stops automation and restores a safe playable state without permanent loss.
- [ ] Defeat handling is contained and does not embed itself in unrelated systems.

## Verification
- Tests: conclusion on last hostile removed, single coalesced boundary emission, application of a deferred
  respawn at conclusion, snapshot discard with queued edits activating, defeat stopping automation, and
  containment of defeat logic.

## Invariants to preserve
- Exact death penalties and recovery rules are deferred and must not be embedded into unrelated systems.
