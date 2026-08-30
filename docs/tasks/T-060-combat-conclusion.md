# T-060 — Combat conclusion and placeholder defeat

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-051, T-025
- **Architecture contracts:** RM-ARC-001, RM-ARC-004
- **Requirements:** PA-COMBAT-030, PA-COMBAT-031, PA-ITEM-004

## Goal
End an encounter cleanly and publish the boundary later automation/snapshot systems consume.

## Scope
- End combat when no living hostile participant remains, tear down encounter state, and return to exploration.
- Publish one `CombatConcluded` event and exactly one coalesced Known State/decision boundary after teardown.
- Apply world changes deferred by combat, such as due respawns, within that conclusion transaction.
- Make defeated enemies lootable.
- On Character zero health, enter a clear placeholder defeat state, stop automation if present, and return to a safe playable exploration state without permanent loss.
- Keep defeat policy isolated and replaceable.

## Out of scope
- Combat automation snapshot teardown and queued edit/selection activation (T-091 consumes `CombatConcluded`).
- Non-player turn driver (T-060A).
- Final death penalties or corpse recovery.

## Acceptance criteria
- [ ] Combat ends on the last living hostile and exploration resumes.
- [ ] Exactly one coalesced post-combat boundary is emitted.
- [ ] Deferred world changes apply within conclusion.
- [ ] One typed `CombatConcluded` event is available for later snapshot/runtime integration.
- [ ] Character defeat stops automation when present and restores a safe state without permanent loss.
- [ ] Defeat behavior remains isolated.

## Verification
- Tests: last-hostile conclusion, event/boundary counts, deferred respawn, lootability, defeat stop, and policy isolation.

## Invariants to preserve
- Exact death and recovery design remains deferred.
