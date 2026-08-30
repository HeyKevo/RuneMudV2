---
name: spec-compliance-review
description: Independently review Rune MUD implementation against an assigned microtask, its PA-* requirements, architecture contracts, and project rules. Use after a task/feature/phase is implemented or when checking for missing, contradictory, speculative, overbuilt, or unverified behavior. This is review-only and does not change task status automatically.
argument-hint: "[TASK-ID, feature, files, diff scope, PA-* IDs]"
context: fork
agent: general-purpose
background: false
---

# Review Rune MUD task/spec compliance

Review scope: **$ARGUMENTS**

Do not edit implementation, task definitions, task state, specifications, rules, or tests during this review.

## Establish the contract

1. If a `T-*` task ID is provided, run `./scripts/taskctl show <ID>` and read that task definition completely.
2. Read the task's cited `PA-*` requirements and `RM-ARC-*` contracts.
3. Read applicable `CLAUDE.md` / `.claude/rules/` constraints.
4. Inspect the implementation, tests, data, and real runtime/UI paths that own the behavior.
5. Do not use task state (`completed`) as evidence that behavior conforms.

## Classify findings

Use:

- **Conforms**
- **Missing**
- **Incorrect**
- **Speculative/overbuilt**
- **Test gap**
- **Unverified**

Prioritize product-contract, state-corruption, determinism, automation, combat, and persistence violations over naming/style observations.

## Evidence

- Prefer executable tests and runtime behavior over comments.
- Run relevant checks when practical and safe; report exactly what was run.
- Compilation alone is not gameplay compliance.
- For visual/UI behavior that cannot be inspected, mark it Unverified.

## Output

Report:

1. Critical findings.
2. Other findings in severity order.
3. Requirement/acceptance-criterion coverage table.
4. Exact verification performed.
5. Conclusion: compliant, compliant with minor gaps, or not yet compliant.

Do not modify `.task/state/`. If the review finds a completed task noncompliant, report that fact; a separate user/implementation action should reopen or create corrective work.
