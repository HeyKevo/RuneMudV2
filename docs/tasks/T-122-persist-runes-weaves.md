# T-122 — Persist Runes, Weaves, and Rune Sets

- **Phase:** 12 — Persistence and metrics
- **Depends on:** T-121
- **Architecture contracts:** RM-ARC-009, RM-ARC-013, RM-ARC-023
- **Requirements:** PA-SAVE-002, PA-SET-002, PA-RUNE-007, PA-WEAVE-003

## Goal
Persist authored automation configuration and Rune ownership while excluding all active/queued runtime state.

## Scope
- Persist owned/unlocked Runes and limited-use counts.
- Persist saved Weaves with canonical structure, IDs, role, names, parameters, calls, and exits.
- Persist Rune Sets with IDs, starting Focus, Reflex order, Routine refs, parameters, routes, capacity, and Reaction mode.
- Persist the selected Rune Set used for the next Start.
- Do **not** persist a combat snapshot, active activation, pending manual combat-command intent, pending live-edit restart, or queued post-combat Rune Set selection. Combat saves are disallowed.
- Preserve zero-charge Weaves.
- Fail clearly/recoverably on missing referenced definitions/IDs.
- Own final file save/load proof for automation configuration.

## Out of scope
- Any running execution state.

## Acceptance criteria
- [ ] Weave structure, results/exits, IDs, and Rune Set priorities round-trip exactly.
- [ ] Ownership/charges, selected set, and Reaction mode persist.
- [ ] Rename-safe references and deletion referrers survive load.
- [ ] Zero-charge Weaves remain intact.
- [ ] Missing references produce clear recoverable errors.
- [ ] No pending manual command, queued selection, snapshot, activation cursor, or call frame is serialized.

## Verification
- Tests: complete automation round trip, ID/rename/deletion integrity, charges, selected set, Reaction mode, zero charge, missing refs, and explicit exclusion of pending-command/queue/snapshot/runtime state.

## Invariants to preserve
- Persistence restores configuration, never execution.
