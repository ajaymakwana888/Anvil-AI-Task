from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "my-repo"))

from vcs.diff import diff_stats


def test_counts_added_and_removed():
    hunks = {
        "file.txt": [
            {"lines": [" a\n", "-b\n", "+B\n", "+C\n"]}
        ]
    }
    result = diff_stats(hunks)
    assert result["file.txt"] == {"added": 2, "removed": 1, "net": 1}


def test_ignores_context_lines():
    hunks = {"file.txt": [{"lines": [" a\n", " b\n"]}]}
    result = diff_stats(hunks)
    assert result["file.txt"] == {"added": 0, "removed": 0, "net": 0}


def test_multiple_hunks_accumulate():
    hunks = {
        "file.txt": [
            {"lines": ["-a\n", "+b\n"]},
            {"lines": ["-c\n", "+d\n", "+e\n"]},
        ]
    }
    result = diff_stats(hunks)
    assert result["file.txt"] == {"added": 3, "removed": 2, "net": 1}


def test_multiple_files_preserve_order():
    hunks = {
        "a.txt": [{"lines": ["+a\n"]}],
        "b.txt": [{"lines": ["-b\n"]}],
    }
    result = diff_stats(hunks)
    assert list(result.keys()) == ["a.txt", "b.txt"]


def test_empty_hunks_results_zero():
    hunks = {"a.txt": []}
    result = diff_stats(hunks)
    assert result["a.txt"] == {"added": 0, "removed": 0, "net": 0}


def test_handles_missing_lines_key():
    hunks = {"a.txt": [{}]}
    result = diff_stats(hunks)
    assert result["a.txt"] == {"added": 0, "removed": 0, "net": 0}
