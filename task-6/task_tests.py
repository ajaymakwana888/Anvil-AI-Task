from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "my-repo"))

from vcs.repository import Repository


def test_single_commit_range():
    parents = {"C": "B", "B": "A", "A": None}
    repo = Repository(".")
    assert repo.select_commit_range("C", parents) == ["C", "B", "A"]


def test_double_dot_range():
    parents = {"D": "C", "C": "B", "B": "A", "A": None}
    repo = Repository(".")
    result = repo.select_commit_range("B..D", parents)
    assert result == ["D", "C"]


def test_symmetric_range():
    parents = {"E": "C", "D": "C", "C": "B", "B": "A", "A": None}
    repo = Repository(".")
    result = repo.select_commit_range("D...E", parents)
    assert set(result) == {"D", "E"}


def test_range_with_missing_parent_stops():
    parents = {"C": "B", "B": None}
    repo = Repository(".")
    result = repo.select_commit_range("C", parents)
    assert result == ["C", "B"]


def test_double_dot_with_same_commit_returns_empty():
    parents = {"A": None}
    repo = Repository(".")
    assert repo.select_commit_range("A..A", parents) == []


def test_symmetric_range_includes_non_shared():
    parents = {"F": "D", "E": "C", "D": "B", "C": "B", "B": "A", "A": None}
    repo = Repository(".")
    result = repo.select_commit_range("F...E", parents)
    assert set(result) == {"F", "E", "D", "C"}
