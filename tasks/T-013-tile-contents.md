# T-013 — Tile contents ownership

- **Phase:** 1 — World and Tile model
- **Depends on:** T-012
- **Requirements:** PA-TILE-003, PA-WORLD-003, PA-TILE-006

## Goal
Make the Tile the owner of everything present in it, and provide the Tile-local content queries Rune reasoning will later use.

## Scope
- Give the Tile a contents collection holding multiple Entities, Nodes, Items, containers, hazards, obstacles, and interactables simultaneously.
- Provide typed, filterable Tile-local queries over contents.
- Support adding and removing contents at runtime for spawns, depletion, pickup, and defeat.
- Keep the model open so new content categories require no change to the Tile type.

## Out of scope
- Perception filtering (T-020, T-021). This task returns full contents; Known State filtering comes later.
- Specific content types (Phase 2).

## Acceptance criteria
- [ ] One Tile can simultaneously hold multiple Entities, multiple Nodes, a container, and obstacles.
- [ ] Contents queries are Tile-local by default.
- [ ] A new content category can be added without modifying the Tile type.

## Verification
- Tests: multi-content Tile, typed filtering, runtime add and remove, and adding a new category without editing Tile.

## Invariants to preserve
- Rune reasoning about detected contents and exits is Tile-local unless a Rune explicitly has broader scope.
