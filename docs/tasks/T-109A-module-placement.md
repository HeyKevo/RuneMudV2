# T-109A — Module placement and socket compatibility

- **Phase:** 10 — Seals
- **Depends on:** T-109
- **Requirements:** PA-SEAL-002, PA-SEAL-003, PA-SEAL-004

## Goal
Turn the selected module topology into a legal spatial arrangement, honoring variable geometry and
reciprocal connections.

## Scope
- Place each selected module spatially according to its own size and shape, with no special-casing of large
  modules.
- Enforce socket compatibility rules between connecting module exits.
- Guarantee reciprocal connections: a North exit into a module implies the matching South exit back.
- Reject overlapping placements and retry or backtrack deterministically within the generation stream.
- Enforce the one-exit-per-cardinal-direction rule during placement.
- Draw all randomness from the same seeded generation stream used for topology.

## Out of scope
- Deterministic topology selection, owned by T-109.
- Reachability and structural validation tests (T-109B).
- Population content (T-113).

## Acceptance criteria
- [ ] Modules of varying size and shape place correctly without special cases.
- [ ] Incompatible sockets are never connected.
- [ ] Every connection is reciprocal and consistent in both directions.
- [ ] An overlapping placement is rejected and resolved deterministically.
- [ ] No Tile receives two exits in the same cardinal direction.

## Verification
- Tests: variable-geometry placement, socket compatibility rejection, reciprocity in both directions,
  deterministic overlap resolution, and cardinal-cap enforcement.

## Invariants to preserve
- Tile identity and connectivity never depend on visual pixel dimensions.
- Generation inputs, module metadata, weighting, and seed state stay separable.
