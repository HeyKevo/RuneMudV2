# T-102A — Gambit accessibility verification

- **Phase:** 8 — Authoring UX
- **Depends on:** T-102, T-097
- **Requirements:** PA-UX-001, PA-UX-002, PA-UX-003, PA-CORE-004

## Goal
Check that the Gambit-like objective was actually met by a person, not merely that the rules can technically
be authored.

## Scope
- Define a written usability procedure to run once the simple builder, parameter editor, validation
  presentation, and Rune Set manager all exist.
- Have a tester unfamiliar with the implementation author both rules:

```text
Self HP < 50% -> Heal
Enemy Detected -> Attack Nearest
```

- Require both to be completed without opening Advanced View, reading external documentation, seeing an
  internal ID, or wiring a graph port.
- Record every point of observed confusion, every incomplete step, and the time taken.
- Record the result honestly. If no independent tester is available, mark the usability requirement
  **unverified** rather than passing it by assertion.

## Out of scope
- Implementing or changing the editor. Findings become follow-up work, not silent edits here.
- Advanced graph composition (T-098A, T-098B).

## Acceptance criteria
- [ ] A written usability procedure exists in the repository.
- [ ] The procedure was run, or the requirement is explicitly recorded as unverified with the reason.
- [ ] Both example rules were authored without Advanced View, external documentation, internal IDs, or wiring.
- [ ] Observed confusion and incomplete steps are recorded, including when the outcome was a pass.
- [ ] The recorded result is the real one; no step is claimed that was not performed.

## Verification
- Run the documented procedure with an independent tester and record the actual observations. If none is
  available, record the unverified status and what would be needed to verify it.

## Invariants to preserve
- Common automation must retain Gambit-like ease; technical authorability alone does not satisfy it.
- Never claim verification that was not actually performed.
