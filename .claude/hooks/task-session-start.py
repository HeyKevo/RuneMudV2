#!/usr/bin/env python3
import json
import os
import shlex
import sys


def main() -> int:
    try:
        data = json.load(sys.stdin)
    except Exception:
        return 0

    session_id = str(data.get("session_id") or "").strip()
    env_file = os.environ.get("CLAUDE_ENV_FILE", "")
    if not session_id or not env_file:
        return 0

    with open(env_file, "a", encoding="utf-8") as f:
        f.write(f"export RUNE_TASK_SESSION_ID={shlex.quote(session_id)}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
