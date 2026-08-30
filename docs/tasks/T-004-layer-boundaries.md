# T-004 — Layer boundaries and dependency direction

- **Phase:** 0 — Project foundation
- **Depends on:** T-003
- **Requirements:** PA-CORE-001, PA-CORE-006, PA-KNOW-001

## Goal
Establish the structural boundaries the rest of the project depends on, and enforce dependency direction mechanically where the toolchain allows.

## Scope
- Define and create the layers: Domain/Simulation, Content/Data, Automation (Rune runtime), Presentation/UI.
- Enforce that Domain does not reference Presentation, and that Automation reaches the world only through the Known State boundary (T-021) and the shared action layer (T-027).
- Document each layer's responsibility and what it may not own.
- Add a check (assembly definitions, project references, an architecture test, or a lint rule) that fails when the dependency direction is violated.

## Out of scope
- Implementing any of the systems that will live in these layers.

## Acceptance criteria
- [ ] Layers exist as separate compilation units or equivalently enforced modules.
- [ ] A Domain-to-Presentation reference fails the build or a test.
- [ ] Layer responsibilities are documented in the repository.

## Verification
- Introduce a deliberate violation locally, confirm it fails, then revert.

## Invariants to preserve
- Presentation may observe simulation state but is never the sole source of gameplay truth.
- Authoritative gameplay state is not duplicated across presentation, automation, and simulation.
