# T-100 — Validation presentation in the editor

- **Phase:** 8 — Authoring UX
- **Depends on:** T-099, T-078
- **Requirements:** PA-VALID-002, PA-VALID-004, PA-UX-003, PA-UX-009

## Goal
Show validation results clearly in both authoring views, distinguishing blocking structural errors from informational warnings.

## Scope
- Display per-rule and per-Weave validation status in the rule list and the graph.
- Point at the offending Rune, connection, or parameter for each structural error.
- Present warnings distinctly from errors, and never let a warning block saving.
- Block activation on structural errors with a specific message.
- Explain an uncertain runtime assumption, such as a route into an unexplored direction, as acceptable rather than an error.

## Out of scope
- Validation rules themselves (T-078).

## Acceptance criteria
- [ ] Each structural error is shown with its specific reason and offending element.
- [ ] Warnings are visually distinct and never block saving.
- [ ] Activation is blocked while a structural error remains.
- [ ] An unexplored-direction route step is not presented as an error.

## Verification
- Run the client and produce each structural error and at least one warning; confirm presentation, blocking behavior, and the uncertain-route case.

## Invariants to preserve
- Distinguish warnings from structural errors; preserve the saved Weave for later use.
