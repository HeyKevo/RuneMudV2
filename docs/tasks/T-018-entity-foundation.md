# T-018 — Entity foundation and open-ended statistics

- **Phase:** 2 — Entities, Items, Nodes, Skills
- **Depends on:** T-013
- **Architecture contracts:** RM-ARC-016
- **Requirements:** PA-ENTITY-001, PA-ENTITY-002, PA-ENTITY-003

## Goal
Create the common Entity model shared by the Character, enemies, and NPCs, with room for statistics and properties not yet designed.

## Scope
- Define an Entity with runtime identity, definition reference, current Tile, position, facing, collision footprint, and health.
- Own the Entity footprint foundation: use the shared footprint representation from T-010 and register every
  Entity's occupancy through T-010's dynamic occupancy seam, so Entity blocking applies during exploration
  as well as combat (RM-ARC-016). Combat adds legality rules on top of this, never a second occupancy model.
- Provide an open statistic/property container so Attributes, Sub-Attributes, Traits, resources, and statuses can be added later without changing the Entity type.
- Reserve the hooks later phases populate: initiative, Action Points, Movement Allowance, Skills, abilities, statuses, equipment, inventory, perception state.
- Keep runtime Entity identity internal; it must never be exposed as a player-facing Rune targeting mechanism.

## Out of scope
- Combat resources and initiative behavior (Phase 5).
- Combat-specific occupancy legality, adjacency, and pass-through exceptions (T-053).
- Perception state behavior (T-020, T-020A).

## Acceptance criteria
- [ ] The Character and an enemy use the same Entity foundation.
- [ ] A new statistic can be added without modifying the Entity type or a fixed enum.
- [ ] Runtime Entity identity is not reachable from Rune authoring or Rune selectors.
- [ ] An Entity's footprint registers through the shared occupancy seam, with no Entity-specific collision path.
- [ ] The Character cannot walk through an NPC during exploration, outside combat.
- [ ] Automated intra-Tile navigation routes around a blocking Entity during exploration where a path exists.

## Verification
- Tests: shared foundation for Character and enemy, adding a new statistic without type changes, absence of
  runtime-id exposure in the automation-facing API, footprint registration through the shared seam, and the
  two exploration blocking cases: manual movement blocked by an NPC and navigation routing around one.

## Invariants to preserve
- Do not assume the current Attribute or Sub-Attribute list is complete or final.
- Entity blocking is never a combat-only feature.
