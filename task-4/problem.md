Task: Compute Unified Diff Hunks

Implement `compute_hunks` in `my-repo/vcs/diff.py`.

Requirements:
1. Accept `old_lines`, `new_lines`, and `context` (default 3).
2. Return a list of hunks, each a dict with keys: `old_start`, `old_lines`, `new_start`, `new_lines`, and `lines`.
3. `lines` contains the unified diff lines prefixed with ` `, `-`, or `+`.
4. Only include hunks where there is at least one change.
5. Use the requested number of context lines on both sides.
6. Ensure hunk ranges are 1-based and consistent with the lines list.

Do not include file headers.
