# T-109 — Seal Tile-graph assembly

- **Phase:** 10 — Seals
- **Depends on:** T-108, T-012, T-005
- **Architecture contracts:** RM-ARC-024
- **Requirements:** PA-SEAL-002, PA-SEAL-003, PA-SEAL-004

## Goal
Deterministically assemble a connected graph of discrete handcrafted Tile scenes using compatible directional sockets.

## Scope
- Select modules from T-108 and connect Tile identities into an abstract Map graph.
- Honor one ordinary connection per cardinal direction and module compatibility tags.
- Treat each Tile as its own local scene/geometry space; do not globally pack variable-size Tile rectangles or shapes.
- Keep topology, module metadata, weighting, seed state, and later population inputs separate.
- Use a deterministic topology stream separate from population randomness.
- Produce connection intents consumed by T-109A for reciprocal socket/entry-anchor binding.

## Out of scope
- Connection binding/entry anchors (T-109A).
- Structural validation (T-109B).
- Influence/population/persistence.

## Acceptance criteria
- [ ] A connected topology uses multiple module definitions.
- [ ] Cardinal capacity and compatibility rules are honored.
- [ ] Same seed/inputs select the same graph.
- [ ] Tile local dimensions do not participate in global overlap or packing decisions.
- [ ] Topology and population use separate deterministic streams.
- [ ] Adding unrelated content definitions does not reorder topology.

## Verification
- Tests: graph selection, connectivity, compatibility, cardinal cap, reproducibility, scene-space independence, and stream separation.

## Invariants to preserve
- A Seal Map is a MUD-room graph, not one globally packed continuous terrain plane.
