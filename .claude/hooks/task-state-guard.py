#!/usr/bin/env python3
import json
import os
import re
import sys
from pathlib import Path


def normalize(value: str) -> str:
    return value.replace("\\", "/")


def deny(reason: str) -> int:
    json.dump(
        {
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "deny",
                "permissionDecisionReason": reason,
            }
        },
        sys.stdout,
    )
    sys.stdout.write("\n")
    return 0


def main() -> int:
    try:
        data = json.load(sys.stdin)
    except Exception:
        return 0

    tool = str(data.get("tool_name") or "")
    tool_input = data.get("tool_input") or {}

    if tool in {"Write", "Edit"}:
        path = normalize(str(tool_input.get("file_path") or ""))
        if "/.task/state/" in path or path.endswith("/.task/state"):
            return deny("Task state files may only be modified through ./scripts/taskctl.")
        return 0

    if tool in {"Bash", "PowerShell"}:
        command = normalize(str(tool_input.get("command") or ""))
        if not re.search(r"(?:^|[ /])\.task/state(?:/|$)", command):
            return 0

        # taskctl is the sole sanctioned writer/query interface for state.
        if re.search(r"(?:^|[;&| ]|\./|/)(?:scripts/)?taskctl(?:\s|$)", command):
            return 0
        return deny(
            "Direct shell access to .task/state is blocked. Use ./scripts/taskctl show/list/ready/validate or a taskctl state transition."
        )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
