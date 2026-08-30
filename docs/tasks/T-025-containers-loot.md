# T-025 — Containers, loot, and enemy drops

- **Phase:** 2 — Entities, Items, Nodes, Skills
- **Depends on:** T-024
- **Requirements:** PA-ITEM-004, PA-GATHER-001

## Goal
Let the Character obtain Items from at least one container and from defeated enemies, through a shared loot model.

## Scope
- Define a container content type with contents, interaction range, and opened/looted state.
- Define a loot source on Entities so defeat can produce Items.
- Implement a shared loot resolution path using the seeded loot random stream from T-005.
- Make loot results deterministic for a given seed.

## Out of scope
- The Open/Loot action (T-031).
- Final loot tables, rarity, and economy.

## Acceptance criteria
- [ ] A container holds Items and tracks whether it has been opened.
- [ ] A defeated enemy can yield Items through the same loot resolution path as a container.
- [ ] Loot resolution is deterministic for a given seed.

## Verification
- Tests: container open state, enemy drop through the shared path, and seeded determinism.

## Invariants to preserve
- Loot tables are data, not hard-coded content lists.
