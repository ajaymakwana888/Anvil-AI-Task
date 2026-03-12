Task: Build Repository Status Summary

Implement `build_status` in `my-repo/vcs/index.py`.

Requirements:
1. Input arguments are `head_entries`, `index_entries`, `working_entries`, and `ignored`.
2. `staged` includes paths where the index differs from `head_entries` (added, modified, or staged deletions).
3. `unstaged` includes paths where the working tree differs from the index.
4. `untracked` includes paths in the working tree that are not in `head_entries` or `index_entries`.
5. `deleted` includes paths that are in `head_entries` but missing from the working tree and not staged for deletion.
6. Ignore any path in `ignored`.

Return a dict with sorted lists for keys: `staged`, `unstaged`, `untracked`, `deleted`.
