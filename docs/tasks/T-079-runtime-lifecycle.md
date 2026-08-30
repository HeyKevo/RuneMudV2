# T-079 — Automation Runtime lifecycle

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-078
- **Requirements:** PA-CTRL-004, PA-CTRL-005, PA-CTRL-006, PA-EXEC-023, PA-EXEC-024

## Goal
Implement starting and stopping automation such that a runtime is always freshly constructed and never resumed.

## Scope
- Implement Start: construct a fresh runtime, load the selected Rune Set, inspect current Known State, and begin from each relevant Weave's entry behavior.
- Implement Stop: halt all automatic evaluation and action immediately at a safe boundary, discard all transient runtime state, and leave the player in full manual control.
- Ensure the discarded state includes active Focus progress, Routine call position, Reflex execution position, and any interrupted instruction state.
- Provide an always-available master control and a clear Off or Active state.
- Trace every start, stop, and state change.

## Out of scope
- Evaluation scheduling (T-080) and the HUD control (T-103).

## Acceptance criteria
- [ ] Start always produces a fresh runtime and never resumes a prior instruction pointer or call stack.
- [ ] Stop halts all evaluation and action and discards all transient state.
- [ ] After stop, no automatic action occurs.
- [ ] Start and stop are traced.

## Verification
- Tests: fresh-start behavior after a stop mid-Routine, complete transient-state discard, no post-stop activity, and trace emission.

## Invariants to preserve
- Persistence must never serialize an active instruction pointer or hidden call stack for later resume.
