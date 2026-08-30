# T-091 — Combat automation snapshot and post-combat queue

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-090, T-072A
- **Architecture contracts:** RM-ARC-013, RM-ARC-014
- **Requirements:** PA-EDIT-003, PA-EDIT-004, PA-EDIT-002

## Goal
Keep combat automation configuration fixed for one encounter while allowing future edits/selections to be saved and queued.

## Scope
- Create a configuration snapshot at encounter start when automation is active, or when automation first starts during a manually begun encounter.
- Include selected Rune Set configuration, referenced Weaves, priorities, parameters, and Reaction mode.
- Keep the snapshot authoritative until `CombatConcluded` from T-060.
- Save combat-time edits and Rune Set selection changes to the repository/future queue without mutating the snapshot.
- Stop automation without mutating the snapshot; restart against the same snapshot with fresh activation state.
- On CombatConcluded, discard snapshot and activate queued configuration/selection.
- Store configuration only, no graph cursor/call stack.
- Keep snapshot and queue transient; they are excluded from persistence under RM-ARC-023.
- Trace creation, queueing, stop/restart, and activation after conclusion.

## Out of scope
- General outside-combat edit application (T-091A).
- Editor UI (T-093 onward).
- Manual takeover (T-092).

## Acceptance criteria
- [ ] Mid-combat edits and selections do not alter the encounter.
- [ ] Both snapshot creation timings work.
- [ ] Stop/restart reuses the same frozen configuration with fresh runtime state.
- [ ] CombatConcluded discards the snapshot and applies queued future configuration.
- [ ] Snapshot/queue types contain no resumable execution state and are not save-serializable.
- [ ] Reaction routing during combat uses the snapshot mode.
- [ ] All transitions are traced.

## Verification
- Tests: both creation timings, edit/selection queue, stop/restart, conclusion activation, serialization exclusion, Reaction mode, and traces.

## Invariants to preserve
- Combat configuration is fixed even though authored source documents may change.
