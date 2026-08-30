# T-076 — Rune Set model

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-074, T-072A
- **Architecture contracts:** RM-ARC-009, RM-ARC-013, RM-ARC-014
- **Requirements:** PA-SET-001, PA-SET-002, PA-SET-003, PA-SET-004

## Goal
Model the named loadout that binds Weaves, priorities, parameters, and configuration into one selectable automation configuration.

## Scope
- Define a Rune Set holding at minimum: a stable `RuneSetId`, a display name, designated starting Focus if
  any, enabled Reflex Weaves, Reflex priority order, references to required Routines, Rune parameters and
  thresholds, movement route configuration, capacity usage, and the Reaction ownership mode.
- Reference every Weave by stable `WeaveId` from T-072A, so renaming a Weave never breaks membership.
- Carry the Reaction ownership mode from RM-ARC-013, supporting at minimum Manual Reactions and Automatic
  Reactions without closing the set. The behavior of each mode is owned by T-089A.
- Support multiple named Rune Sets, created and labeled like equipment loadouts.
- Support selecting the Rune Set to run before automation starts.
- Support a Rune Set that intentionally has no starting Focus while keeping Reflexes and Routines enabled.
- Changing the selected set while automation is active outside combat may cleanly stop and restart the
  runtime. Changing it during combat queues the selection for after the encounter and must not replace the
  live encounter snapshot (RM-ARC-014).

## Out of scope
- Capacity enforcement (T-077) and the loadout UI (T-102).
- Reaction ownership behavior (T-089A) and the combat snapshot mechanism (T-091).
- Actual persistence (T-120 to T-122).

## Acceptance criteria
- [ ] A Rune Set preserves every listed field through a model serialization round trip.
- [ ] Multiple Rune Sets coexist, including two sharing a display name, distinguished by `RuneSetId`.
- [ ] A Rune Set with no starting Focus is valid and keeps Reflexes enabled.
- [ ] Renaming a member Weave leaves the Rune Set's references intact.
- [ ] The Reaction ownership mode is present, defaulted explicitly, and extensible.
- [ ] Switching the selected set outside combat stops and restarts cleanly rather than mutating a live runtime.
- [ ] Switching the selected set during combat queues it and leaves the encounter snapshot unchanged.

## Verification
- Tests: model round-trip of every field including the Reaction mode, duplicate-display-name sets, valid
  no-Focus set, rename safety of member references, clean stop-restart outside combat, and queued selection
  during combat. Final save and load proof is owned by T-122.

## Invariants to preserve
- Example loadout names are illustrations, not required presets.
- Reaction ownership modes are an open set, not a closed enum.
