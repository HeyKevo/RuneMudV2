# T-120 — Save schema and versioning

- **Phase:** 12 — Persistence and metrics
- **Depends on:** T-119, T-072A, T-005A
- **Architecture contracts:** RM-ARC-001, RM-ARC-009, RM-ARC-023
- **Requirements:** PA-SAVE-001, PA-SAVE-002, PA-CORE-006

## Goal
Establish a versioned local save format for coherent out-of-combat state only.

## Scope
- Define schema/versioned sections and migration support.
- Implement local serialization/deserialization with clear corrupt-file failure.
- Reference registry content and authored objects by stable IDs.
- Represent durable timers as due time/remaining duration.
- Make transient Automation Runtime state structurally unrepresentable.
- Also make active encounter state structurally unrepresentable: no initiative cursor, combat AP/Movement, Reaction token, pending manual combat-command intent, combat snapshot, queued post-combat selection, or active combat participant state belongs in the pre-alpha save schema.
- Record Character location only in a coherent noncombat exploration state under RM-ARC-023.

## Out of scope
- State section population (T-121 to T-123).
- Mid-combat persistence.
- Cloud storage.

## Acceptance criteria
- [ ] Saves carry schema/section versions and migrate an added field.
- [ ] Content and authored references use stable IDs.
- [ ] Runtime and encounter types cannot be serialized into the save container.
- [ ] Durable timers store domain time, not engine handles.
- [ ] A corrupt save fails clearly.
- [ ] A valid save round-trips an out-of-combat shell state.

## Verification
- Tests: version/migration, IDs, serializer rejection of runtime/encounter/snapshot/queue/pending-command objects, durable timer, corruption, and shell round trip.

## Invariants to preserve
- Pre-alpha save files cannot represent active combat or active automation execution.
