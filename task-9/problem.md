Task: Parse Pathspec Arguments

Implement `parse_pathspecs` in `my-repo/vcs/cli.py`.

Requirements:
1. Accept a list of string arguments.
2. Return a tuple `(includes, excludes)`.
3. Arguments starting with `:!` are excludes (strip the prefix).
4. Arguments starting with `!` are excludes unless escaped as `\!`.
5. Escaped `\!` should be treated as a literal `!` prefix and placed in includes.
6. If `includes` is empty, default it to `["**"]`.

Maintain the original order of includes and excludes.
