from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "my-repo"))

from vcs.index import build_status


def test_staged_detects_add_modify_delete():
    head = {"a.txt": "1", "b.txt": "2"}
    index = {"a.txt": "1", "b.txt": "3", "c.txt": "9"}
    working = {"a.txt": "1", "b.txt": "3", "c.txt": "9"}
    result = build_status(head, index, working, set())
    assert result["staged"] == ["b.txt", "c.txt"]


def test_staged_detects_deleted_from_index():
    head = {"a.txt": "1", "b.txt": "2"}
    index = {"a.txt": "1"}
    working = {"a.txt": "1"}
    result = build_status(head, index, working, set())
    assert result["staged"] == ["b.txt"]


def test_unstaged_detects_working_changes():
    head = {"a.txt": "1"}
    index = {"a.txt": "1"}
    working = {"a.txt": "2"}
    result = build_status(head, index, working, set())
    assert result["unstaged"] == ["a.txt"]


def test_untracked_files():
    head = {"a.txt": "1"}
    index = {"a.txt": "1"}
    working = {"a.txt": "1", "new.txt": "X"}
    result = build_status(head, index, working, set())
    assert result["untracked"] == ["new.txt"]


def test_deleted_files_not_staged():
    head = {"a.txt": "1"}
    index = {"a.txt": "1"}
    working = {}
    result = build_status(head, index, working, set())
    assert result["deleted"] == ["a.txt"]
    assert result["staged"] == []


def test_ignored_paths_are_filtered():
    head = {"a.txt": "1"}
    index = {"a.txt": "2"}
    working = {"a.txt": "3"}
    result = build_status(head, index, working, {"a.txt"})
    assert result == {"staged": [], "unstaged": [], "untracked": [], "deleted": []}
