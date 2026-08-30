# T-101 — Non-destructive editing and safe live application

- **Phase:** 8 — Authoring UX
- **Depends on:** T-098B, T-093A, T-072A, T-091A
- **Architecture contracts:** RM-ARC-009, RM-ARC-022
- **Requirements:** PA-EDIT-002, PA-EDIT-003, PA-EDIT-005, PA-WEAVE-001

## Goal
Make the editor safe to experiment in and surface exactly when a saved change is active.

## Scope
- Implement undo/redo across rule and graph views on the canonical model.
- Implement duplication of a rule, Weave, and Rune Set with new stable IDs.
- Block deletion of a referenced Weave and list all referrers.
- Allow any saved Weave to be opened and edited.
- On save, consume T-091A application status and show `Saved`, `Pending Restart`, or `Queued Until Combat Ends`.
- Confirm that behavior-affecting edits to the active exploration configuration apply through the automatic safe restart; do not mutate the running graph in place.
- Keep rename-only edits immediate and reference-safe.

## Out of scope
- Rune Set selected/active deletion rules (T-102).
- Combat snapshot implementation (T-091).

## Acceptance criteria
- [ ] Undo/redo keeps both views synchronized.
- [ ] Duplicates receive new IDs.
- [ ] Referenced Weave deletion is blocked with complete referrer list.
- [ ] Any saved Weave can be edited.
- [ ] Active exploration edits display Pending Restart and apply through T-091A.
- [ ] Combat edits display Queued Until Combat Ends.
- [ ] Rename-only edits require no runtime restart and break no reference.

## Verification
- Client run exercising undo/redo, duplication, blocked deletion, active edit, combat edit, and rename; verify canonical state and runtime application status.

## Invariants to preserve
- A running graph is never mutated in place.
