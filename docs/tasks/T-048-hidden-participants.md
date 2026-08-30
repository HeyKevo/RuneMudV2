# T-048 — Hidden participants in initiative

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-047, T-021
- **Requirements:** PA-COMBAT-011, PA-KNOW-002, PA-COMBAT-004

## Goal
Let concealed combatants hold real initiative positions without becoming visible to the player-facing UI or to Rune selectors.

## Scope
- Keep concealed participants in the internal initiative order.
- Omit or mask them in the player-facing initiative view, without shifting or corrupting the known order.
- Exclude them from Known State queries until a legitimate reveal.
- On reveal, surface them in the UI and in selectors at their existing initiative position.

## Out of scope
- Final stealth and visibility rules, which are deferred.
- Combat UI layout (T-061).

## Acceptance criteria
- [ ] A concealed hostile holds a fixed initiative slot while unknown.
- [ ] The player-facing initiative view does not disclose it.
- [ ] No hostile selector returns it before reveal.
- [ ] After reveal, it appears at its pre-established slot rather than a new one.

## Verification
- Tests: internal slot exists, player-facing view excludes it, selectors exclude it, and reveal preserves the slot.

## Invariants to preserve
- Hidden entities may exist in the encounter and initiative without becoming Known State.
