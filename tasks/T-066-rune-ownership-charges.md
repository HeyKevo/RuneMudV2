# T-066 — Rune ownership, unlock sources, and charges

- **Phase:** 6 — Rune content model
- **Depends on:** T-065, T-026, T-022
- **Architecture contracts:** RM-ARC-003, RM-ARC-005, RM-ARC-006
- **Requirements:** PA-RUNE-004, PA-RUNE-005, PA-RUNE-006, PA-RUNE-007, PA-SKILL-003

## Goal
Model Rune ownership and limited-use counts separately from structural Rune definitions.

## Scope
- Model per-Character ownership with acquisition source: universal, Skill/progression grant, learned ability, found Item, quest award, or crafted.
- Support reusable and limited-use Runes.
- Validate charge availability during action preflight. A zero-charge Rune remains structurally valid but returns Unavailable when its otherwise eligible rule attempts it.
- Decrement one charge exactly at action Commit, after target and prerequisites validate; never decrement for missing target, failed prerequisite, or pre-Commit interruption.
- Do not refund a committed charge merely because the owning Weave is interrupted after the atomic action finishes.
- Keep saved Weaves intact at zero charges and make them usable again when charges return.
- Publish ownership/charge changes into Known State and a coalesced decision boundary.

## Out of scope
- Acquisition content (T-118).
- Capacity limits (T-077).

## Acceptance criteria
- [ ] Multiple acquisition sources are supported.
- [ ] A charge decrements exactly once at Commit.
- [ ] Missing target, failed prerequisite, and pre-Commit interruption do not decrement.
- [ ] Zero charges produce observable Unavailable and allow lower-priority fallthrough.
- [ ] A zero-charge Weave remains saved and becomes usable when charges return.
- [ ] Charge changes refresh Known State once per transaction.

## Verification
- Tests: sources, exactly-once Commit decrement, all no-decrement paths, zero-charge result/fallthrough, restoration, and Known State refresh.

## Invariants to preserve
- A limited-use count is gameplay state, not graph structure.
