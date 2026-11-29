#!/usr/bin/env python3
"""Hermes cron wrapper: run life-harness decide and emit only due reminders.

Copy this file to ~/.hermes/scripts/life-harness-check.py. Hermes requires
cron scripts to live under that directory.
"""
import subprocess
import sys
from pathlib import Path

HOME = Path.home()
STATE = HOME / ".life-harness/state.json"
LH_CANDIDATES = [
    HOME / ".hermes/skills/life/life-harness/scripts/lh.py",
    HOME / ".hermes/skills/life-harness/scripts/lh.py",
    HOME / "workspace/skills/life-harness/scripts/lh.py",
]


def main():
    if not STATE.exists():
        return 0
    lh = next((p for p in LH_CANDIDATES if p.exists()), None)
    if lh is None:
        print("life-harness error: scripts/lh.py not found in known install locations")
        return 1
    proc = subprocess.run(
        [sys.executable, str(lh), "decide", str(STATE), "--write"],
        text=True,
        capture_output=True,
    )
    if proc.stdout:
        print(proc.stdout, end="")
    if proc.returncode != 0:
        if proc.stderr:
            print(proc.stderr, end="", file=sys.stderr)
        return proc.returncode
    return 0


if __name__ == "__main__":
    sys.exit(main())
