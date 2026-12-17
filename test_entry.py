# SPDX-License-Identifier: MIT
"""Gate and word-count tests for the cat's resignation line."""

import os
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main import LINE  # noqa: E402


def test_word_count_at_most_25():
    assert len(LINE.split()) <= 25, len(LINE.split())


def test_gate_characters():
    # Kit gate: UTF-8 text of 1 to 200 characters, not only whitespace.
    text = LINE + "\n"
    assert 1 <= len(text) <= 200
    assert text.strip()
    text.encode("utf-8")  # must be encodable


def test_single_line():
    assert "\n" not in LINE
    assert LINE == LINE.strip()


def test_program_writes_entry():
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "entry.txt"
        env = {**os.environ, "OUTPUT_PATH": str(out)}
        subprocess.run(
            [sys.executable, "-P", "-s", "main.py"],
            cwd=os.path.dirname(os.path.abspath(__file__)),
            env=env,
            check=True,
        )
        assert out.read_text(encoding="utf-8") == LINE + "\n"


if __name__ == "__main__":
    test_word_count_at_most_25()
    test_gate_characters()
    test_single_line()
    test_program_writes_entry()
    print(f"all tests pass: {len(LINE.split())} words, {len(LINE) + 1} chars")
    print(LINE)
