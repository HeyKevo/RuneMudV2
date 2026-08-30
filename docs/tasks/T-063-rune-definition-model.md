# T-063 — Rune definition model and categories

- **Phase:** 6 — Rune content model
- **Depends on:** T-062, T-006
- **Requirements:** PA-RUNE-001, PA-RUNE-002, PA-RUNE-003, PA-CORE-006

## Goal
Define the extensible Rune content model and category vocabulary without hard-coding a final catalogue.

## Scope
- Define a Rune definition with stable registry definition ID, display data, category, typed input/output declarations, legal contexts, ownership requirement, and parameter schema.
- Support open categories including Trigger, Condition, Selector, Value, Logic/Operator, Action, Call/Flow, and Exit.
- Keep definition identity separate from the later player-authored `RuneInstanceId` provided by T-063A.
- Register Rune definitions through the content registry.
- Keep current examples representative rather than exhaustive.

## Out of scope
- Authored-object identity primitives (T-063A).
- Typed connection rules (T-064).
- Actual Rune content (T-067 through T-071).

## Acceptance criteria
- [ ] Rune definitions are data-driven and registry-addressed.
- [ ] Categories are open and no switch exhaustively defines the future catalogue.
- [ ] Definition identity and authored instance identity are distinct concepts.
- [ ] A new Rune definition can be added through data alone.

## Verification
- Tests: data-only registration, open category extension, identity distinction, and parameter schema.

## Invariants to preserve
- Representative pre-alpha Runes never become a closed final list.
