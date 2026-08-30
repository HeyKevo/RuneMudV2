# T-063A — Authored-object identity primitives

- **Phase:** 6 — Rune content model
- **Depends on:** T-063
- **Architecture contracts:** RM-ARC-009
- **Requirements:** PA-WEAVE-001, PA-SET-002, PA-VALID-002

## Goal
Create stable identity primitives before any Rune or flow definition stores a cross-Weave reference.

## Scope
- Define immutable, strongly distinguished ID value types for `WeaveId`, `RuneSetId`, `RuleId`, and `RuneInstanceId`.
- Provide one ID-minting service suitable for creation and duplication.
- Make every ID serializable, comparable, hashable, and independent of display names.
- Provide reference-value types for a Routine target and Focus target that carry `WeaveId`, never a display name.
- Provide test helpers that deliberately create deterministic IDs without making production IDs seed-derived or name-derived.
- Do not define the Weave or Rune Set models yet; this task provides the primitives those models consume.

## Out of scope
- Assigning IDs to canonical Weave structures (T-072).
- Reference resolution, rename safety, deletion blocking, and duplication of complete authored graphs (T-072A).
- Save-file persistence (T-120 and T-122).

## Acceptance criteria
- [ ] All four ID types are distinct and cannot be accidentally interchanged without an explicit conversion.
- [ ] IDs do not change when a display name changes.
- [ ] Production IDs are not derived from names or mutable content.
- [ ] Routine and Focus references contain stable `WeaveId` values only.
- [ ] IDs round-trip through a model serializer.

## Verification
- Tests: type distinction, name independence, uniqueness, deterministic test helper, reference payload, and serializer round trip.

## Invariants to preserve
- No cross-Weave reference is ever stored by player-facing name.
