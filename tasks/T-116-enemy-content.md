# T-116 — Enemy content set

- **Phase:** 11 — Representative content
- **Depends on:** T-115, T-058A, T-060A, T-020A
- **Architecture contracts:** RM-ARC-011, RM-ARC-012
- **Requirements:** PA-COMBAT-004, PA-COMBAT-011, PA-ENTITY-004, PA-CORE-006

## Goal
Author the representative shipping enemy set, replacing or extending the labeled fixtures from T-058A. This
task supplies data definitions and behavior profiles only; the generic non-player turn driver already exists
in T-060A and is not created here.

## Scope
- Author a visible melee hostile.
- Author a visible enemy with a distinct positioning or ranged behavior, exercising line of sight.
- Author a hidden, invisible, or stealthed hostile that holds internal initiative without premature UI or Rune knowledge.
- Give each enemy a data-driven behavior profile consumed by the existing turn driver in T-060A. Author no new
  turn-driving logic, and never a hard-coded combat branch.
- Replace or extend the T-058A fixture definitions with shipping content, leaving the turn driver untouched.
- Compose enemy abilities from the generic effects in T-057A, with no ability-ID-specific resolution.
- Ensure hostility comes from relationship state, so a neutral instance of the same definition is possible.
- Place enough enemies to satisfy the tactical scenario: at least three visible hostiles positioned so two are adjacent and three fit a valid pattern.

## Out of scope
- The generic non-player turn driver (T-060A), which already exists.
- Advanced enemy AI and final balance.

## Acceptance criteria
- [ ] All three enemy categories exist as data-driven content.
- [ ] The concealed enemy holds initiative without appearing in the player-facing UI or Rune selectors.
- [ ] A layout exists with two adjacent hostiles and three fitting a pattern.
- [ ] No combat code branches on a specific enemy definition.
- [ ] Adding these enemies requires no change to the T-060A turn driver.
- [ ] Every enemy behavior is expressed as a data profile, not as code.
- [ ] Fixture definitions from T-058A are superseded or clearly retained as fixtures, not shipped by accident.

## Verification
- Tests plus a client run: each enemy type in combat, concealed initiative behavior, and the tactical layout.

## Invariants to preserve
- Enemies are content instances, not hard-coded special cases.
- Representative content is not a maximum count or a closed enum.
