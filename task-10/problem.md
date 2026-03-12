Task: Compute Diff Statistics

Implement `diff_stats` in `my-repo/vcs/diff.py`.

Requirements:
1. Accept a mapping of file paths to hunk lists (as returned by `compute_hunks`).
2. Count added (`+`) and removed (`-`) lines for each file.
3. Ignore context lines starting with a space.
4. Return a dict mapping file paths to `{added, removed, net}` counts.
5. `net` is `added - removed`.
6. Preserve file order based on the input mapping.
