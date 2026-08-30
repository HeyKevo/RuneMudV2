---
name: spec-compliance-review
description: Independently review Rune MUD implementation against the authoritative pre-alpha specification and project rules. Use after a feature or phase is implemented, before declaring requirements complete, or when checking for missing, contradictory, speculative, or overbuilt behavior.
argument-hint: "[feature, files, diff scope, or PA-* requirement IDs]"
context: fork
agent: general-purpose
background: false
---

# Review Rune MUD specification compliance

Review scope: **$ARGUMENTS**

This is a review task. Do not edit implementation files, the product specification, rules, or tests unless a later user instruction explicitly converts the review into an implementation task.

## Establish the contract

1. Read `docs/Rune_MUD_Pre-Alpha_Specification.md` for the requirements relevant to the review scope.
2. Read the applicable `CLAUDE.md` and `.claude/rules/` instructions.
3. Inspect the implementation, tests, data, and UI paths that actually own the behavior. Do not review from filenames or summaries alone.
4. If no explicit scope was provided, infer the meaningful changed/implemented scope from the repository and focus on requirements affected by it.

Do not use older vault notes or abandoned designs to override the pre-alpha specification.

## Evaluate each applicable requirement

Classify findings as:

- **Conforms** — implemented behavior matches the requirement.
- **Missing** — required behavior is absent or only stubbed.
- **Incorrect** — implementation contradicts the requirement.
- **Speculative/overbuilt** — implementation commits to product behavior that the specification deliberately leaves open, or turns examples into hard limits.
- **Test gap** — implementation may conform, but an important deterministic invariant lacks suitable verification.
- **Unverified** — cannot establish behavior from code/tests/runtime evidence available to the review.

Prioritize customer-visible and foundational architecture violations over naming/style observations.

## Explicitly check high-risk failure modes

Look for accidental implementation of any of the following:

- Tile treated as a fixed gameplay grid cell, fixed-size chunk, or whole town/forest/dungeon.
- Separate gameplay rules for manual versus automated actions.
- Rune logic reading omniscient world state instead of Character Known State.
- Possession or Seal-only automation restrictions.
- Real-time/action combat instead of the specified turn-based model.
- Movement consuming the same pool as AP when the implementation is meant to keep them separate.
- Movement Allowance that cannot be split across a turn.
- Initiative rerolled or assigned only when an entity becomes visibly active instead of fixed for relevant Tile entities.
- Neighboring-Tile enemies joining combat.
- Closed hard-coded catalogues inferred from representative Rune/Skill/Attribute/content lists.
- Persistent Rune decision memory such as remembered former Tile contents/run counters.
- Automation restart resuming an old instruction pointer or hidden runtime stack.
- Return exit resuming the interrupted instruction rather than reevaluating current state.
- Direct or indirect Routine recursion.
- Ordinary failures incorrectly stopping the entire runtime, or Movement Stop failing to stop/alert.
- Rune targeting built around persistent runtime Entity IDs.
- Graph-only common authoring that loses Gambit-like simplicity.
- Simple-rule UI and graph UI implemented as behaviorally different scripting engines.
- Active combat Weave edits mutating the current encounter snapshot.
- Deferred product choices silently treated as final design.

## Review evidence

- Prefer executable tests and actual runtime behavior over comments claiming behavior exists.
- Run relevant tests/build checks when doing so is practical and safe; report exactly what was run.
- Do not treat compilation alone as proof of gameplay compliance.
- For deterministic Rune behavior, inspect tests and debug trace capability.
- For UI/visual requirements, inspect the real UI and runnable behavior when available; otherwise mark them Unverified rather than assuming conformity.

## Output

Report in this order:

### Critical findings
List product-contract violations, requirements that fundamentally contradict the specification, data-loss/runtime-safety issues, and changes likely to force architectural rework.

### Other findings
List missing behavior, speculative commitments, and significant test gaps in descending severity.

For each finding include:

- Severity.
- `PA-*` requirement ID(s).
- File/location or runtime path.
- What the implementation does.
- What the specification requires.
- The smallest correction direction, without redesigning unrelated systems.

### Requirement coverage
Provide a compact table of the applicable requirements reviewed and classify each as Conforms, Missing, Incorrect, Speculative/overbuilt, Test gap, or Unverified.

### Verification performed
List the exact commands/tests/runtime checks actually performed and their results.

### Review conclusion
State whether the reviewed scope is ready to be treated as compliant, compliant with minor gaps, or not yet compliant.

Do not rewrite requirements to make the implementation pass. If the specification is genuinely contradictory, identify the contradiction separately rather than selecting a new product rule yourself.
