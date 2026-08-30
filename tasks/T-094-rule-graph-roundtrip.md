# T-094 — Rule and canonical model round trip

- **Phase:** 8 — Authoring UX
- **Depends on:** T-093
- **Requirements:** PA-UX-006, PA-EXEC-002, PA-CORE-004

## Goal
Guarantee that a simple rule and its graph form are the same object, so the two views can never drift.

## Scope
- Implement conversion from a simple rule row to the canonical Weave graph and back.
- Detect graph shapes that cannot be represented as a simple row and present them as advanced-only rather than corrupting or discarding them.
- Preserve rule order, enable state, and parameters across conversion in both directions.
- Prove equivalence at the model level, independent of UI.

## Out of scope
- Graph editing interactions (T-098).

## Acceptance criteria
- [ ] A rule authored simply and the same behavior authored in the graph produce identical canonical models.
- [ ] Round-tripping a rule preserves order, enable state, and parameters exactly.
- [ ] A graph too complex for a simple row is marked advanced rather than silently altered.

## Verification
- Tests: model-level equivalence for the same behavior from both views, round-trip fidelity, and advanced-only detection without data loss.

## Invariants to preserve
- One canonical behavior representation serves both the simple and graph interfaces.
