# Rune MUD Task Tracking Overlay

This overlay changes implementation work from monolithic backlog/completed files to one immutable task definition plus one small state JSON per task.

## Merge these files into the repository root

- `CLAUDE.md` — replacement for the current project instructions.
- `.claude/rules/task-management.md` — new standing task lifecycle rules.
- `.claude/skills/execute-task/SKILL.md` — new primary implementation Skill.
- `.claude/skills/implement-spec-task/SKILL.md` — replacement compatibility wrapper; prevents uncatalogued implementation from bypassing task tracking.
- `.claude/skills/spec-compliance-review/SKILL.md` — replacement reviewer that understands task IDs/state.
- `.claude/hooks/task-session-start.py` — binds Claude's session ID into Bash via `RUNE_TASK_SESSION_ID`.
- `.claude/hooks/task-stop-guard.py` — prevents a normal turn from ending with its task still `in_progress`.
- `.claude/hooks/task-state-guard.py` — blocks common direct edits to `.task/state/`.
- `.claude/settings.json` — project hook registration. If your repo already has this file, merge the `hooks` object rather than overwriting unrelated settings.
- `scripts/taskctl` — sole task-state mutation/query command.
- `.task/README.md` — tracker documentation.
- `.task/state/*.json` — initialized state files for the current task package.
- `.gitignore.task-tracking.snippet` — append these entries to the real `.gitignore`.

## Keep existing files

Keep these existing files/rules unchanged unless you have other edits:

- `docs/Rune_MUD_Pre-Alpha_Specification.md`
- `.claude/rules/product-contract.md`
- `.claude/rules/architecture.md`
- `.claude/rules/testing.md`
- `tasks/ARCHITECTURE-CONTRACTS.md`
- all current original `tasks/T-*.md` definitions

## First-time setup

After copying the overlay into the repo:

```bash
chmod +x scripts/taskctl .claude/hooks/*.py
cat .gitignore.task-tracking.snippet >> .gitignore
./scripts/taskctl init
./scripts/taskctl validate
```

Commit `.task/state/` with the project. Do not commit `.task/sessions/`.

Restart Claude Code after installing `.claude/settings.json` so the `SessionStart` hook exports the session ID.

## Normal usage

User prompt:

```text
Take Task T-027A and complete it.
```

Claude should use `/execute-task T-027A` automatically or follow the same workflow.

Manual status queries:

```bash
./scripts/taskctl ready
./scripts/taskctl list pending
./scripts/taskctl list blocked
./scripts/taskctl list completed
./scripts/taskctl show T-027A
```

## Crash recovery

If a Claude process is killed while a task is `in_progress`, the Stop hook cannot run. After confirming that no live agent owns the task:

```bash
./scripts/taskctl recover T-027A --reason "Agent session terminated before task closure" --force
```

This deliberately records the task as blocked rather than silently returning it to pending.
