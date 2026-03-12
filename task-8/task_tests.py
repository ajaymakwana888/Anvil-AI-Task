from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "my-repo"))

from vcs.index import update_stage


def test_add_new_entry():
    result = update_stage({}, "a.txt", "hash1", "add")
    assert result == {"a.txt": "hash1"}


def test_add_existing_raises():
    try:
        update_stage({"a.txt": "hash1"}, "a.txt", "hash1", "add")
    except KeyError:
        assert True
    else:
        raise AssertionError("Expected KeyError")


def test_modify_updates_hash():
    result = update_stage({"a.txt": "hash1"}, "a.txt", "hash2", "modify")
    assert result == {"a.txt": "hash2"}


def test_modify_missing_raises():
    try:
        update_stage({}, "a.txt", "hash2", "modify")
    except KeyError:
        assert True
    else:
        raise AssertionError("Expected KeyError")


def test_delete_removes_entry():
    result = update_stage({"a.txt": "hash1"}, "a.txt", None, "delete")
    assert result == {}


def test_original_dict_not_mutated():
    original = {"a.txt": "hash1"}
    result = update_stage(original, "a.txt", None, "delete")
    assert original == {"a.txt": "hash1"}
    assert result == {}
