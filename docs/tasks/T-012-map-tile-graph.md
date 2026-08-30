# T-012 — Map/Area as a Tile graph

- **Phase:** 1 — World and Tile model
- **Depends on:** T-011
- **Requirements:** PA-WORLD-003, PA-WORLD-001, PA-WORLD-002

## Goal
Model a Map/Area as a connected collection of Tiles, so towns, forests, caves, dungeons, and Seals are all Maps rather than single Tiles.

## Scope
- Define the Map/Area type owning a set of Tiles and exposing graph traversal over their exits.
- Support Maps of both authored and generated origin behind one interface.
- Provide route queries over the Tile graph, later used by route return (T-086).
- Validate that declared exits resolve to real Tiles and that reciprocal connections are consistent where intended.

## Out of scope
- Generation (Phase 10) and authored content (T-115).
- Discovery filtering (T-017).

## Acceptance criteria
- [ ] A Map contains multiple Tiles and exposes the connections between them.
- [ ] A path query between two connected Tiles returns a legal sequence of cardinal steps.
- [ ] A dangling exit reference is detected and reported.

## Verification
- Tests: multi-Tile Map construction, path query, dangling-exit detection, and an authored and generated Map behind the same interface.

## Invariants to preserve
- Maps contain Tiles; Entities, Nodes, Items, hazards, and interactables belong to a Tile rather than directly to the Map.
