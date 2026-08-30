# T-092 — Manual takeover and nonconflicting manual input

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-091, T-079, T-033
- **Requirements:** PA-CTRL-008, PA-CTRL-009, PA-CTRL-007, PA-CORE-003

## Goal
Distinguish assisted play from full manual takeover, so a manual command always works without disabling automation the player deliberately kept.

## Scope
- Track which capabilities the running Rune Set currently owns, for example movement owned by a Focus.
- On a manual command conflicting with a capability automation currently owns, perform a full manual takeover: stop the entire Automation Runtime, then execute the command.
- On a manual command for a capability the Rune Set intentionally left unautomated, execute it and leave enabled Reflexes and Routines untouched.
- Always accept the manual command in both cases.
- Trace the takeover with the conflicting capability and the reason Player Override.

## Out of scope
- Restart behavior after takeover, which is covered by T-079 and T-086.

## Acceptance criteria
- [ ] A Rune Set without a Movement Focus lets the player move manually while Reflexes stay active.
- [ ] A conflicting manual movement while a Movement Focus is running stops the whole runtime and then executes the command.
- [ ] The manual command is never rejected.
- [ ] The takeover is traced with reason Player Override.

## Verification
- Tests: assisted configuration preserving Reflexes, conflicting command triggering full stop then execution, command always accepted, and trace content.

## Invariants to preserve
- Manual control of a capability intentionally left unautomated must not disable unrelated enabled Reflexes or Routines.
