# T-070 — Action Runes and ability-granted Runes

- **Phase:** 6 — Rune content model
- **Depends on:** T-069, T-028, T-057, T-066, T-032A
- **Architecture contracts:** RM-ARC-005, RM-ARC-006, RM-ARC-010
- **Requirements:** PA-RUNE-003, PA-EXEC-012, PA-SKILL-003, PA-CORE-001, PA-COMBAT-003

## Goal
Expose shared gameplay actions and abilities as Action Runes, including an explicit Engage path into combat.

## Scope
- Author at minimum: Move North/South/East/West; Navigate To Selected Target/Action Range; Engage Selected or Selector Target; Basic Attack; Heal; Whirlwind; Forked Lightning; Mine; Open/Loot; End Turn.
- Keep `Call Routine` exclusively in T-071.
- Build and submit shared action requests with source Automation.
- Require valid dynamic target context for target-requiring Runes. A bare attack/Engage with no known target is not executable.
- Use Engage outside combat to emit combat intent; use combat abilities only after encounter/turn authority exists.
- Demonstrate a Skill/ability-granted Rune.
- Surface ActionResult/reason to the Weave.

## Out of scope
- Call/flow and exit Runes (T-071).
- Runtime scheduling (T-079 onward).

## Acceptance criteria
- [ ] Every listed Action Rune uses the shared action path.
- [ ] Engage starts through T-032A and never applies an attack outside combat.
- [ ] Target-requiring Runes are ineligible without valid Known State target context.
- [ ] Mutable prerequisite failures produce observable results instead of silent omission.
- [ ] At least one Rune is Skill/ability gated.
- [ ] Call Routine is absent from this category.
- [ ] Out-of-turn combat Actions are rejected by encounter authority.

## Verification
- Tests: pipeline parity, Engage intent, no-target case, prerequisite result, Skill-gated availability, result propagation, category uniqueness, and turn authority.

## Invariants to preserve
- Automation never receives a privileged action path.
