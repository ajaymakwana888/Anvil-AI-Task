Task: Select Commit Ranges

Implement `Repository.select_commit_range` in `my-repo/vcs/repository.py`.

Requirements:
1. Accept `spec` strings of the form `A..B`, `A...B`, or a single commit ID.
2. Use the `parents` mapping (commit -> parent) to walk ancestry.
3. For `A..B`, return commits reachable from `B` excluding those reachable from `A`.
4. For `A...B`, return commits that are in either ancestry but not both (symmetric difference).
5. For a single commit ID, return its ancestry list starting from that commit.
6. Preserve a stable traversal order from the starting commit backwards.

Return a list of commit IDs.
