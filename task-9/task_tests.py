from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "my-repo"))

from vcs.cli import parse_pathspecs


def test_parses_includes_and_excludes():
    includes, excludes = parse_pathspecs(["src", ":!tests", "!docs"])
    assert includes == ["src"]
    assert excludes == ["tests", "docs"]


def test_escaped_bang_is_literal():
    includes, excludes = parse_pathspecs(["\\!important", "!skip"])
    assert includes == ["!important"]
    assert excludes == ["skip"]


def test_default_include_when_empty():
    includes, excludes = parse_pathspecs(["!skip"])
    assert includes == ["**"]
    assert excludes == ["skip"]


def test_preserves_order():
    includes, excludes = parse_pathspecs(["a", "b", "!c", ":!d"])
    assert includes == ["a", "b"]
    assert excludes == ["c", "d"]


def test_handles_empty_input():
    includes, excludes = parse_pathspecs([])
    assert includes == ["**"]
    assert excludes == []


def test_colon_bang_with_empty_pattern():
    includes, excludes = parse_pathspecs([":!"])
    assert includes == ["**"]
    assert excludes == []
