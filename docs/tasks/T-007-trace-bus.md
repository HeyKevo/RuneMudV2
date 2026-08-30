# T-007 — Diagnostics and execution trace bus

- **Phase:** 0 — Project foundation
- **Depends on:** T-004
- **Architecture contracts:** RM-ARC-004, RM-ARC-006, RM-ARC-007, RM-ARC-010, RM-ARC-014
- **Requirements:** PA-DEBUG-003, PA-DEBUG-004, PA-DEBUG-005, PA-DEBUG-007

## Goal
Create the ordered trace channel every later system writes to, before those systems exist, so no behavior is added without observability.

## Scope
- Define a structured trace entry: monotonic sequence number, timestamp, category, severity, message, and a structured context payload.
- Provide an in-memory ordered sink with a bounded buffer and a subscription mechanism for a future UI panel.
- Reserve the context fields later tasks will populate: current Tile, combat/turn, active Rune Set, Weave, rule, evaluated values, result.
- Reserve the additional structured fields the revised runtime contracts require:
  - decision-cycle ID;
  - Known State version;
  - coalesced trigger reasons;
  - action lifecycle stage;
  - action control claims;
  - turn-authority and reaction-authority context;
  - configuration snapshot ID where applicable.
- Keep these fields optional and structured, so a system that does not yet exist simply leaves them unset.
- Separate player-facing explanation entries from development-only entries so player-facing output can never carry unknown world state.

## Out of scope
- The debug panel UI (T-106) and the player explanation UI (T-105).

## Acceptance criteria
- [ ] Entries are retrievable in exact emission order with a timestamp or deterministic sequence timing.
- [ ] Entries carry structured context rather than only a formatted string.
- [ ] Player-facing and development-only entries are separable by query.
- [ ] Every reserved context field is representable and queryable, including when unset.
- [ ] No reserved field can carry an omniscient value into the player-facing channel.

## Verification
- Tests: emission ordering, buffer bounding behavior, player-facing versus development separation, and
  round-tripping of every reserved context field including the unset case.

## Invariants to preserve
- No Rune action, Weave exit, validation failure, Movement Stop, or runtime protection event may fail silently in development builds.
