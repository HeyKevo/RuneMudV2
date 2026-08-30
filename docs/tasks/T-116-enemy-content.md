# T-116 — Enemy content set

- **Phase:** 11 — Representative content
- **Depends on:** T-115, T-058, T-020
- **Requirements:** PA-COMBAT-004, PA-COMBAT-011, PA-ENTITY-004, PA-CORE-006

## Goal
Author the minimum enemy set needed to prove the combat, perception, and automation scenarios, as content instances rather than special cases.

## Scope
- Author a visible melee hostile.
- Author a visible enemy with a distinct positioning or ranged behavior, exercising line of sight.
- Author a hidden, invisible, or stealthed hostile that holds internal initiative without premature UI or Rune knowledge.
- Give each enemy simple behavior driven by data and the shared action layer, never by hard-coded combat branches.
- Ensure hostility comes from relationship state, so a neutral instance of the same definition is possible.
- Place enough enemies to satisfy the tactical scenario: at least three visible hostiles positioned so two are adjacent and three fit a valid pattern.

## Out of scope
- Advanced enemy AI and final balance.

## Acceptance criteria
- [ ] All three enemy categories exist as data-driven content.
- [ ] The concealed enemy holds initiative without appearing in the player-facing UI or Rune selectors.
- [ ] A layout exists with two adjacent hostiles and three fitting a pattern.
- [ ] No combat code branches on a specific enemy definition.

## Verification
- Tests plus a client run: each enemy type in combat, concealed initiative behavior, and the tactical layout.

## Invariants to preserve
- Enemies are content instances, not hard-coded special cases.
