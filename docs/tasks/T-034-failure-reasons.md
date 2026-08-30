# T-034 — Action failure reasons and messaging

- **Phase:** 3 — Shared action layer
- **Depends on:** T-027
- **Architecture contracts:** RM-ARC-005, RM-ARC-006, RM-ARC-008, RM-ARC-010
- **Requirements:** PA-UI-005, PA-UI-006, PA-EXEC-016, PA-DEBUG-007

## Goal
Establish the single catalogue of failure reasons and their player-facing text, so the same underlying failure reads the same everywhere.

## Scope
- Define reasons as extensible data with a stable key and a short display string, covering at minimum No Pickaxe, Insufficient Mana, Target Lost, No North Exit, Out Of Range, Unavailable Here, Player Override.
- Give each reason a structured category, using an open set rather than a closed enum, covering at minimum:
  - condition not met;
  - unavailable;
  - soft action failure;
  - interruption or cancellation;
  - hard Movement Stop;
  - authority rejection;
  - structural validation error.
- Keep the category set open so a new category can be registered without changing existing reasons.
- Let consumers branch on category, so the runtime can distinguish a soft fallthrough from a hard stop
  without pattern-matching on individual reason keys.
- Require every failure result to carry a reason key rather than an ad hoc string.
- Provide the display text lookup that the floating-message UI (T-043) and the explanation UI (T-105) will consume.
- Ensure a reason key never leaks unknown world state into player-facing text.

## Out of scope
- The message UI itself (T-043).
- Localization.

## Acceptance criteria
- [ ] Every failure result carries a stable reason key and a structured category.
- [ ] All seven listed categories are representable and distinguishable by consumers.
- [ ] A new reason and a new category can each be added through data alone.
- [ ] The category set is not a closed enum.
- [ ] Player-facing text for a reason contains no information the Character does not know.

## Verification
- Tests: reason key and category present on all failure paths, category-based branching, data-only reason and
  category addition, open-set enforcement, and a check that player-facing text is drawn only from the
  catalogue.

## Invariants to preserve
- Ordinary failures remain observable without terminating the runtime.
- Structured categories must not become a closed taxonomy.
