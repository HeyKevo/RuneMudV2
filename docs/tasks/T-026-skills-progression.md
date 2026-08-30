# T-026 — Skills and use-based progression

- **Phase:** 2 — Entities, Items, Nodes, Skills
- **Depends on:** T-018, T-006, T-020A
- **Architecture contracts:** RM-ARC-003, RM-ARC-004
- **Requirements:** PA-SKILL-001, PA-SKILL-002, PA-SKILL-004, PA-SKILL-003

## Goal
Give the Character Skills that gain experience through successful use, identically whether the action was chosen manually or by automation.

## Scope
- Define Skill definitions and per-Character Skill progress over the content registry.
- Award progress from the action resolution path only, so the grant cannot differ by command source.
- Provide current level and progress queries for the HUD and for Rune conditions.
- Provide the hook by which a Skill or ability grants an Action Rune, consumed later by T-070.
- Publish Skill progress/level changes through the authoritative transaction so Known State refreshes once and Rune conditions never read stale progress.

## Out of scope
- The Rune ownership model (T-066).
- Final progression curves, classes, and Skill catalogue.

## Acceptance criteria
- [ ] At least one combat Skill and one gathering Skill can gain experience from successful use.
- [ ] A manual success and an automated success grant the same progress for the same action.
- [ ] Current level and progress are queryable.
- [ ] A Skill can declare that it grants a specific Rune.
- [ ] A successful Skill-progress transaction creates one current-state refresh with the final value.

## Verification
- Tests: progress on success, no progress on failure, one-boundary Known State refresh, manual/automated parity, and Skill-to-Rune grant declaration.

## Invariants to preserve
- A successful action grants the same type of Skill progress whether chosen manually or by automation.
