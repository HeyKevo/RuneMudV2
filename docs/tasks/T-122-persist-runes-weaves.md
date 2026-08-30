# T-122 — Persist Runes, Weaves, and Rune Sets

- **Phase:** 12 — Persistence and metrics
- **Depends on:** T-121
- **Requirements:** PA-SAVE-002, PA-SET-002, PA-RUNE-007, PA-WEAVE-003

## Goal
Persist the entire automation configuration, including Rune ownership and charges, with priorities intact.

## Scope
- Persist owned and unlocked Runes with their limited-use counts.
- Persist all saved Weaves with their canonical structure, role, names, and parameters.
- Persist all Rune Sets with starting Focus, enabled Reflexes, priority order, Routine references, parameters, route configuration, and capacity usage.
- Persist the selected Rune Set.
- Keep a Weave saved and loadable when it references a Rune currently at zero charges.
- Fail clearly and recoverably when a saved Weave references a definition that no longer exists.

## Out of scope
- Runtime state, which must never persist.

## Acceptance criteria
- [ ] Weave structure and Rune Set priority order survive a round trip exactly.
- [ ] Rune ownership and charge counts persist.
- [ ] The selected Rune Set persists.
- [ ] A zero-charge Weave loads intact.
- [ ] A missing referenced definition produces a clear, recoverable error.

## Verification
- Tests: structure and priority round-trip, charge persistence, selected-set persistence, zero-charge load, and missing-definition handling.

## Invariants to preserve
- Saved Weaves and Rune Sets preserve their structure and priorities.
