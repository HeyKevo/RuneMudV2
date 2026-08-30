# T-070 — Action Runes and ability-granted Runes

- **Phase:** 6 — Rune content model
- **Depends on:** T-069, T-028, T-057, T-066
- **Architecture contracts:** RM-ARC-006, RM-ARC-010
- **Requirements:** PA-RUNE-003, PA-EXEC-012, PA-SKILL-003, PA-CORE-001

## Goal
Expose gameplay actions and abilities as Action Runes that invoke the shared action pipeline, including Runes granted by Skills or abilities.

## Scope
- Author at minimum: Move North, South, East, and West; Navigate To Selected Target Or Legal Action Range;
  Basic Attack; Heal; Whirlwind; Forked Lightning; Mine; Open or Loot; and End Turn.
- Do not define `Call Routine` here. It is a call/flow Rune owned solely by T-071; it returns a Routine
  result and is not a gameplay action.
- Have each Action Rune build an action request and submit it to the T-027 pipeline with source marked automation.
- Require valid target context before an Action Rune is considered executable, so a bare Attack with no detected enemy is not executable.
- Demonstrate at least one Action Rune becoming available because the Character owns the corresponding Skill or ability.
- Surface the returned result and reason to the calling Weave.

## Out of scope
- Flow and exit Runes, including `Call Routine` (T-071).
- Automation runtime scheduling (T-079).

## Acceptance criteria
- [ ] Each listed Action Rune resolves through the shared pipeline with identical rules to manual use.
- [ ] An Action Rune requiring a target is not executable without valid target context.
- [ ] At least one Action Rune is gated on a Skill or ability the Character owns.
- [ ] The action result and reason propagate back to the Weave.
- [ ] `Call Routine` is absent from the Action Rune category, appearing only as a flow Rune in T-071.
- [ ] An Action Rune submitted out of turn during combat is rejected by turn authority, not by the Rune.

## Verification
- Tests: pipeline parity per Rune, unexecutable-without-target case, Skill-gated availability, and result propagation.

## Invariants to preserve
- Automation must request the same underlying behavior as manual play, with no privileged path.
