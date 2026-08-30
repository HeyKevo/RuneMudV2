# T-091A — Live configuration edit application

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-091, T-079, T-027B, T-072A
- **Architecture contracts:** RM-ARC-014, RM-ARC-022
- **Requirements:** PA-EDIT-002, PA-EDIT-003, PA-EDIT-004, PA-CTRL-006, PA-EXEC-023, PA-EXEC-024

## Goal
Apply saved Weave and Rune Set edits at a coherent boundary without mutating a running decision graph or preserving stale execution state.

## Scope
- Classify a saved change as behavior-affecting or display-only.
- If automation is Off, save immediately with no runtime action.
- Outside combat, when a behavior-affecting change touches the selected Rune Set or a Weave it references, request an automatic runtime restart at the shared safe stop boundary:
  - prevent new automatic actions;
  - cancel an uncommitted action;
  - let a committed atomic action finish;
  - discard activation cursors/call frames;
  - start a fresh runtime from current Known State using the updated configuration.
- Save edits to unselected or unreferenced content without restarting the runtime.
- Treat display-name-only edits as immediate metadata changes with no restart.
- During combat, save/queue future configuration under RM-ARC-014 and do not alter or restart the live encounter snapshot.
- Expose `Saved`, `Pending Restart`, and `Queued Until Combat Ends` status for the editor/HUD.
- Trace each classification and application boundary.

## Out of scope
- Editor interactions (T-093 through T-102).
- The combat snapshot mechanism itself (T-091).
- Deletion policy (T-101 and T-102).

## Acceptance criteria
- [ ] Editing an active exploration Weave applies through a safe automatic restart and fresh evaluation.
- [ ] No old node cursor or Routine call frame survives that restart.
- [ ] Editing an unrelated saved Weave does not disturb the running configuration.
- [ ] Renaming an active Weave does not restart behavior or break references.
- [ ] A combat edit remains queued and does not alter the encounter snapshot.
- [ ] Application status is queryable for UI and every transition is traced.

## Verification
- Tests: active behavior edit, unrelated edit, rename-only edit, uncommitted and committed action boundaries, fresh runtime, combat queue behavior, and status/trace output.

## Invariants to preserve
- A running graph is never mutated in place.
- A behavior-affecting edit outside combat takes effect automatically; the player does not need to stop and start manually.
