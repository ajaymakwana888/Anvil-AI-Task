Task: Format Commit Logs

Implement `format_log` in `my-repo/vcs/commit.py`.

Requirements:
1. Accept a list of commit dicts with keys: `id`, `message`, `author`, and `timestamp`.
2. Output blocks with `commit <id>`, `Author: <author>`, and `Date: <timestamp>` lines.
3. Indent message lines by `indent` spaces (default 4).
4. Wrap message lines to `width` characters (including indentation).
5. Preserve blank lines within the message body.
6. Separate commits with a single blank line.
