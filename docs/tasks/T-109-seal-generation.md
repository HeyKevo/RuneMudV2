# T-109 — Seal generation assembly

- **Phase:** 10 — Seals
- **Depends on:** T-108, T-012, T-005
- **Requirements:** PA-SEAL-002, PA-SEAL-003, PA-SEAL-004

## Goal
Assemble a Seal Map by selecting and connecting handcrafted Tile modules through compatible cardinal exits and placement rules.

## Scope
- Implement selection and placement of modules into a connected Map, honoring compatibility tags and the one-exit-per-direction rule.
- Guarantee the result is fully traversable: every generated Tile is reachable from the Entrance.
- Guarantee reciprocal connections are consistent and no exit dangles.
- Support variable module sizes and shapes without special-casing large modules.
- Keep generation inputs, module metadata, content weighting, and seed state separated so new biomes and modifiers can be added later.
- Draw all randomness from the seeded generation stream.

## Out of scope
- Seed identity persistence (T-110) and influence (T-111).

## Acceptance criteria
- [ ] A generated Map uses multiple distinct handcrafted modules.
- [ ] Every Tile is reachable from the Entrance and every connection is legal.
- [ ] Variable sizes and shapes are accepted without special cases.
- [ ] Generation inputs, metadata, weighting, and seed state are separable.

## Verification
- Tests: multi-module usage, full reachability, connection legality, no dangling exits, and variable-size acceptance.

## Invariants to preserve
- Generated results must be traversable and visually coherent.
