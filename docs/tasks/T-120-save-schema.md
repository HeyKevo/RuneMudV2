# T-120 — Save schema and versioning

- **Phase:** 12 — Persistence and metrics
- **Depends on:** T-119
- **Requirements:** PA-SAVE-001, PA-SAVE-002, PA-CORE-006

## Goal
Establish a versioned local save format that can grow without discarding saves during normal development.

## Scope
- Define the save container with a schema version and per-section versioning.
- Implement local save and load with clear failure on a corrupt or unreadable file.
- Provide a migration path so adding a field does not invalidate existing saves.
- Reference content by stable definition id, never by array index or runtime identity.
- Ensure no transient Automation Runtime state is representable in the format at all.

## Out of scope
- The individual state sections (T-121 to T-123).
- Cloud or account storage.

## Acceptance criteria
- [ ] Saves carry a schema version and round-trip locally.
- [ ] Adding a new field to a section does not break loading an older save.
- [ ] Content references use stable definition ids.
- [ ] The format has no field capable of holding an instruction pointer or call stack.
- [ ] A corrupt save fails clearly rather than loading a broken state.

## Verification
- Tests: round-trip, forward-compatible field addition, id-based references, and corrupt-file handling.

## Invariants to preserve
- Use versionable persistence structures so adding future data does not require discarding saves.
