# T-119 — Starter Weaves and Rune Sets

- **Phase:** 11 — Representative content
- **Depends on:** T-118, T-102, T-086
- **Requirements:** PA-SET-004, PA-WEAVE-005, PA-WEAVE-013, PA-UX-001

## Goal
Ship editable starter Weaves and Rune Sets so the player learns by modifying working behavior.

## Scope
- Author the Focus: Mining Route, running North, East, South, West and repeating, with a defined route start.
- Author the Reflexes: Hostile Detected at high priority calling Standard Combat; Iron Detected below it calling Mine Target; Low Health with a configurable threshold and a resource check.
- Author the Routines: Mine Target (select nearest known available Iron Node, navigate into range, mine, return) and Standard Combat (the five-rule tactical priority list).
- Author at least two Rune Sets: one with no Movement Focus and Reflexes enabled, and one full automation set.
- Make every starter fully editable and deletable, with none of them privileged in code.

## Out of scope
- Balance of thresholds, which are provisional.

## Acceptance criteria
- [ ] Every listed starter Weave exists and runs correctly.
- [ ] Both Rune Sets exist and are selectable.
- [ ] Starters are editable and deletable like any player-created Weave.
- [ ] No starter is referenced by a hard-coded identifier in gameplay logic.

## Verification
- Run the client with each Rune Set and confirm the documented behavior; edit a starter and confirm the change takes effect.

## Invariants to preserve
- These examples prove behavior; they do not establish the final Rune list or balance.
