#!/usr/bin/env python3
import sys
import json
import os
import subprocess

REPO = "d:/Work Space/claude code/doomsday"

def git(*args):
    return subprocess.run(["git", "-C", REPO] + list(args), capture_output=True)

try:
    data = json.load(sys.stdin)
    file_path = (
        data.get("tool_input", {}).get("file_path") or
        data.get("tool_response", {}).get("filePath") or
        ""
    )

    if not file_path or not os.path.exists(file_path):
        sys.exit(0)

    git("add", file_path)

    # Only commit if there are staged changes
    result = git("diff", "--cached", "--quiet")
    if result.returncode != 0:
        filename = os.path.basename(file_path)
        git("commit", "-m", f"Update: {filename}")
except Exception:
    sys.exit(0)
