# T-107 — Trace filtering and no-silent-failure enforcement

- **Phase:** 9 — Transparency and debugging
- **Depends on:** T-106
- **Requirements:** PA-DEBUG-006, PA-DEBUG-007

## Goal
Make the trace usable through filtering, and prove that nothing important can fail silently.

## Scope
- Add filtering by Weave, result, combat, movement, detection, and errors.
- Audit every core path to confirm each emits a trace entry: Rune actions, Weave exits, validation failures, Movement Stop, runaway protection, interruptions, and automation state changes.
- Ensure an unexpected implementation exception surfaces as an explicit traced failure, never as Success and never silently skipped.
- Add a test that fails if a core event type stops emitting a trace entry.

## Out of scope
- Trace persistence or export.

## Acceptance criteria
- [ ] All six filter dimensions work.
- [ ] Every listed core event emits a trace entry.
- [ ] An injected exception in an action produces an explicit traced failure, not a Success.
- [ ] A regression test guards trace emission for core event types.

## Verification
- Tests: filter behavior, per-event-type emission coverage, and injected-exception handling. Confirm the guard test fails when an emission is removed.

## Invariants to preserve
- Never turn an unexpected implementation exception into a gameplay Success or silently skip it.
