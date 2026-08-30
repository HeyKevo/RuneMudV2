# T-060 — Combat conclusion and placeholder defeat

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-051, T-025
- **Requirements:** PA-COMBAT-030, PA-COMBAT-031, PA-ITEM-004

## Goal
End an encounter cleanly when no living hostile remains, and provide a non-punishing placeholder defeat state.

## Scope
- End combat when no living hostile participant remains, tear down encounter state, and return to exploration.
- Emit a clean decision boundary event so automation re-evaluates from current state after combat.
- Make defeated enemies lootable through T-025.
- On the Character reaching zero health, produce a clear defeat state, stop automation, and return the player to a safe playable state with no permanent loss.
- Keep death and recovery rules isolated so the deferred final design can replace them.

## Out of scope
- Final death penalties, corpse recovery, and respawn design, which are deferred.

## Acceptance criteria
- [ ] Combat ends when the last living hostile is removed and exploration resumes.
- [ ] A clean re-evaluation boundary is emitted on conclusion.
- [ ] Character defeat stops automation and restores a safe playable state without permanent loss.
- [ ] Defeat handling is contained and does not embed itself in unrelated systems.

## Verification
- Tests: conclusion on last hostile removed, boundary event emission, defeat stopping automation, and containment of defeat logic.

## Invariants to preserve
- Exact death penalties and recovery rules are deferred and must not be embedded into unrelated systems.
