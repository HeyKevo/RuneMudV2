# T-069 — Selector Runes over Known State

- **Phase:** 6 — Rune content model
- **Depends on:** T-067, T-021, T-056
- **Requirements:** PA-EXEC-010, PA-EXEC-011, PA-COMBAT-028

## Goal
Author dynamic selectors that resolve targets from current Known State, never from a persistent runtime Entity identifier.

## Scope
- Author at minimum: Nearest Known Hostile, Lowest-Health Known Hostile, Known Hostiles Adjacent, Known Hostiles In A Selected Ability Pattern, Nearest Known Node Of Type, and Known Item Or Chest Matching A Category.
- Resolve every selector exclusively through the Known State facade.
- Make selector results deterministic, including a stable tie-break rule.
- Return an empty result rather than an error when nothing matches, so lower-priority rules can proceed.
- Ensure no selector can express or accept a permanent Entity id.

## Out of scope
- Target loss handling during execution (T-082).

## Acceptance criteria
- [ ] Each listed selector exists and resolves from Known State only.
- [ ] A concealed hostile is never returned before reveal.
- [ ] Ties resolve deterministically.
- [ ] An empty result is a normal outcome, not a failure that halts evaluation.
- [ ] Persistent Entity ids cannot be referenced from a selector.

## Verification
- Tests: each selector against a fixed layout, exclusion of concealed entities, deterministic tie-break, empty-result behavior, and absence of any id-based targeting path.

## Invariants to preserve
- Rune rules target dynamic selectors and current context, never persistent runtime Entity IDs.
