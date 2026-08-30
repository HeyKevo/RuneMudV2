# T-059A — Reaction control default and opportunity routing

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-059
- **Architecture contracts:** RM-ARC-013
- **Requirements:** PA-COMBAT-023, PA-COMBAT-025, PA-CTRL-007, PA-UI-017

## Goal
Route every Reaction opportunity to exactly one controller, including fully manual play before Rune Sets exist.

## Scope
- Define an open `ReactionControlMode` model with at least Manual Reactions and Automatic Reactions.
- Implement effective-mode resolution:
  - Automation Off -> Manual;
  - no valid selected Rune Set or no combat snapshot -> Manual;
  - active combat snapshot -> the snapshot mode;
  - otherwise active selected Rune Set -> its configured mode.
- Capture the resolved owner on each Reaction opportunity when it is created.
- Route Manual opportunities to one player-prompt channel and Automatic opportunities to one automation channel; never publish both.
- If automation stops before an Automatic Reaction commits, reroute a still-live opportunity once to Manual; if it has expired, decline it.
- Ensure manual Reaction selection under Manual mode is nonconflicting and does not stop unrelated automation.
- Trace effective-mode resolution, owner assignment, rerouting, expiry, and decline.

## Out of scope
- Rune Set storage of the mode (T-076 and T-089A).
- Manual prompt rendering (T-061B).
- Automatic Reflex selection (T-090).

## Acceptance criteria
- [ ] With automation Off and no Rune Set, a Reaction opportunity is Manual.
- [ ] Every opportunity has exactly one owner.
- [ ] No opportunity appears simultaneously on manual and automatic channels.
- [ ] Stopping automation before automatic Commit reroutes a still-live opportunity once to Manual.
- [ ] An expired opportunity declines cleanly rather than rerouting or stalling.
- [ ] A manual Reaction under Manual mode leaves unrelated automation active.

## Verification
- Tests: all effective-mode branches, single-owner enforcement, stop-and-reroute, expired decline, and nonconflicting manual Reaction behavior.

## Invariants to preserve
- Fully manual combat requires no Rune Set.
- A Reaction opportunity may be resolved at most once.
