# T-133 — Scenario H: hidden combatant initiative

- **Phase:** 13 — Acceptance scenarios
- **Depends on:** T-132, T-048, T-021, T-020A
- **Architecture contracts:** RM-ARC-002
- **Requirements:** PA-COMBAT-011, PA-COMBAT-010, PA-KNOW-002

## Goal
Prove a concealed combatant holds a real initiative position without leaking into the UI or into Rune selectors.

## Scope
Execute and verify the scenario end to end:

1. Enter a Tile containing visible hostiles and one concealed hostile.
2. Start combat.
3. Confirm internally that the concealed hostile has a fixed initiative position.
4. Draw it into visible involvement or cause it to reveal itself.

Verify it acts at its pre-established place and was never prematurely exposed through the player-facing
initiative UI or Rune selectors. Verify further that the reveal produces one atomic Known State refresh, and
that the actor becomes selectable only after that committed update, never from a partially published scan.
Add an automated integration test.

## Acceptance criteria
- [ ] The concealed hostile holds a fixed initiative slot from encounter start.
- [ ] The player-facing initiative display never discloses it before reveal.
- [ ] No Rune selector returns it before reveal.
- [ ] Reveal produces exactly one atomic Known State commit, not a stream of per-object updates.
- [ ] The actor becomes selectable only after the committed reveal update.
- [ ] After reveal it acts at its original slot, not a new one.

## Verification
- Automated integration test plus a client run inspecting the initiative UI. Record the exact result of each.

## Pass condition
It acts at its pre-established place and was not prematurely exposed through the player-facing initiative UI or Rune selectors.
