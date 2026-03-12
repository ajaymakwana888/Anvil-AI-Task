from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "my-repo"))

from vcs.diff import compute_hunks


def test_single_line_replacement():
    old = ["a\n", "b\n", "c\n"]
    new = ["a\n", "B\n", "c\n"]
    hunks = compute_hunks(old, new, context=1)
    assert len(hunks) == 1
    hunk = hunks[0]
    assert hunk["old_start"] == 1
    assert hunk["new_start"] == 1
    assert hunk["lines"] == [" a\n", "-b\n", "+B\n", " c\n"]


def test_insertion_creates_hunk():
    old = ["a\n", "c\n"]
    new = ["a\n", "b\n", "c\n"]
    hunks = compute_hunks(old, new, context=0)
    hunk = hunks[0]
    assert hunk["lines"] == ["+b\n"]
    assert hunk["old_lines"] == 0
    assert hunk["new_lines"] == 1


def test_deletion_creates_hunk():
    old = ["a\n", "b\n", "c\n"]
    new = ["a\n", "c\n"]
    hunks = compute_hunks(old, new, context=1)
    assert hunks[0]["lines"][1].startswith("-b")


def test_multiple_hunks_when_far_apart():
    old = ["a\n", "b\n", "c\n", "d\n", "e\n", "f\n"]
    new = ["A\n", "b\n", "c\n", "d\n", "e\n", "F\n"]
    hunks = compute_hunks(old, new, context=0)
    assert len(hunks) == 2


def test_context_lines_respected():
    old = ["a\n", "b\n", "c\n", "d\n"]
    new = ["a\n", "B\n", "c\n", "d\n"]
    hunks = compute_hunks(old, new, context=2)
    assert hunks[0]["lines"] == [" a\n", "-b\n", "+B\n", " c\n", " d\n"]


def test_no_changes_returns_empty():
    old = ["a\n"]
    new = ["a\n"]
    assert compute_hunks(old, new) == []
