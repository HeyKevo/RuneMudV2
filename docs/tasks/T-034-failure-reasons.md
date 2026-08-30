# T-034 — Action failure reasons and messaging

- **Phase:** 3 — Shared action layer
- **Depends on:** T-027
- **Requirements:** PA-UI-005, PA-UI-006, PA-EXEC-016, PA-DEBUG-007

## Goal
Establish the single catalogue of failure reasons and their player-facing text, so the same underlying failure reads the same everywhere.

## Scope
- Define reasons as extensible data with a stable key and a short display string, covering at minimum No Pickaxe, Insufficient Mana, Target Lost, No North Exit, Out Of Range, Unavailable Here, Player Override.
- Require every failure result to carry a reason key rather than an ad hoc string.
- Provide the display text lookup that the floating-message UI (T-043) and the explanation UI (T-105) will consume.
- Ensure a reason key never leaks unknown world state into player-facing text.

## Out of scope
- The message UI itself (T-043).
- Localization.

## Acceptance criteria
- [ ] Every failure result carries a stable reason key.
- [ ] A new reason can be added through data alone.
- [ ] Player-facing text for a reason contains no information the Character does not know.

## Verification
- Tests: reason key present on all failure paths, data-only reason addition, and a check that player-facing text is drawn only from the catalogue.

## Invariants to preserve
- Ordinary failures remain observable without terminating the runtime.
