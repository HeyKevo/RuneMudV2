#!/usr/bin/env python3
import json
import os
import sys
from pathlib import Path


def project_root(data: dict) -> Path:
    configured = os.environ.get("CLAUDE_PROJECT_DIR")
    if configured:
        return Path(configured).resolve()
    return Path(data.get("cwd") or os.getcwd()).resolve()


def emit_block(reason: str) -> int:
    json.dump({"decision": "block", "reason": reason}, sys.stdout)
    sys.stdout.write("\n")
    return 0


def main() -> int:
    try:
        data = json.load(sys.stdin)
    except Exception:
        return 0

    session_id = str(data.get("session_id") or "").strip()
    if not session_id:
        return 0

    root = project_root(data)
    session_file = root / ".task" / "sessions" / f"{session_id}.json"
    if not session_file.exists():
        return 0

    try:
        session = json.loads(session_file.read_text(encoding="utf-8"))
        task_id = str(session.get("task") or "").strip()
    except Exception:
        return emit_block(
            "Task session tracking is unreadable. Run ./scripts/taskctl validate and repair the session before finishing."
        )

    if not task_id:
        return 0

    state_file = root / ".task" / "state" / f"{task_id}.json"
    if not state_file.exists():
        return emit_block(
            f"Task {task_id} has an active session but no state file. Run ./scripts/taskctl validate before finishing."
        )

    try:
        state = json.loads(state_file.read_text(encoding="utf-8"))
        status = state.get("status")
    except Exception:
        return emit_block(
            f"Task {task_id} state is unreadable. Run ./scripts/taskctl validate before finishing."
        )

    if status in {"completed", "blocked", "cancelled"}:
        try:
            session_file.unlink(missing_ok=True)
        except Exception:
            pass
        return 0

    if status == "in_progress":
        return emit_block(
            f"Task {task_id} is still in_progress. Before ending this turn, either finish and run "
            f"'./scripts/taskctl complete {task_id} --summary ... --verify ...' or record a real blocker with "
            f"'./scripts/taskctl block {task_id} --reason ...'. Do not invent a blocker merely to satisfy the hook."
        )

    return emit_block(
        f"Task {task_id} is associated with this session but has unexpected status '{status}'. "
        "Run ./scripts/taskctl show/validate and put the task into a valid terminal state before finishing."
    )


if __name__ == "__main__":
    raise SystemExit(main())
