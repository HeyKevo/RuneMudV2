# T-072A — Stable identity and reference integrity

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-072
- **Architecture contracts:** RM-ARC-009
- **Requirements:** PA-WEAVE-001, PA-WEAVE-012, PA-EDIT-005, PA-VALID-002, PA-SET-002

## Goal
Give every authored object an immutable internal identity, so renaming a Weave never breaks a caller and a
deletion can never leave a silent dangling reference.

## Scope
- Assign immutable internal IDs separate from display names: `WeaveId`, `RuneSetId`, `RuleId`,
  `RuneInstanceId`, alongside the content-definition IDs the registry already provides.
- Store every Routine call, Switch Focus exit, and Rune Set membership reference by stable ID.
- Allow display names to change freely and to be non-unique.
- Make duplication mint new IDs throughout the duplicated structure.
- Produce a structured validation error for a missing or unresolvable ID reference.
- Block deletion of a referenced Weave and enumerate every referrer for the UI to display.
- Provide model-level serialization round-trip coverage for IDs at this stage; real save and load proof is
  owned by T-122.

## Out of scope
- Editor deletion presentation (T-101) and the loadout screen (T-102).
- Actual persistence (T-120 to T-122).

## Acceptance criteria
- [ ] Every authored object carries an immutable ID distinct from its display name.
- [ ] Renaming a called Routine leaves the caller valid and resolving.
- [ ] Two Weaves may share a display name without ambiguity.
- [ ] Duplicating a Weave produces entirely new IDs and no shared references into the original.
- [ ] Deleting a referenced Weave is blocked and the full referrer list is returned.
- [ ] A missing ID reference produces a structured, recoverable validation error, never a silent skip.
- [ ] A model round-trip preserves every ID.

## Verification
- Tests: ID immutability, rename-safe references, duplicate-name tolerance, duplication ID minting, blocked
  deletion with referrer enumeration, missing-reference error structure, and model serialization round-trip.

## Invariants to preserve
- Rune rules target dynamic selectors and stable authored IDs, never persistent runtime Entity IDs.
- A Routine or Focus reference is never stored by player-facing name.
