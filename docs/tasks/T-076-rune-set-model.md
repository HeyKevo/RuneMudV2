# T-076 — Rune Set model

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-074
- **Requirements:** PA-SET-001, PA-SET-002, PA-SET-003, PA-SET-004

## Goal
Model the named loadout that binds Weaves, priorities, parameters, and configuration into one selectable automation configuration.

## Scope
- Define a Rune Set holding at minimum: name, designated starting Focus if any, enabled Reflex Weaves, Reflex priority order, references to required Routines, Rune parameters and thresholds, movement route configuration, and capacity usage.
- Support multiple named Rune Sets, created and labeled like equipment loadouts.
- Support selecting the Rune Set to run before automation starts.
- Support a Rune Set that intentionally has no starting Focus while keeping Reflexes and Routines enabled.
- Changing the selected set while automation is active may cleanly stop and restart the runtime.

## Out of scope
- Capacity enforcement (T-077) and the loadout UI (T-102).

## Acceptance criteria
- [ ] A Rune Set preserves every listed field through save and load.
- [ ] Multiple named Rune Sets coexist.
- [ ] A Rune Set with no starting Focus is valid and keeps Reflexes enabled.
- [ ] Switching the selected set during automation stops and restarts cleanly rather than mutating a live runtime.

## Verification
- Tests: field round-trip, multiple sets, valid no-Focus set, and clean stop-restart on selection change.

## Invariants to preserve
- Example loadout names are illustrations, not required presets.
