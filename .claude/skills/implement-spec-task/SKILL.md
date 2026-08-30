---
name: implement-spec-task
description: Implement a Rune MUD feature, task, defect, or PA-* requirement from the authoritative pre-alpha specification. Use for gameplay, world/Tile systems, Seal generation, turn-based combat, Rune automation, Rune authoring UI, persistence, progression, debugging, or tests that must conform to the product specification.
argument-hint: "[task, feature, or PA-* requirement IDs]"
---

# Implement Rune MUD specification work

Implement the requested scope: **$ARGUMENTS**

## Ground the task

1. Read `docs/Rune_MUD_Pre-Alpha_Specification.md` for the sections and `PA-*` requirements that govern the requested scope.
2. Treat `CLAUDE.md` and `.claude/rules/` as standing constraints.
3. Inspect the existing implementation, tests, data definitions, and nearby conventions before editing.
4. Identify the requirements this task is expected to satisfy. If the request is broad, derive the relevant requirement set yourself.

Do not modify the product specification unless the user explicitly asked to change requirements.

## Separate product requirements from technical choices

- Implement customer-visible behavior exactly where the specification is explicit.
- Make technical decisions autonomously where the specification is silent.
- Do not invent final product semantics for deliberately deferred systems.
- When a deferred decision must be represented, use the smallest replaceable behavior/data boundary that proves the required pre-alpha capability.
- Treat current content lists and examples as representative, never exhaustive.

Do not ask routine implementation questions. Resolve technical ambiguity using repository conventions, the specification's intent, extensibility, and professional judgment. Only report a blocker when mutually exclusive product requirements cannot be reconciled.

## Preserve foundational contracts

Before finishing, verify that the implementation does not violate these high-risk invariants:

- Tile remains a variable-size MUD-room context, not a gameplay grid cell.
- Manual and automated actions use the same underlying game rules.
- Rune evaluation receives only Character Known State.
- Combat remains gridless, turn-based, Tile-local, fixed-initiative, with separate AP and splittable Movement Allowance.
- Weaves remain freely created Focus, Reflex, and Routine programs with deterministic priority.
- Return reevaluates; it does not restore an old instruction pointer.
- Direct/indirect Routine recursion is rejected.
- Ordinary action failure continues; Movement Stop is a hard automation failure.
- Simple Rune authoring remains Gambit-like and the simple/graph views share one canonical behavior model.
- Data/content systems remain extensible beyond the pre-alpha representatives.

Read the applicable rules for details instead of duplicating alternate interpretations here.

## Implement end to end

- Prefer completing the requested behavior through its real domain path rather than adding disconnected demonstration code.
- Reuse established systems when correct; do not create parallel competing implementations.
- Keep authoritative state in the simulation/domain layer rather than UI-only state.
- Add the minimum representative content needed to exercise the system when content is not the task itself.
- Preserve explicit action results, failure reasons, state transitions, and debug observability for Rune-related work.
- If the task introduces saved data, ensure persistence behavior is compatible with fresh automation restart and future schema evolution.

## Validate

1. Add or update automated tests for deterministic behavior and relevant invariants.
2. Run the relevant test subset and build/static checks available in the repository.
3. Exercise the affected end-to-end gameplay path when a runnable client or harness exists.
4. For Rune work, inspect the development trace/explanation path so decisions and failures are diagnosable.
5. Re-read the applicable `PA-*` requirements and compare the finished behavior against them.

Do not claim a test/build/runtime check was run unless it was actually executed.

## Completion report

Return a concise implementation report containing:

- **Requirements:** `PA-*` IDs addressed.
- **Implemented:** customer-visible behavior completed.
- **Key technical decisions:** only consequential choices that future agents need to know.
- **Verification:** exact tests/build/runtime checks run and their result.
- **Remaining:** known requirement gaps, intentionally deferred behavior, or dependencies outside this task.

Do not present deferred or unverified behavior as complete.
