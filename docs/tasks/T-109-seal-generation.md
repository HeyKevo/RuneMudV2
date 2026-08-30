# T-109 — Seal generation assembly

- **Phase:** 10 — Seals
- **Depends on:** T-108, T-012, T-005
- **Requirements:** PA-SEAL-002, PA-SEAL-003, PA-SEAL-004

## Goal
Deterministically select a connected topology of handcrafted Tile modules, before any spatial placement.
Placement is owned by T-109A and structural validation by T-109B.

## Scope
- Select modules from the T-108 module data and connect them into a connected abstract topology, honoring
  compatibility tags and the one-exit-per-cardinal-direction rule.
- Keep the topology abstract at this stage: which modules connect to which, in which direction, with no
  spatial coordinates yet.
- Keep generation inputs, module metadata, content weighting, and seed state separated so new biomes and
  modifiers can be added later.
- Draw all topology randomness from one deterministic generation stream.
- Keep population randomness on a separate stream from topology, so adding unrelated content definitions does
  not reorder the Map topology. If the two are ever intentionally coupled, that coupling must be explicit.

## Out of scope
- Spatial placement and socket geometry (T-109A).
- Reachability and structural validation tests (T-109B).
- Seed identity persistence (T-110), influence (T-111), and population (T-113).

## Acceptance criteria
- [ ] A selected topology uses multiple distinct handcrafted modules from T-108 data.
- [ ] The topology is connected and respects the one-exit-per-direction rule.
- [ ] The same seed and inputs select the same topology every run.
- [ ] Topology and population draw from separate deterministic streams.
- [ ] Adding an unrelated content definition does not reorder the selected topology.
- [ ] Generation inputs, metadata, weighting, and seed state are separable.

## Verification
- Tests: multi-module topology selection, connectivity, cardinal-cap compliance, seed reproducibility, stream
  separation, and stability of topology when unrelated content definitions are added.

## Invariants to preserve
- Generated results must be traversable and visually coherent.
- The current representative forest and resource influence is not the only supported generation category.
