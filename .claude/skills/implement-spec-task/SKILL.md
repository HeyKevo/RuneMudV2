---
name: implement-spec-task
description: Compatibility workflow for Rune MUD implementation requests that are not already expressed as a T-* microtask. Prefer /execute-task whenever a task ID exists. Use this only when the user explicitly asks for uncatalogued implementation work; first create or identify a tracked task, then execute through the normal task workflow.
disable-model-invocation: true
---

# Compatibility implementation workflow

The microtask system is the implementation source of truth.

1. Search `tasks/` for an existing task that covers the requested work.
2. If a matching task exists, invoke/follow `/execute-task <TASK-ID>`.
3. If no task exists and the user explicitly authorized new implementation work, create a tracked task/subtask through `./scripts/taskctl` before modifying game code.
4. Do not implement uncatalogued work while leaving task tracking unaware of it.

Do not use this workflow to revise the product specification or task backlog unless the user explicitly requested planning/backlog maintenance rather than implementation.
