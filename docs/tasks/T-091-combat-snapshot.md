# T-091 — Combat Weave snapshot and safe edit boundary

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-089, T-072
- **Requirements:** PA-EDIT-003, PA-EDIT-004, PA-EDIT-002

## Goal
Keep an active encounter running against a fixed snapshot of its Weaves, applying edits only after a safe boundary.

## Scope
- Take a snapshot of the Weaves an encounter uses when combat begins.
- Run the encounter against the snapshot for its entire duration.
- Save edits made during combat immediately, but queue them to take effect after combat ends.
- Generalize the mechanism so any future context needing a stable snapshot can reuse it.
- Trace snapshot creation and the deferred application of edits.

## Out of scope
- The editor itself (T-093, T-098).

## Acceptance criteria
- [ ] An edit made during combat does not alter the active encounter's behavior.
- [ ] The edit is saved and becomes active after combat ends.
- [ ] The snapshot mechanism is not combat-specific in its design.
- [ ] Snapshot creation and deferred application are traced.

## Verification
- Tests: mid-combat edit not affecting the encounter, edit applying after conclusion, and reuse of the boundary mechanism outside combat.

## Invariants to preserve
- Combat uses a fixed Weave snapshot for the current encounter in pre-alpha.
