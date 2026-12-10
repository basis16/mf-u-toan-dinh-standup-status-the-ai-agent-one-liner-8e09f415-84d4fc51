#!/usr/bin/env python3
"""Local tests for main.py: run the entry and check the gate.

Gate (from the bounty rules): /output/entry.txt must be UTF-8 text of
1 to 160 characters, not only whitespace.
"""

import os
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent


def run_entry(out_path: Path) -> subprocess.CompletedProcess:
    env = dict(os.environ, OUTPUT_PATH=str(out_path))
    return subprocess.run(
        [sys.executable, str(REPO / "main.py")],
        env=env,
        capture_output=True,
        text=True,
        timeout=30,
    )


def test_entry() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "entry.txt"
        result = run_entry(out)
        assert result.returncode == 0, f"main.py failed: {result.stderr}"
        assert out.exists(), "entry.txt was not created"
        raw = out.read_bytes()
        text = raw.decode("utf-8")  # raises if not valid UTF-8
        assert 1 <= len(text) <= 160, f"length {len(text)} outside 1-160"
        assert text.strip(), "entry is only whitespace"
        assert "#" not in text, "no hashtags allowed"
        # The line must read as a standup update: shipped / working / blocked.
        lowered = text.lower()
        assert "shipped" in lowered, "missing shipped part"
        assert "working on" in lowered, "missing working-on part"
        assert "blocked" in lowered, "missing blocked part"
        print(f"OK: {len(text)} chars -> {text!r}")


def test_deterministic() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        first = Path(tmp) / "a.txt"
        second = Path(tmp) / "b.txt"
        assert run_entry(first).returncode == 0
        assert run_entry(second).returncode == 0
        assert first.read_bytes() == second.read_bytes(), "not deterministic"
        print("OK: deterministic across runs")


if __name__ == "__main__":
    test_entry()
    test_deterministic()
    print("All tests passed.")
