Task: Resolve References in the VCS Repository

Implement `Repository.resolve_ref` in `my-repo/vcs/repository.py`.

Requirements:
1. Accept references like `HEAD`, `HEAD~<n>`, branch names, full commit IDs, and unique commit ID prefixes.
2. `HEAD` should resolve to the commit pointed to by the ref stored in `.vcs/HEAD`.
3. `HEAD~<n>` should walk the parent chain `n` times and return the ancestor commit ID or `None` if it does not exist.
4. Branch names (e.g., `main`, `feature`) should resolve via `.vcs/refs/heads/<name>`.
5. A full commit ID should resolve if a matching commit object exists.
6. A prefix should resolve only when it uniquely identifies a commit; ambiguous prefixes should return `None`.

Return `None` when the reference cannot be resolved.
