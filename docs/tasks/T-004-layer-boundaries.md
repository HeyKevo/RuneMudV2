# T-004 — Layer boundaries and dependency direction

- **Phase:** 0 — Project foundation
- **Depends on:** T-003
- **Architecture contracts:** RM-ARC-001, RM-ARC-002, RM-ARC-006, RM-ARC-010
- **Requirements:** PA-CORE-001, PA-CORE-006, PA-KNOW-001

## Goal
Establish the structural boundaries the rest of the project depends on, and enforce dependency direction mechanically where the toolchain allows.

## Scope
- Define and create the layers: Domain/Simulation, Content/Data, Automation (Rune runtime), Presentation/UI.
- Enforce that Domain does not reference Presentation, and that Automation reaches the world only through the Known State boundary (T-021) and the shared action layer (T-027).
- Document each layer's responsibility and what it may not own.
- Structurally enforce the following rules, each with its own dependency test:
  - Automation may compile against Known State but not against world internals.
  - Perception may read simulation state and publish Known State; nothing else publishes Known State.
  - Metrics may read events; Automation may not read Metrics.
  - UI may request actions but may not resolve them directly.
  - Manual, non-player AI, and Automation controllers may request actions but never bypass Turn Authority
    or the Action Pipeline.
  - Domain systems may use the simulation clock abstraction but never engine timer APIs directly.
- Add a check (assembly definitions, project references, an architecture test, or a lint rule) that fails when the dependency direction is violated.

## Out of scope
- Implementing any of the systems that will live in these layers.

## Acceptance criteria
- [ ] Layers exist as separate compilation units or equivalently enforced modules.
- [ ] A Domain-to-Presentation reference fails the build or a test.
- [ ] Layer responsibilities are documented in the repository.
- [ ] Each of the six enforced rules above has a dependency test that fails on a deliberate violation.
- [ ] Automation cannot compile against world internals or against the Metrics API.
- [ ] A controller that constructs an action bypassing Turn Authority or the Action Pipeline fails a check.
- [ ] A domain reference to an engine timer API outside the clock adapter fails a check.

## Verification
- Introduce a deliberate violation for each enforced rule locally, confirm each fails, then revert. Record
  which rules are enforced structurally and which are enforced only by test.

## Invariants to preserve
- Presentation may observe simulation state but is never the sole source of gameplay truth.
- Authoritative gameplay state is not duplicated across presentation, automation, and simulation.
- Automation reaches the world only through Known State and the shared action layer.
