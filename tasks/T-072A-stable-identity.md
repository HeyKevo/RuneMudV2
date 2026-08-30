# T-072A — Stable identity resolution and reference integrity

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-072, T-063A
- **Architecture contracts:** RM-ARC-009
- **Requirements:** PA-WEAVE-001, PA-WEAVE-012, PA-EDIT-005, PA-VALID-002, PA-SET-002

## Goal
Apply the identity primitives to complete authored graphs and guarantee that rename, duplication, resolution, and deletion never create silent dangling references.

## Scope
- Assign `WeaveId`, `RuleId`, and `RuneInstanceId` to canonical Weave objects and prepare `RuneSetId` use for T-076.
- Resolve Routine calls and Switch Focus exits exclusively by stable ID.
- Allow non-unique display names and rename without reference changes.
- Make duplication mint a new identity for every duplicated authored object while preserving intended internal references inside the duplicate.
- Produce structured missing-ID validation errors.
- Build a referrer index across saved Weaves and future Rune Set memberships.
- Block deletion of a referenced Weave and enumerate every referrer.
- Provide model serialization round-trip tests; final file persistence remains T-122.

## Out of scope
- Rune Set active/selected deletion lifecycle (T-102).
- Editor presentation (T-101/T-102).
- Save files (T-120/T-122).

## Acceptance criteria
- [ ] Renaming a called Routine or target Focus leaves every reference valid.
- [ ] Duplicate display names resolve unambiguously by ID.
- [ ] Duplicating a Weave creates new IDs throughout with no unintended references into the original.
- [ ] Missing IDs produce structured errors naming the referrer and missing ID.
- [ ] Referenced Weave deletion is blocked and all referrers are listed.
- [ ] IDs survive a model serialization round trip.

## Verification
- Tests: rename safety, duplicate names, deep duplication, missing reference, referrer enumeration, blocked deletion, and model round trip.

## Invariants to preserve
- No reference is stored or resolved by display name.
