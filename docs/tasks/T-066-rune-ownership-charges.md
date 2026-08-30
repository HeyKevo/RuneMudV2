# T-066 — Rune ownership, unlock sources, and charges

- **Phase:** 6 — Rune content model
- **Depends on:** T-065, T-026, T-022
- **Requirements:** PA-RUNE-004, PA-RUNE-005, PA-RUNE-006, PA-RUNE-007, PA-SKILL-003

## Goal
Model which Runes the Character owns, how they were obtained, and how limited-use charges behave, separately from Rune structure.

## Scope
- Model per-Character Rune ownership with the acquisition source: universal, Skill or progression grant, learned spell or ability, found Item, quest award, or crafted.
- Support both indefinitely reusable Runes and Runes with a limited owned quantity or charge count.
- Consume a charge only when the associated action commits successfully enough to count as an execution; never on a failed prerequisite or invalid target.
- Keep a Weave saved and intact when a limited-use Rune reaches zero, marking the Rune unavailable at runtime and usable again when charges return.
- Distinguish authoring-time validity from runtime availability.

## Out of scope
- Acquisition content itself (T-118).
- Capacity limits (T-077).

## Acceptance criteria
- [ ] Ownership supports multiple acquisition sources, with no assumption of a single method.
- [ ] A successful use decrements charges; a failed prerequisite or invalid target does not.
- [ ] Remaining uses are queryable for display.
- [ ] A Weave with a zero-charge Rune remains saved, and the Rune becomes usable again when charges return.

## Verification
- Tests: multiple sources, decrement on success only, no decrement on failure, zero-charge Weave preserved, and restoration when charges return.

## Invariants to preserve
- Ownership, unlock, and charges are modeled separately from the structural Rune definition.
