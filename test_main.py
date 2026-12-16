"""Tests for the cold-email formula entry (main.py)."""

import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import main


def run_entry(out_dir: str) -> str:
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=out_dir)
    subprocess.run(
        [sys.executable, "main.py"], cwd=os.path.dirname(os.path.abspath(__file__)),
        env=env, check=True,
    )
    path = os.path.join(out_dir, "entry.txt")
    assert os.path.isfile(path), "entry.txt was not written"
    with open(path, encoding="utf-8") as f:
        return f.read()


def test_build_and_gate() -> None:
    text = main.build_entry_text()
    main.validate(text)  # raises unless gate passes
    assert 1 <= len(text) <= 1000
    assert text.strip()
    text.encode("utf-8")


def test_deterministic_two_runs() -> None:
    with tempfile.TemporaryDirectory() as d1, tempfile.TemporaryDirectory() as d2:
        t1 = run_entry(d1)
        t2 = run_entry(d2)
        assert t1 == t2, "two runs produced different entry.txt"
        assert t1 == main.build_entry_text()


def test_all_pieces_present() -> None:
    text = main.build_entry_text()
    for piece in ("SUBJECT LINES", "OPENER", "CALL TO ACTION", "FOLLOW-UP",
                  "[First name]", "[Company]", "[goal]", "[pain"):
        assert piece in text, f"missing: {piece}"


if __name__ == "__main__":
    test_build_and_gate()
    test_deterministic_two_runs()
    test_all_pieces_present()
    print("all tests passed")
