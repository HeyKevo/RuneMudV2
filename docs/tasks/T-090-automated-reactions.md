# T-090 — Automated Reaction selection

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-089, T-059
- **Requirements:** PA-COMBAT-025, PA-COMBAT-023, PA-EXEC-004, PA-UI-017

## Goal
Let a Reflex Weave select a Reaction automatically when its trigger occurs, under the same eligibility rules as a manual choice.

## Scope
- Evaluate eligible Reflexes when a reaction opportunity is raised, in priority order.
- Select and execute a legal Reaction through the same resolution path a manual accept would use.
- Decline cleanly when no eligible Reflex produces a legal Reaction.
- Identify the triggering Reflex and the chosen Reaction for the UI and the trace.

## Out of scope
- The reaction prompt UI (T-061).

## Acceptance criteria
- [ ] A Reflex can select a Reaction outside the Character's turn.
- [ ] Automated and manual Reactions resolve through identical rules and costs.
- [ ] No eligible Reflex results in a clean decline, not a stall.
- [ ] The triggering Reflex and chosen Reaction are identified in the UI and trace.

## Verification
- Tests: automated selection on trigger, parity with manual resolution, clean decline, and attribution in trace and UI data.

## Invariants to preserve
- Reactions execute only when their trigger and resources permit.
