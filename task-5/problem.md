Task: Apply Unified Diff Hunks

Implement `apply_hunks` in `my-repo/vcs/diff.py`.

Requirements:
1. Accept `original_lines` and a list of hunks created by `compute_hunks`.
2. Apply hunks sequentially and return the resulting list of lines.
3. Validate that context and removed lines match the original; raise `ValueError` on mismatch.
4. Support multiple hunks in a single file.
5. Preserve unchanged lines outside the hunks.
6. Hunk ranges are 1-based indices in `old_lines`.
