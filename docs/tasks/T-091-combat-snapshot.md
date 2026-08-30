# T-091 — Combat Weave snapshot and safe edit boundary

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-089, T-072A
- **Architecture contracts:** RM-ARC-014
- **Requirements:** PA-EDIT-003, PA-EDIT-004, PA-EDIT-002

## Goal
Keep an active encounter running against a fixed snapshot of its Weaves, applying edits only after a safe boundary.

## Scope
- Create the encounter's automation configuration snapshot from the selected Rune Set at combat start when
  automation is already active, or at the moment automation is first started if combat began manually
  (RM-ARC-014).
- Run the encounter against that snapshot for its entire duration; once created it remains authoritative
  until combat ends.
- Save edits made during combat immediately, but queue them to take effect after combat ends. Selecting a
  different Rune Set during combat is likewise queued and does not replace the live snapshot.
- Stop the runtime without mutating the snapshot: stopping discards transient execution state only.
- Restart during the same encounter against the same frozen snapshot, with a fresh runtime beginning from
  entry behavior; no instruction pointer, call stack, or Routine position survives.
- Discard the snapshot on combat conclusion and make queued edits and selections active.
- Store configuration only. The snapshot must have no field capable of holding an instruction pointer, call
  stack, or resumable position.
- Generalize the mechanism so any future context needing a stable snapshot can reuse it.
- Trace snapshot creation and the deferred application of edits.

## Out of scope
- The editor itself (T-093, T-093A, T-098, T-098A, T-098B).
- Manual takeover conflict detection (T-092).

## Acceptance criteria
- [ ] An edit made during combat does not alter the active encounter's behavior.
- [ ] The edit is saved and becomes active only after combat ends.
- [ ] Selecting a different Rune Set during combat is queued and leaves the snapshot unchanged.
- [ ] Starting automation for the first time during combat creates the snapshot at that moment.
- [ ] Stopping automation during combat discards runtime state without mutating the snapshot, and does not
      make queued edits active.
- [ ] Restarting during the same encounter uses the same frozen snapshot with a fresh runtime.
- [ ] The snapshot type has no field capable of holding an instruction pointer or call stack.
- [ ] The snapshot mechanism is not combat-specific in its design.
- [ ] Snapshot creation, stop, restart, and deferred application are traced.

## Verification
- Tests: mid-combat edit not affecting the encounter, queued Rune Set selection, both snapshot-creation
  timings, stop leaving the snapshot intact and queued edits inactive, restart reusing the frozen snapshot
  with a fresh runtime, structural absence of a resumable-position field, edit applying after conclusion,
  and reuse of the boundary mechanism outside combat.

## Invariants to preserve
- Combat uses a fixed Weave snapshot for the current encounter in pre-alpha.
