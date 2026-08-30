# T-109B — Generated Map validation and deterministic topology tests

- **Phase:** 10 — Seals
- **Depends on:** T-109A
- **Architecture contracts:** RM-ARC-020
- **Requirements:** PA-SEAL-003, PA-SEAL-004, PA-SEAL-007, PA-CORE-005

## Goal
Prove a generated Map is structurally sound and reproducible before anything is allowed to commit a Seal
against it.

## Scope
- Validate full reachability: every generated Tile is reachable from the Entrance.
- Detect and reject dangling exits and asymmetric connections.
- Implement a structural identity comparison for generated Maps, independent of incidental ordering.
- Test reproducibility under RM-ARC-020: the same generation version, seed, and relevant inputs produce a
  structurally identical result.
- Confirm a generated Map uses multiple distinct handcrafted modules of varying size and shape.
- Surface a validation failure as an explicit, reportable generation failure so T-114B can roll back.

## Out of scope
- Spatial placement itself (T-109A).
- Influence weighting (T-111) and population (T-113).
- The determinism identity model, owned by T-110.

## Acceptance criteria
- [ ] Every generated Tile is reachable from the Entrance, verified structurally.
- [ ] A dangling or asymmetric connection is detected and rejected.
- [ ] Structural identity comparison ignores incidental ordering and catches real topology differences.
- [ ] The same version, seed, and inputs regenerate a structurally identical Map.
- [ ] A generated Map demonstrably uses multiple distinct modules of varying size and shape.
- [ ] A validation failure is reported explicitly and is consumable as a generation failure.

## Verification
- Tests: reachability, dangling and asymmetric detection, structural comparison sensitivity and tolerance,
  reproducibility across repeated generation, multi-module and variable-geometry usage, and explicit
  failure reporting.

## Invariants to preserve
- Determinism means same version plus same seed plus same inputs yields the same result; it never requires
  every distinct input combination to produce a distinct Map.
- Generated results must be traversable and coherent.
