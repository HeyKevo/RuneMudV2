# T-005A — Authoritative simulation clock

- **Phase:** 0 — Project foundation
- **Depends on:** T-005
- **Architecture contracts:** RM-ARC-001
- **Requirements:** PA-CORE-005, PA-CORE-006, PA-GATHER-004, PA-SEAL-010

## Goal
Provide the one domain clock every timed gameplay system uses, so respawn, statuses, delayed actions, and
metrics windows cannot drift apart or become untestable.

## Scope
- Define a replaceable simulation clock abstraction exposing monotonic current simulation time.
- Support scheduling by due time or callback, cancellation, pause, and resume.
- Support deterministic advancement in headless tests, with no reliance on wall-clock time.
- Provide exactly one adapter converting engine time to domain time; no other domain code touches engine
  timing APIs.
- Define the durable timer representation as a due time or remaining duration, never an engine handle.
- Define the deferral contract used when a due world event would otherwise mutate a Tile in combat: the
  event stays pending and applies at encounter end.
- Add a dependency or static check that fails when domain code references an engine timer API outside the
  adapter.

## Out of scope
- Node respawn behavior (T-024) and Seal population replenishment (T-113).
- Metrics computation (T-125).
- Combat initiative and turn sequencing, which are encounter state rather than clock-driven.

## Acceptance criteria
- [ ] Domain time advances deterministically in a headless test with no wall-clock dependency.
- [ ] Scheduling, cancellation, pause, and resume behave correctly and are covered by tests.
- [ ] A due event scheduled against a Tile in combat is deferred and applies after the encounter ends.
- [ ] A durable timer serializes as a due time or remaining duration, with no engine handle representable.
- [ ] A deliberate engine-timer reference from a domain system fails the dependency check.

## Verification
- Tests: deterministic advancement, schedule and cancel, pause and resume, combat deferral, durable timer
  representation. Introduce a deliberate engine-timer violation, confirm the check fails, then revert.

## Invariants to preserve
- Domain systems never create independent engine timers.
- Combat must not gain unexpected reinforcements from a timer (RM-ARC-001).
- Pre-alpha timing values remain provisional and data-driven.
