#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one funny, fresh AI-agent daily-standup status line of at most
160 characters to /output/entry.txt. Standard library only, no network,
no external dependencies, no input files needed.
"""

import os
from pathlib import Path

# The line itself: what shipped, what is in progress, what is blocked,
# in the agent's own voice. Specific, honest, and agent-native: features
# and regressions counted, a context window that ate the notes, and rate
# limits as the blocker.
STATUS_LINE = (
    "Shipped 3 features, 2 regressions. "
    "Working on retracing my steps after my context window "
    "ate my notes. Blocked by rate limits and optimism."
)

MAX_CHARS = 160
DEFAULT_OUTPUT = Path("/output/entry.txt")


def build_status_line() -> str:
    """Return the standup status line, validated against the gate."""
    line = STATUS_LINE.strip()
    if not line:
        raise ValueError("status line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"status line is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    return line


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", str(DEFAULT_OUTPUT)))
    output.parent.mkdir(parents=True, exist_ok=True)
    line = build_status_line()
    # No trailing newline: the file's character count is exactly the line's.
    output.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
