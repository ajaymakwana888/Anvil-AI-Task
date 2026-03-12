Task: Update the Staging Index

Implement `update_stage` in `my-repo/vcs/index.py`.

Requirements:
1. Accept `index_entries`, `path`, `new_hash`, and `mode`.
2. `mode` is one of `add`, `modify`, or `delete`.
3. Return a new dict without mutating the input.
4. For `add`, raise `KeyError` if the path already exists.
5. For `modify`, raise `KeyError` if the path does not exist.
6. For `delete`, remove the path or raise `KeyError` if missing.

Return the updated index entries.
