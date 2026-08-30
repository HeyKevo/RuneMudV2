# T-109B — Generated Map validation and deterministic graph tests

- **Phase:** 10 — Seals
- **Depends on:** T-109A
- **Architecture contracts:** RM-ARC-020, RM-ARC-024
- **Requirements:** PA-SEAL-003, PA-SEAL-004, PA-SEAL-007, PA-CORE-005

## Goal
Prove a generated Tile graph, socket binding, and local transition set are structurally valid and reproducible before Seal commit.

## Scope
- Validate reachability from the Entrance across the graph.
- Detect dangling/asymmetric connections, duplicate cardinal edges, incompatible sockets, missing/unsafe entry anchors, and references to absent Tiles.
- Compare structural identity independent of incidental ordering or map-UI layout hints.
- Verify same generation version/seed/inputs produce the same module graph and bindings.
- Confirm multiple distinct variable-size/shape modules are used as independent Tile scenes.
- Report validation failure explicitly for T-114B rollback.

## Out of scope
- Influence/population.
- A global spatial-overlap test, which is inapplicable under RM-ARC-024.

## Acceptance criteria
- [ ] Every Tile is reachable from Entrance.
- [ ] Every listed structural/socket/anchor defect is detected.
- [ ] Structural comparison ignores incidental ordering and map layout hints.
- [ ] Same identity regenerates the same graph and bindings.
- [ ] Variable-size modules remain single independent Tiles.
- [ ] Validation failure is explicit and consumable.

## Verification
- Tests: reachability, all defect cases, identity comparison, reproducibility, variable-size scene independence, and failure reporting.

## Invariants to preserve
- Determinism does not imply every changed input produces a different Map.
