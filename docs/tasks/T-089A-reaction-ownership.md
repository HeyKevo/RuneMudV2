# T-089A — Reaction ownership policy

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-089, T-076, T-059
- **Architecture contracts:** RM-ARC-013
- **Requirements:** PA-COMBAT-023, PA-COMBAT-025, PA-SET-001, PA-CTRL-007, PA-UI-017

## Goal
Make it explicit and configurable whether the player or the runtime owns a Reaction opportunity, so the two
paths cannot both fire or both stall.

## Scope
- Add a Reaction ownership mode to the Rune Set model, supporting at minimum Manual Reactions and Automatic
  Reactions, without closing the set of future modes.
- Under Manual Reactions, route the opportunity to the player prompt and do not let automation choose. A
  manual Reaction selected this way is nonconflicting and does not stop unrelated automation.
- Under Automatic Reactions, evaluate eligible Reaction Reflexes in priority order and decline cleanly when
  none produces a legal Reaction, without stalling the encounter.
- Suppress the manual prompt when Automatic Reactions owns the opportunity, while keeping Stop Automation
  reachable within the opportunity's legal lifetime.
- Expose the mode for the Rune Set UI (T-102) and include it in the persisted Rune Set contract (T-122).
- Trace the owning policy, the opportunity, the evaluated Reflexes, and the outcome.

## Out of scope
- The manual prompt presentation itself (T-061B).
- Automatic selection execution (T-090), which consumes this policy.

## Acceptance criteria
- [ ] The Rune Set carries an explicit Reaction ownership mode, and adding a future mode needs no redesign.
- [ ] Manual Reactions prompt the player and automation does not select a Reaction.
- [ ] A manual Reaction under Manual Reactions does not stop unrelated automation.
- [ ] Automatic Reactions selects deterministically in Reflex priority order.
- [ ] Automatic Reactions with no eligible Reflex declines cleanly rather than stalling.
- [ ] The manual prompt does not appear under Automatic Reactions, and Stop Automation stays available.
- [ ] The mode is exposed to the Rune Set UI and included in the persistence contract.

## Verification
- Tests: mode presence and extensibility, manual routing with automation suppressed, nonconflicting manual
  Reaction, deterministic automatic selection, clean decline, prompt suppression, and Stop availability.

## Invariants to preserve
- Reactions execute only when their trigger and resources permit.
- Manual control of a capability intentionally left manual must not disable unrelated Reflexes.
