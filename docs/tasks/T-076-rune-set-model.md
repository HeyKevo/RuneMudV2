# T-076 — Rune Set model

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-074, T-072A, T-059A
- **Architecture contracts:** RM-ARC-009, RM-ARC-013, RM-ARC-014, RM-ARC-022
- **Requirements:** PA-SET-001, PA-SET-002, PA-SET-003, PA-SET-004

## Goal
Model a named automation loadout without prematurely implementing runtime switching, combat queuing, or persistence.

## Scope
- Define a Rune Set with stable `RuneSetId`, display name, optional starting Focus, enabled Reflexes and priority order, required Routine references, parameters/thresholds, route configuration, capacity usage, and Reaction control mode.
- Reference Weaves by stable ID.
- Allow multiple named sets and non-unique display names.
- Support a valid set with no starting Focus while Reflexes remain enabled.
- Define selection intent/value types consumed later by T-091A/T-102; do not mutate a running runtime here.
- Preserve all fields through a model serialization/DTO round trip only.

## Out of scope
- Capacity enforcement (T-077).
- Effective Reaction routing behavior (T-089A).
- Runtime set changes outside combat (T-091A).
- Combat snapshot and queued selection (T-091).
- UI (T-102) and file persistence (T-122).

## Acceptance criteria
- [ ] Every listed field is modeled and survives a model round trip.
- [ ] Duplicate display names remain distinguishable by ID.
- [ ] A no-Focus set is valid.
- [ ] Renaming member Weaves does not break membership.
- [ ] Reaction mode is explicit and extensible.
- [ ] The model itself contains no active runtime, combat snapshot, or queued-selection state.

## Verification
- Tests: field round trip, duplicate names, no-Focus set, member rename, mode extension, and absence of runtime/queue fields.

## Invariants to preserve
- A Rune Set is saved configuration, not running execution state.
