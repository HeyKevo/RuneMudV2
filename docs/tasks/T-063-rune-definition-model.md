# T-063 — Rune definition model and categories

- **Phase:** 6 — Rune content model
- **Depends on:** T-006
- **Requirements:** PA-RUNE-001, PA-RUNE-002, PA-CORE-006

## Goal
Define what a Rune is structurally, as extensible content rather than a closed language baked into enums or switch statements.

## Scope
- Define a Rune definition with a stable id, a category, typed inputs and outputs, parameters, and an evaluation contract.
- Preserve the generic categories: trigger, condition, value, operator, selector, action, flow or call, and exit.
- Keep the runtime free to use internal discriminators while ensuring a new Rune definition never requires redesigning the evaluator.
- Separate the structural definition from ownership, unlock, and charges, which T-066 owns.

## Out of scope
- Concrete Rune content (T-067 to T-071).
- Weave structure (T-072).

## Acceptance criteria
- [ ] A Rune is described entirely by data plus a registered evaluation contract.
- [ ] All eight generic categories are representable.
- [ ] A new Rune can be added without modifying the evaluator.
- [ ] Structural definition carries no ownership or charge state.

## Verification
- Tests: representation of each category, addition of a new Rune without evaluator changes, and separation of definition from ownership.

## Invariants to preserve
- The Rune catalogue is not limited to current vault folders or pre-alpha examples.
