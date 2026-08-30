# T-068 — Condition, operator, and value Runes

- **Phase:** 6 — Rune content model
- **Depends on:** T-067, T-064
- **Requirements:** PA-EXEC-006, PA-EXEC-008, PA-ITEM-002

## Goal
Author the condition, operator, and value Runes that let rules compare current Known State against player-set thresholds.

## Scope
- Author at minimum: If, And, Less Than, Greater Than Or Equal, Number, Percent, Current Health or Health Percent, current ability resource, Inventory Item Count, Adjacent Hostile Count, and Hostiles In Ability Pattern Count.
- Ensure every condition resolves strictly to Pass or Fail using current Known State.
- Support understandable combinations such as health below a percent AND resource above a cost.
- Record the actual evaluated values in the trace so the decision can be explained.

## Out of scope
- Priority selection among rules (T-081).
- Editor presentation (T-093).

## Acceptance criteria
- [ ] Every listed condition, operator, and value Rune exists and is typed.
- [ ] Conditions resolve only to Pass or Fail.
- [ ] A combined condition evaluates correctly and is expressible in the simple rule form.
- [ ] Traces record the concrete values compared.

## Verification
- Tests: each Rune evaluating correctly, combined-condition truth table, and trace capture of evaluated values.

## Invariants to preserve
- Conditions resolve Pass or Fail; a failed condition skips dependent behavior and evaluation continues.
