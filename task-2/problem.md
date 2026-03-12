Task: Parse Commit Messages

Implement `parse_commit_message` in `my-repo/vcs/commit.py`.

Requirements:
1. Ignore lines starting with `#` when parsing.
2. The first non-empty, non-comment line is the title.
3. The body is the block of text after the title, preserving blank lines, with comment lines removed.
4. Trailers are key/value lines of the form `Key: Value` at the end of the message, separated from the body by a blank line.
5. Trailers should be returned as an ordered list of `(key, value)` tuples.
6. Return a dict with keys `title`, `body`, and `trailers`.

Return empty strings or lists when the corresponding sections are missing.
