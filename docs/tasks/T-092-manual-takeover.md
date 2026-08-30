# T-092 — Manual takeover and nonconflicting manual input

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-091, T-079, T-033, T-027A
- **Architecture contracts:** RM-ARC-007, RM-ARC-014
- **Requirements:** PA-CTRL-008, PA-CTRL-009, PA-CTRL-007, PA-CORE-003

## Goal
Distinguish assisted play from full manual takeover, so a manual command always works without disabling automation the player deliberately kept.

## Scope
- Determine conflict from the control claims of the **currently executing or pending automated action**, not
  from the kinds of Weaves configured in the Rune Set (RM-ARC-007). A Mine Target Routine that is currently
  navigating holds the Movement claim even when the Rune Set has no Movement Focus.
- Treat a manual command as conflicting when its required claims intersect those of the active or pending
  automated action.
- On conflict, perform full manual takeover in this order: accept the command; stop the entire Automation
  Runtime at the next safe action boundary; cancel an uncommitted automated action immediately; let an
  already committed atomic action resolve; execute the queued manual command as soon as legal; discard all
  transient automation execution state.
- On no conflict, execute the command and leave enabled Reflexes and Routines untouched.
- During the Character's combat turn, preserve remaining legal Action Points and Movement Allowance after any
  already committed action resolves, and hand the rest of the turn to the player.
- During another combatant's turn, keep manual ordinary actions illegal while leaving Stop Automation
  available.
- Do not make queued Weave edits or a queued Rune Set selection active by stopping automation during combat
  (RM-ARC-014).
- Always accept the manual command in both cases.
- Trace the takeover with the conflicting capability and the reason Player Override.

## Out of scope
- Restart behavior after takeover, which is covered by T-079 and T-086.
- The combat snapshot mechanism itself (T-091).

## Acceptance criteria
- [ ] Manual movement while no automated action claims Movement is nonconflicting; Reflexes remain active.
- [ ] Manual movement while a Mine Target Routine is auto-navigating conflicts on the Movement claim and stops
      the whole runtime, even though the Rune Set has no Movement Focus.
- [ ] A manual combat action while an automated combat decision holds the Combat Action claim stops the
      runtime and leaves the player the remaining legal turn resources.
- [ ] A manual inventory action while no automation action claims Inventory/Equipment is nonconflicting.
- [ ] An uncommitted automated action is cancelled with no cost consumed; a committed one resolves first.
- [ ] Stopping automation during combat does not activate queued edits or a queued Rune Set selection.
- [ ] The manual command is never rejected.
- [ ] The takeover is traced with reason Player Override.

## Verification
- Tests: all four claim cases above, uncommitted cancellation consuming nothing, committed action resolving
  first, preserved turn resources after a combat takeover, queued edits staying inactive on stop, command
  always accepted, and trace content including the conflicting claim.

## Invariants to preserve
- Manual control of a capability intentionally left unautomated must not disable unrelated enabled Reflexes or Routines.
- Conflict is determined by active action claims, never by configured Weave categories.
