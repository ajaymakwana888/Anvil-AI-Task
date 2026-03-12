from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "my-repo"))

from vcs.commit import format_log


def test_formats_single_commit_block():
    entry = {
        "id": "abc123",
        "message": "Title line\n\nBody line",
        "author": "Ada",
        "timestamp": "2026-01-01",
    }
    output = format_log([entry], width=50, indent=4)
    assert "commit abc123" in output
    assert "Author: Ada" in output
    assert "Date: 2026-01-01" in output


def test_indentation_applied():
    entry = {
        "id": "abc123",
        "message": "Hello world",
        "author": "Ada",
        "timestamp": "2026-01-01",
    }
    output = format_log([entry], width=50, indent=2)
    assert "  Hello world" in output


def test_wraps_long_lines():
    entry = {
        "id": "abc123",
        "message": "This is a long line that should wrap",
        "author": "Ada",
        "timestamp": "2026-01-01",
    }
    output = format_log([entry], width=24, indent=4)
    lines = [line for line in output.split("\n") if line.startswith("    ")]
    assert all(len(line) <= 24 for line in lines)


def test_preserves_blank_lines():
    entry = {
        "id": "abc123",
        "message": "Title\n\nBody",
        "author": "Ada",
        "timestamp": "2026-01-01",
    }
    output = format_log([entry], width=80, indent=4)
    assert "    " in output.split("\n")


def test_multiple_commits_separated():
    entries = [
        {"id": "a", "message": "One", "author": "Ada", "timestamp": "t1"},
        {"id": "b", "message": "Two", "author": "Bob", "timestamp": "t2"},
    ]
    output = format_log(entries, width=80, indent=4)
    assert "commit a" in output and "commit b" in output
    assert "\n\ncommit b" in output


def test_handles_empty_message():
    entry = {"id": "a", "message": "", "author": "Ada", "timestamp": "t1"}
    output = format_log([entry], width=80, indent=4)
    assert "commit a" in output
