# Rune MUD Project Instructions

## Authority and source of truth

- Explicit current user instructions have highest authority.
- `tasks/<TASK-ID>-*.md` is the authoritative implementation scope for an assigned microtask: what work is authorized, its dependencies, acceptance criteria, verification, requirements, and architecture contracts.
- `.task/state/<TASK-ID>.json` is the authoritative execution state for that task. Never infer task state from chat history, Git history, checkboxes, or a backlog document.
- `docs/Rune_MUD_Pre-Alpha_Specification.md` remains the authoritative product/gameplay specification behind the tasks.
- `.claude/rules/product-contract.md` and `.claude/rules/architecture.md` define standing architectural and product invariants.
- If an assigned task genuinely conflicts with a product/architecture invariant or another prerequisite contract, do not silently reinterpret either one. Record the task as blocked with the exact conflict.
- Do not edit the pre-alpha specification or original task definitions during implementation unless the user explicitly asks to revise requirements/tasks.

## Task execution

- When the user assigns a task ID (for example `T-027A`), use `/execute-task T-027A` or follow the same workflow exactly.
- Before implementation, run `./scripts/taskctl show <TASK-ID>` and `./scripts/taskctl start <TASK-ID>`.
- All task-state transitions MUST go through `./scripts/taskctl`. Never directly edit `.task/state/*.json`.
- Implement only the assigned task and work required to satisfy its acceptance criteria. Do not silently absorb unrelated backlog work.
- If additional work is discovered:
  - create a non-blocking subtask when the parent can still satisfy every acceptance criterion; or
  - create a blocking subtask and block the parent when the parent cannot legitimately complete without that work.
- If blocked by a technical/product/dependency issue that cannot be resolved inside the assigned scope, use `taskctl block` before reporting the blocker.
- A task may be marked completed only after every acceptance criterion is satisfied and the task's required verification has actually been performed or explicitly permits an unverified external gate.
- Never end a normal task-execution turn with the assigned task still `in_progress`. The project Stop hook enforces this.

## Product versus implementation decisions

- The task and product specification define customer-visible behavior. Choose implementation details, libraries, data structures, algorithms, file organization, and technical patterns using professional judgment.
- Do not invent product behavior to make implementation easier.
- When a product decision is deliberately deferred, preserve an extensible boundary and use only the minimum representative behavior required by the assigned task.
- Do not convert examples or current content lists into closed taxonomies.
- Do not ask the user routine technical questions. Resolve implementation details autonomously.

## Working method

- Inspect the existing repository before adding new systems. Extend established patterns when they satisfy the contracts.
- Before editing, read the assigned task and the relevant `PA-*` requirements / `RM-ARC-*` contracts it cites.
- Do not create a second planning backlog for work already represented by task files.
- Do not maintain monolithic `BACKLOG.md`, `COMPLETED.md`, or append-only task-history files. Task definitions and per-task state records are the durable records.
- Preserve deterministic behavior where the specification requires determinism.
- Keep unfinished catalogues and balancing values data-driven and replaceable.

## Source control

- `main` is the canonical branch. Check work out of `main` into a Git worktree and implement there; never implement in the primary checkout.
- Commit every change to the worktree as you make it. Never end a turn with uncommitted work.
- When the work is complete and verified, merge it back into `main` without waiting for owner instruction.
- Every merge into `main` happens while holding the atomic merge lock: `./scripts/mergectl acquire` before, `./scripts/mergectl release` after, on every exit path.
- Always merge `main` into the worktree first, resolve conflicts there, re-verify, and only then merge the worktree into `main`.
- Resolve a conflict yourself only when the correct result is determined by facts, not preference. When it is not clearly fixable, leave `main` untouched, release the lock, and present the decision to the owner with a recommendation.
- Full detail: `.claude/rules/git.md`.

## Architecture invariants

- Follow `.claude/rules/product-contract.md` for gameplay/product invariants.
- Follow `.claude/rules/architecture.md` for structural boundaries and extensibility requirements.
- Follow `.claude/rules/testing.md` for verification expectations.
- Follow `.claude/rules/task-management.md` for task lifecycle, blockers, subtasks, and state rules.
- Follow `.claude/rules/git.md` for worktree isolation, commit discipline, merge-lock integration, and conflict escalation.
- Manual and automated actions must use the same underlying gameplay rules.
- Rune automation may consume only Character Known State; never give it unrestricted world-state visibility.
- The simple Rune rule interface and advanced graph interface must represent one canonical behavior model.

## Quality and verification

- A task is not complete merely because it compiles or launches.
- Add/update automated tests for deterministic simulation behavior and invariants when the affected layer is testable.
- Exercise the affected gameplay path end-to-end when a runnable client or harness exists and the task requires it.
- Never claim tests, builds, or runtime verification were performed unless they were actually run.
- Record exact verification evidence through `taskctl complete --verify ...`.
- Do not hide failures behind placeholder success paths.

## Agentic workflow

- `/execute-task <TASK-ID>` is the primary implementation workflow.
- `/spec-compliance-review <TASK-ID or scope>` is the independent requirements review workflow.
- `/implement-spec-task` is compatibility-only for uncatalogued work; it must create/identify a task before implementation rather than bypassing task tracking.
- Keep implementation and compliance review logically separate.

## Current phase

- This repository is building the pre-alpha foundation, not final content or balance.
- Representative content proves extensible systems; it does not establish final limits.
