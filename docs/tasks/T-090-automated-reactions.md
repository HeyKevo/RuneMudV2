# T-090 — Automated Reaction selection

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-089A, T-059
- **Architecture contracts:** RM-ARC-010, RM-ARC-013
- **Requirements:** PA-COMBAT-025, PA-COMBAT-023, PA-EXEC-004, PA-UI-017

## Goal
Let a Reflex Weave select a Reaction automatically when its trigger occurs, under the same eligibility rules as a manual choice.

## Scope
- Act only when the Rune Set's Reaction ownership policy is Automatic Reactions (T-089A). Under Manual
  Reactions this path must not select anything.
- Evaluate eligible Reflexes when a reaction opportunity is raised, in priority order.
- Validate the live reaction-opportunity token from T-047A before executing, and honor its expiration.
- Select and execute a legal Reaction through the same resolution path a manual accept would use.
- Decline cleanly when no eligible Reflex produces a legal Reaction, without stalling the encounter.
- Identify the triggering Reflex and the chosen Reaction for the UI and the trace.

## Out of scope
- The manual reaction prompt UI (T-061B).
- The ownership policy model itself (T-089A).

## Acceptance criteria
- [ ] A Reflex can select a Reaction outside the Character's turn.
- [ ] Automated and manual Reactions resolve through identical rules and costs.
- [ ] No eligible Reflex results in a clean decline, not a stall.
- [ ] Under Manual Reactions, automated selection does not occur.
- [ ] A Reaction without a valid, unexpired opportunity token is rejected, including on a direct request.
- [ ] Selection is deterministic for the same state and priority order.
- [ ] The triggering Reflex and chosen Reaction are identified in the UI and trace.

## Verification
- Tests: automated selection on trigger, parity with manual resolution, clean decline, and attribution in trace and UI data.

## Invariants to preserve
- Reactions execute only when their trigger and resources permit.
