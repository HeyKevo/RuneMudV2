# Task Management Rules

These rules govern repository task execution. They exist to keep task state small, deterministic, auditable, and reliable across agent sessions.

## Durable records

Each task has two independent records:

1. `tasks/<TASK-ID>-*.md` — immutable implementation definition for normal execution work.
2. `.task/state/<TASK-ID>.json` — small mutable execution-state record.

Do not move completed task definitions, append completion logs to them, or merge them into backlog/completed documents.

Generated subtasks live under `tasks/generated/` and receive their own state record.

## Allowed states

Primary states are:

- `pending`
- `in_progress`
- `blocked`
- `completed`
- `cancelled` (administrative only; do not use unless explicitly justified)

Only `./scripts/taskctl` may mutate task state.

## Starting a task

Before work:

1. `./scripts/taskctl show <ID>`
2. Confirm dependencies are completed.
3. `./scripts/taskctl start <ID>`
4. Read the task definition and cited contracts/requirements.

`taskctl start` claims the task. Do not work around a claim owned by another session.

## Completion

Complete a task only when:

- every acceptance criterion is satisfied;
- required verification was actually run;
- no blocking discovered work remains;
- the implementation does not knowingly violate cited contracts/requirements.

Use:

```bash
./scripts/taskctl complete <ID> \
  --summary "Concise completed behavior" \
  --verify "Exact test/build/runtime check and result"
```

Supply multiple `--verify` arguments when useful.

Never report a task completed before `taskctl complete` succeeds.

## Blockers

A blocker is something that prevents the assigned task from legitimately satisfying its acceptance criteria within its authorized scope.

Use:

```bash
./scripts/taskctl block <ID> --reason "Specific blocker and what is required"
```

A blocker reason must be concrete enough that another agent can understand what must change before retrying.

Do not use blockers for ordinary implementation difficulty that can be solved within the assigned task.

## Discovered subtasks

Create a subtask instead of expanding the parent invisibly.

Non-blocking work:

```bash
./scripts/taskctl add-subtask <PARENT-ID> \
  --title "Short task title" \
  --description "What was discovered and why it is separate"
```

Blocking work:

```bash
./scripts/taskctl add-subtask <PARENT-ID> \
  --title "Short task title" \
  --description "Required work preventing parent completion" \
  --blocking
```

A blocking subtask automatically blocks the parent and releases its active claim.

A non-blocking subtask must not be used to hide unsatisfied parent acceptance criteria.

## Restarting blocked work

When the blocker is resolved:

```bash
./scripts/taskctl unblock <ID>
./scripts/taskctl start <ID>
```

If `blocked_by` contains task IDs, `unblock` should succeed only after those tasks are completed unless an administrator explicitly overrides the state outside normal agent execution.

## Session termination

Normal task turns must finish with the assigned task in a terminal state (`completed` or `blocked`).

The Stop hook checks the session's current task. If it is still `in_progress`, Claude must continue and either:

- finish and complete it; or
- record a real blocker.

Do not mark a task blocked merely to satisfy the Stop hook if no blocker exists.

## Task queries

Use generated queries rather than maintaining index documents:

```bash
./scripts/taskctl list pending
./scripts/taskctl list in_progress
./scripts/taskctl list blocked
./scripts/taskctl list completed
./scripts/taskctl ready
./scripts/taskctl current
./scripts/taskctl validate
```

Generated views are disposable. Individual task definitions and state files are authoritative.

## State-file protection

Do not edit `.task/state/` with Write/Edit, `sed`, shell redirection, Python one-offs, `jq`, or similar tools.

Use `taskctl` for every transition. Project hooks block common direct-edit paths.

## Concurrency

- One active claimant per task.
- Task claims use the repository Git common directory when available so multiple worktrees cannot intentionally claim the same task at the same time.
- Do not remove another session's claim.
- If a session crashes and leaves an orphaned claim, report it to the user or use the explicit administrative recovery command documented by `taskctl --help`; do not silently steal the task.
