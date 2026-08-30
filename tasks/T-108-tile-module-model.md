# T-108 — Tile module content model

- **Phase:** 10 — Seals
- **Depends on:** T-009, T-011, T-006
- **Requirements:** PA-SEAL-003, PA-SEAL-004, PA-CORE-006

## Goal
Define handcrafted Tile modules as generation content, with the metadata the assembler needs to connect them legally.

## Scope
- Define a Tile module template: logical bounds and shape, collision geometry, exit sockets per cardinal direction with entry points, placement rules and compatibility tags, and content spawn slots.
- Support at minimum small rooms, long corridors, irregular rooms, and large encounter spaces, none of which are split into multiple gameplay Tiles because of size.
- Add biome and theme tags so generation categories can grow beyond the representative forest set.
- Add content weighting hooks that resource influence will later adjust.
- Register modules through the content registry.

## Out of scope
- The assembly algorithm (T-109) and influence rules (T-111).

## Acceptance criteria
- [ ] All four representative module shapes are expressible, each as a single Tile.
- [ ] Modules declare exit sockets, placement compatibility, and content slots.
- [ ] Biome, theme, and weighting metadata exist and are open-ended.
- [ ] A new module is added through data alone.

## Verification
- Tests: construction of each shape as a single Tile, socket and compatibility declaration, and data-only module addition.

## Invariants to preserve
- Do not make the representative forest set the only supported generation category.
