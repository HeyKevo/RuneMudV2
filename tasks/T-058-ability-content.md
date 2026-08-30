# T-058 — Representative ability content

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-057A
- **Architecture contracts:** RM-ARC-011
- **Requirements:** PA-COMBAT-022, PA-COMBAT-029, PA-SKILL-003, PA-UI-002

## Goal
Author the minimum representative abilities needed to prove the combat and automation scenarios.

## Scope
- Author as data, using only the generic effects from T-057A: Basic Attack (single target), Heal (self, with
  a resource prerequisite), Whirlwind (self-centered multi-target), and Forked Lightning (patterned
  multi-target). Basic Attack, Whirlwind, and Forked Lightning share one generic damage effect; Heal uses the
  generic healing effect.
- Do not author Move or End Turn as new Ability content. They are core combat capabilities already owned by
  T-050 and T-051. This task may expose content metadata describing them to the UI and Rune registries, but
  there must remain exactly one action definition and one implementation for each.
- Obtain multi-target behavior from target-set resolution plus the same effect application, never from a
  special-case loop tied to an ability name.
- Give Heal and Forked Lightning a shared ability resource so PA-UI-002 has something to display.
- Tie at least one ability to a Skill or ability unlock so T-070 can demonstrate a Skill-granted Rune.
- Treat all costs, damage, and ranges as provisional tuning values in data.

## Out of scope
- Balance and final numbers.
- The effect model itself (T-057A).
- Fixture enemy content (T-058A) and representative shipping enemies (T-116).
- Reaction content (T-059).

## Acceptance criteria
- [ ] All four abilities exist as data and resolve through the shared pipeline.
- [ ] No ability introduces a resolver branch keyed to its own identity.
- [ ] Move and End Turn each have exactly one action definition and implementation, not a duplicate authored here.
- [ ] Basic Attack, Whirlwind, and Forked Lightning use the same generic damage effect.
- [ ] Heal requires and consumes the ability resource, and is Unavailable when it is insufficient.
- [ ] Whirlwind affects multiple adjacent targets and Forked Lightning affects a pattern of targets.
- [ ] At least one ability becomes available only through a Skill or unlock.

## Verification
- Tests: each ability resolving through generic effects, Heal resource gating, multi-target resolution via
  target-set resolution for both multi-target abilities, unlock gating, absence of ability-ID resolver
  branches, and a check that Move and End Turn have single canonical implementations.

## Invariants to preserve
- Exact names, costs, damage, ranges, and cooldowns are provisional.
- Adding a data-defined Ability must never require a new switch branch in the combat resolver.
