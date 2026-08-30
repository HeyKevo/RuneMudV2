# T-090 — Automated Reaction selection

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-089A, T-059A, T-059
- **Architecture contracts:** RM-ARC-005, RM-ARC-010, RM-ARC-013
- **Requirements:** PA-COMBAT-025, PA-COMBAT-023, PA-EXEC-004, PA-UI-017

## Goal
Select and execute a Reaction automatically only when the opportunity router assigns it to automation.

## Scope
- Consume only opportunities routed Automatic by T-059A/T-089A.
- Evaluate eligible Reaction Reflexes in deterministic priority order.
- Validate the live one-use opportunity token.
- Execute through the same Reaction action path as manual accept.
- Apply soft-result suppression within the opportunity decision; do not repeatedly select an unavailable higher-priority Reaction.
- Decline cleanly when no eligible/legal Reaction remains.
- Identify Reflex, Reaction, result, and reason for UI/trace.

## Out of scope
- Manual prompt (T-061B).
- Routing/default policy (T-059A/T-089A).

## Acceptance criteria
- [ ] An Automatic opportunity can be resolved outside the Character's turn.
- [ ] Manual and automatic resolutions are identical.
- [ ] An unavailable high-priority Reaction falls through without spinning.
- [ ] No eligible Reaction produces one clean decline.
- [ ] Manual-routed opportunities are never consumed here.
- [ ] Missing/expired/reused tokens are rejected.
- [ ] Selection is deterministic and attributed.

## Verification
- Tests: selection, parity, soft fallthrough, clean decline, routing isolation, token validation, and trace/UI data.

## Invariants to preserve
- A Reaction opportunity resolves at most once.
