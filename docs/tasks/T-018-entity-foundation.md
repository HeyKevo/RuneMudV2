# T-018 — Entity foundation and open-ended statistics

- **Phase:** 2 — Entities, Items, Nodes, Skills
- **Depends on:** T-013
- **Requirements:** PA-ENTITY-001, PA-ENTITY-002, PA-ENTITY-003

## Goal
Create the common Entity model shared by the Character, enemies, and NPCs, with room for statistics and properties not yet designed.

## Scope
- Define an Entity with runtime identity, definition reference, current Tile, position, facing, collision footprint, and health.
- Provide an open statistic/property container so Attributes, Sub-Attributes, Traits, resources, and statuses can be added later without changing the Entity type.
- Reserve the hooks later phases populate: initiative, Action Points, Movement Allowance, Skills, abilities, statuses, equipment, inventory, perception state.
- Keep runtime Entity identity internal; it must never be exposed as a player-facing Rune targeting mechanism.

## Out of scope
- Combat resources and initiative behavior (Phase 5).
- Perception state behavior (T-020).

## Acceptance criteria
- [ ] The Character and an enemy use the same Entity foundation.
- [ ] A new statistic can be added without modifying the Entity type or a fixed enum.
- [ ] Runtime Entity identity is not reachable from Rune authoring or Rune selectors.

## Verification
- Tests: shared foundation for Character and enemy, adding a new statistic without type changes, and absence of runtime-id exposure in the automation-facing API.

## Invariants to preserve
- Do not assume the current Attribute or Sub-Attribute list is complete or final.
