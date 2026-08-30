# T-109A — Socket binding and Tile entry anchors

- **Phase:** 10 — Seals
- **Depends on:** T-109
- **Architecture contracts:** RM-ARC-017, RM-ARC-024
- **Requirements:** PA-SEAL-002, PA-SEAL-003, PA-SEAL-004

## Goal
Bind selected graph connections to compatible local exit sockets and reciprocal entry anchors without imposing global spatial placement on Tile scenes.

## Scope
- Match each topology edge to compatible source and destination cardinal sockets.
- Guarantee reciprocity: North from Tile A enters Tile B through its South entry anchor, and similarly for other directions.
- Validate local entry anchors, facing/placement, collision clearance, and transition spawn safety.
- Reject incompatible or missing sockets and retry/backtrack module selection deterministically as needed.
- Preserve special-transition extension points without forcing them into cardinal sockets.
- Store optional map-layout hints separately for the abstract map UI; never use them as authoritative gameplay geometry.

## Out of scope
- Global non-overlap packing; it is not required because Tiles are separate local scenes.
- Topology selection (T-109).
- Full Map validation (T-109B).
- Population (T-113).

## Acceptance criteria
- [ ] Every ordinary connection binds compatible reciprocal sockets and safe local entry anchors.
- [ ] Incompatible/missing sockets cause deterministic generation retry/failure.
- [ ] Variable-size and irregular Tiles require no global overlap resolution.
- [ ] Special transitions remain a separate extension point.
- [ ] Abstract map layout hints cannot alter gameplay connectivity or local geometry.

## Verification
- Tests: reciprocity in all directions, local spawn safety, incompatibility handling, variable-geometry independence, special-transition seam, and non-authoritative map layout.

## Invariants to preserve
- Tile identity/connectivity is independent of pixel dimensions and abstract map-node placement.
