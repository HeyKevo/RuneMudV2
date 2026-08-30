# T-058 — Representative ability content

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-057
- **Requirements:** PA-COMBAT-022, PA-COMBAT-029, PA-SKILL-003, PA-UI-002

## Goal
Author the minimum representative abilities needed to prove the combat and automation scenarios.

## Scope
- Author as data: Basic Attack (single target), Heal (self, with a resource prerequisite), Whirlwind (self-centered multi-target), and Forked Lightning (patterned multi-target).
- Author Move within combat and End Turn as the movement and turn-ending capabilities.
- Give Heal and Forked Lightning a shared ability resource so PA-UI-002 has something to display.
- Tie at least one ability to a Skill or ability unlock so T-070 can demonstrate a Skill-granted Rune.
- Treat all costs, damage, and ranges as provisional tuning values in data.

## Out of scope
- Balance and final numbers.
- Reaction content (T-059).

## Acceptance criteria
- [ ] All four abilities exist as data and resolve through the shared pipeline.
- [ ] Heal requires and consumes the ability resource, and is Unavailable when it is insufficient.
- [ ] Whirlwind affects multiple adjacent targets and Forked Lightning affects a pattern of targets.
- [ ] At least one ability becomes available only through a Skill or unlock.

## Verification
- Tests: each ability resolving, Heal resource gating, multi-target resolution for both multi-target abilities, and unlock gating.

## Invariants to preserve
- Exact names, costs, damage, ranges, and cooldowns are provisional.
