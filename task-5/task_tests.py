from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "my-repo"))

from vcs.diff import apply_hunks, compute_hunks


def test_apply_single_hunk():
    old = ["a\n", "b\n", "c\n"]
    new = ["a\n", "B\n", "c\n"]
    hunks = compute_hunks(old, new, context=1)
    assert apply_hunks(old, hunks) == new


def test_apply_multiple_hunks():
    old = ["a\n", "b\n", "c\n", "d\n", "e\n"]
    new = ["A\n", "b\n", "c\n", "d\n", "E\n"]
    hunks = compute_hunks(old, new, context=0)
    assert apply_hunks(old, hunks) == new


def test_apply_insertion():
    old = ["a\n", "c\n"]
    new = ["a\n", "b\n", "c\n"]
    hunks = compute_hunks(old, new, context=1)
    assert apply_hunks(old, hunks) == new


def test_apply_deletion():
    old = ["a\n", "b\n", "c\n"]
    new = ["a\n", "c\n"]
    hunks = compute_hunks(old, new, context=1)
    assert apply_hunks(old, hunks) == new


def test_apply_raises_on_context_mismatch():
    old = ["a\n", "b\n"]
    hunks = [
        {
            "old_start": 1,
            "old_lines": 2,
            "new_start": 1,
            "new_lines": 2,
            "lines": [" a\n", "-b\n", "+B\n", " c\n"],
        }
    ]
    try:
        apply_hunks(old, hunks)
    except ValueError as exc:
        assert "context" in str(exc).lower()
    else:
        raise AssertionError("Expected ValueError")


def test_apply_preserves_trailing_lines():
    old = ["a\n", "b\n", "c\n", "d\n"]
    new = ["a\n", "B\n", "c\n", "d\n"]
    hunks = compute_hunks(old, new, context=0)
    assert apply_hunks(old, hunks) == new
