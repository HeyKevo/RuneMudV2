# T-105 — Player-readable decision explanation

- **Phase:** 9 — Transparency and debugging
- **Depends on:** T-103, T-081, T-007
- **Requirements:** PA-DEBUG-001, PA-DEBUG-002, PA-UI-018

## Goal
Let the player understand why automation chose an action, in plain readable terms.

## Scope
- For each automated decision, present the Weave and rule evaluated, the current values used by the condition, whether it passed or failed, the selected target category or selector result, and the action and result.
- Show this during an automated combat turn at minimum: the selected rule, why it passed, and the action being executed.
- Draw only from the player-facing trace channel, so unknown world state can never appear.
- Keep the presentation readable rather than a raw log dump.

## Out of scope
- The full ordered development trace (T-106).

## Acceptance criteria
- [ ] Every automated decision can be explained with all five listed elements.
- [ ] An automated combat turn shows the rule, why it passed, and the executing action.
- [ ] Selector results are described without disclosing unknown entities.
- [ ] The explanation is readable to a player, not a developer log.

## Verification
- Run the client with automation active in and out of combat; confirm each element appears and that a concealed entity never surfaces in the explanation.

## Invariants to preserve
- Player-facing traces must not leak unknown state.
