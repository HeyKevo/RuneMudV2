# T-122 — Persist Runes, Weaves, and Rune Sets

- **Phase:** 12 — Persistence and metrics
- **Depends on:** T-121
- **Architecture contracts:** RM-ARC-009, RM-ARC-013
- **Requirements:** PA-SAVE-002, PA-SET-002, PA-RUNE-007, PA-WEAVE-003

## Goal
Persist the entire automation configuration, including Rune ownership and charges, with priorities intact.

## Scope
- Persist owned and unlocked Runes with their limited-use counts.
- Persist all saved Weaves with their canonical structure, role, names, and parameters.
- Persist all Rune Sets with their stable `RuneSetId`, starting Focus, enabled Reflexes, priority order,
  Routine references, parameters, route configuration, capacity usage, and Reaction ownership mode
  (RM-ARC-013).
- Persist every authored reference by stable ID, so a rename made before saving leaves callers valid after
  loading (RM-ARC-009).
- Persist a queued Rune Set selection where one exists, so a selection queued during combat is not lost.
- This task owns the final save-and-load proof for automation configuration. Earlier phases may only have
  proven model or DTO round trips.
- Persist the selected Rune Set.
- Keep a Weave saved and loadable when it references a Rune currently at zero charges.
- Fail clearly and recoverably when a saved Weave references a definition that no longer exists.

## Out of scope
- Runtime state, which must never persist.

## Acceptance criteria
- [ ] Weave structure and Rune Set priority order survive a round trip exactly.
- [ ] Rune ownership and charge counts persist.
- [ ] The selected Rune Set persists, along with any queued selection.
- [ ] Stable authored IDs survive the round trip unchanged.
- [ ] A Routine renamed before saving is still correctly referenced by its caller after loading.
- [ ] Deletion integrity holds after loading: a referenced Weave still cannot be deleted, and its referrers
      are still enumerable.
- [ ] The Reaction ownership mode persists.
- [ ] A zero-charge Weave loads intact.
- [ ] A missing referenced definition produces a clear, recoverable error.

## Verification
- Tests: structure and priority round-trip, stable ID preservation, rename safety across save and load,
  blocked deletion and referrer enumeration after loading, Reaction mode persistence, queued selection
  persistence, charge persistence, selected-set persistence, zero-charge load, and missing-definition
  handling.

## Invariants to preserve
- Saved Weaves and Rune Sets preserve their structure and priorities.
