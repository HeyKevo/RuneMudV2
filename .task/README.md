# Rune MUD Task State

- `state/` contains one small versioned JSON record per task and is the authoritative execution status.
- `sessions/` is transient/session-local and should be gitignored.
- Do not edit state JSON directly. Use `./scripts/taskctl`.
- Original task definitions remain under `tasks/`.
- Agent-created subtasks are written under `tasks/generated/`.

Initialize/synchronize state records after changing the task package:

```bash
./scripts/taskctl init
./scripts/taskctl validate
```
