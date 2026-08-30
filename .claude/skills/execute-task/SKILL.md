---
name: execute-task
description: Execute one Rune MUD microtask by task ID using the repository task tracker. Use when the user says to take, implement, finish, complete, or work on a specific T-* task. This workflow claims the task, implements only its authorized scope, verifies acceptance criteria, files discovered subtasks, and records either completed or blocked state before ending.
argument-hint: "<TASK-ID>"
---

# Execute Rune MUD task

Assigned task: **$ARGUMENTS**

Work on exactly one primary task unless the user explicitly assigns more than one.

## 1. Establish task state

Run:

```bash
./scripts/taskctl show $ARGUMENTS
./scripts/taskctl start $ARGUMENTS
```

If `start` refuses because dependencies are incomplete, another session owns the task, or the task is blocked, do not bypass it. Report or resolve the recorded condition through the task workflow.

## 2. Read the authoritative scope

Read the task definition path returned by `taskctl show` completely.

Then read only the relevant supporting sources:

- cited `PA-*` requirements in `docs/Rune_MUD_Pre-Alpha_Specification.md`;
- cited `RM-ARC-*` contracts / `tasks/ARCHITECTURE-CONTRACTS.md` when present;
- `CLAUDE.md` and applicable `.claude/rules/`;
- existing code/tests that own the behavior.

The task defines authorized implementation scope. Product/architecture contracts constrain what implementations are valid.

Do not edit the original task definition during execution.

## 3. Implement

- Inspect before editing.
- Implement the real behavior through established domain paths; avoid disconnected stubs and parallel systems.
- Make routine technical decisions autonomously.
- Do not silently add unrelated features.
- Preserve deterministic and data-driven boundaries required by the task/contracts.

## 4. Handle discovered work explicitly

If additional work is useful but not required for the parent acceptance criteria, file a non-blocking subtask:

```bash
./scripts/taskctl add-subtask $ARGUMENTS \
  --title "..." \
  --description "..."
```

If the discovered work is required before the parent can honestly complete, create a blocking subtask:

```bash
./scripts/taskctl add-subtask $ARGUMENTS \
  --title "..." \
  --description "..." \
  --blocking
```

The blocking form ends the parent attempt as `blocked`. Report the blocker and stop implementation of the parent.

Do not create a subtask merely to avoid difficult acceptance criteria that belong to the assigned task.

## 5. Verify

Before completion:

1. Re-read every acceptance criterion.
2. Run every verification the task requires that is available in the repository.
3. Run relevant regression/build/static checks.
4. Exercise required end-to-end behavior when the task says to do so and a runnable harness exists.
5. Never claim a check ran if it did not.

## 6. Close the task

### Complete

Only after all criteria are satisfied:

```bash
./scripts/taskctl complete $ARGUMENTS \
  --summary "What is now implemented" \
  --verify "Exact verification and result"
```

Add additional `--verify` arguments as needed.

### Block

If progress cannot continue without work outside the authorized task scope or an unresolved contract/dependency:

```bash
./scripts/taskctl block $ARGUMENTS \
  --reason "Specific blocker and what is required"
```

Never finish the turn with the task still `in_progress`. Do not manufacture a blocker merely to satisfy this rule.

## 7. Report

Keep the final report concise:

- **Task:** ID and title.
- **Status:** Completed or Blocked.
- **Implemented:** main behavior/files.
- **Verification:** exact checks/results.
- **Subtasks:** any created IDs and whether they block the parent.
- **Blocker:** only when blocked.
