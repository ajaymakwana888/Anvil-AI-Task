from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "my-repo"))

from vcs.commit import parse_commit_message


def test_title_ignores_comments_and_blanks():
    message = """

# skip this

Add feature X

Details here
"""
    result = parse_commit_message(message)
    assert result["title"] == "Add feature X"


def test_body_preserves_blank_lines():
    message = """Title line

Body line 1

Body line 2
"""
    result = parse_commit_message(message)
    assert result["body"] == "Body line 1\n\nBody line 2"


def test_trailers_parsed_at_end():
    message = """Title

Body text

Reviewed-by: Ada Lovelace
Signed-off-by: Alan Turing
"""
    result = parse_commit_message(message)
    assert result["trailers"] == [
        ("Reviewed-by", "Ada Lovelace"),
        ("Signed-off-by", "Alan Turing"),
    ]


def test_trailers_require_blank_line():
    message = """Title
Body text
Reviewed-by: Ada
"""
    result = parse_commit_message(message)
    assert result["trailers"] == []
    assert result["body"] == "Body text\nReviewed-by: Ada"


def test_comment_lines_removed_from_body():
    message = """Title

Keep this line
# comment
Another line
"""
    result = parse_commit_message(message)
    assert result["body"] == "Keep this line\nAnother line"


def test_missing_sections_are_empty():
    message = """\n\n# only comments\n"""
    result = parse_commit_message(message)
    assert result["title"] == ""
    assert result["body"] == ""
    assert result["trailers"] == []
