# T-097 — Rune parameter editing

- **Phase:** 8 — Authoring UX
- **Depends on:** T-096, T-064
- **Requirements:** PA-UX-010, PA-SET-002, PA-EXEC-011

## Goal
Let the player configure a Rune's parameters directly where the Rune is used.

## Scope
- Expose the relevant parameters when a Rune is selected: threshold, quantity, Type filter, direction, action, target selector, priority, and exit.
- Drive the parameter editor from the Rune definition's declared parameters and types rather than per-Rune UI code.
- Validate parameter values against their types and ranges, with clear messages.
- Include route step configuration for a Movement Focus.

## Out of scope
- Validation presentation of structural errors (T-100).

## Acceptance criteria
- [ ] A newly added Rune exposes its parameters with no new UI code.
- [ ] Threshold, Type filter, direction, selector, priority, and exit parameters are all editable.
- [ ] Invalid parameter values are rejected with a clear message.
- [ ] A route's cardinal steps are configurable.

## Verification
- Run the client and edit each parameter kind; confirm a data-only new Rune renders its parameters automatically.

## Invariants to preserve
- Parameter UI is data-driven, not per-Rune bespoke code.
