# T-137B — Scenario N: combat edit, stop, and restart snapshot

- **Phase:** 13 — Acceptance scenarios
- **Depends on:** T-137A, T-091, T-092
- **Architecture contracts:** RM-ARC-014
- **Requirements:** PA-EDIT-003, PA-EDIT-004, PA-CTRL-006, PA-CTRL-008, PA-EXEC-023

## Goal
Prove the encounter's automation configuration is genuinely frozen: an edit, a stop, and a restart inside
one combat all leave the active encounter behaving the same way.

## Scope
Execute and verify the scenario end to end:

1. Start automation, then begin combat, creating the encounter configuration snapshot.
2. Edit a combat Weave during the encounter.
3. Confirm the active encounter's behavior is unchanged.
4. Issue a conflicting manual command, causing full manual takeover and stopping automation.
5. Confirm the snapshot is not mutated by the stop and no execution pointer survives.
6. Restart automation during the same encounter.
7. Confirm the fresh runtime still uses the frozen snapshot and begins evaluation from entry behavior.
8. End combat.
9. Confirm the queued edit becomes active afterward.

Add an automated integration test covering every step, plus the variant where automation is first started
during combat and the snapshot is created at that moment.

## Acceptance criteria
- [ ] The mid-combat edit does not alter the active encounter's behavior.
- [ ] Stopping automation discards runtime execution state without mutating the snapshot.
- [ ] Restarting during the same encounter reuses the frozen snapshot with a fresh runtime.
- [ ] No instruction pointer, call stack, or Routine position survives the stop and restart.
- [ ] The queued edit becomes active only after combat concludes.
- [ ] Starting automation for the first time during combat creates the snapshot at that moment.
- [ ] Selecting a different Rune Set during combat queues it for after combat rather than replacing the
      live snapshot.

## Verification
- Automated integration test for the full sequence and both snapshot-creation variants, plus a client run.
  Record the exact result of each.

## Pass condition
The encounter runs on a frozen configuration snapshot through edit, stop, and restart; queued changes take
effect only after combat ends.
