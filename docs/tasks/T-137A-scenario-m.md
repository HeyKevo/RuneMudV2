# T-137A — Scenario M: Reaction ownership and defaults

- **Phase:** 13 — Acceptance scenarios
- **Depends on:** T-137, T-090, T-061B
- **Architecture contracts:** RM-ARC-013, RM-ARC-019
- **Requirements:** PA-COMBAT-023, PA-COMBAT-025, PA-CTRL-007, PA-UI-017

## Goal
Prove default, Manual, and Automatic Reaction routing are mutually exclusive and never stall.

## Scope
1. With automation Off and no Rune Set, raise a Reaction and verify Manual prompt/accept/decline.
2. With automation Active and Rune Set mode Manual, verify prompt and unrelated automation remains active.
3. With Automatic mode and eligible Reflex, verify deterministic automatic choice and no prompt.
4. With Automatic mode and no eligible Reflex, verify clean decline.
5. During an uncommitted Automatic opportunity, Stop automation; if token remains live, verify one reroute to Manual, otherwise expiry decline.
6. Verify manual prompt never auto-expires through no-progress protection.

## Acceptance criteria
- [ ] No-set/automation-Off defaults Manual.
- [ ] Manual mode prompts only manual path and does not stop unrelated automation.
- [ ] Automatic mode chooses deterministically and suppresses manual prompt.
- [ ] No eligible Automatic choice declines cleanly.
- [ ] Stop-before-Commit reroutes a live opportunity at most once.
- [ ] Every opportunity resolves at most once and manual prompts do not auto-expire.

## Verification
- Automated tests and client runs for all cases.

## Pass condition
Every opportunity has exactly one owner and one outcome.
