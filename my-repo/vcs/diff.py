from __future__ import annotations

from difflib import SequenceMatcher
from typing import Dict, List


def compute_hunks(
    old_lines: List[str],
    new_lines: List[str],
    context: int = 3,
) -> List[Dict[str, object]]:
    matcher = SequenceMatcher(a=old_lines, b=new_lines)
    groups = matcher.get_grouped_opcodes(n=context)
    hunks: List[Dict[str, object]] = []

    for group in groups:
        if not group:
            continue
        old_start = group[0][1] + 1
        new_start = group[0][3] + 1
        old_count = group[-1][2] - group[0][1]
        new_count = group[-1][4] - group[0][3]

        lines: List[str] = []
        for tag, i1, i2, j1, j2 in group:
            if tag == "equal":
                for line in old_lines[i1:i2]:
                    lines.append(f" {line}")
            elif tag == "delete":
                for line in old_lines[i1:i2]:
                    lines.append(f"-{line}")
            elif tag == "insert":
                for line in new_lines[j1:j2]:
                    lines.append(f"+{line}")
            elif tag == "replace":
                for line in old_lines[i1:i2]:
                    lines.append(f"-{line}")
                for line in new_lines[j1:j2]:
                    lines.append(f"+{line}")

        hunks.append(
            {
                "old_start": old_start,
                "old_lines": old_count,
                "new_start": new_start,
                "new_lines": new_count,
                "lines": lines,
            }
        )

    return hunks


def apply_hunks(
    original_lines: List[str],
    hunks: List[Dict[str, object]],
) -> List[str]:
    raise NotImplementedError("apply_hunks must be implemented.")


def diff_stats(hunks_by_file: Dict[str, List[Dict[str, object]]]) -> Dict[str, Dict[str, int]]:
    raise NotImplementedError("diff_stats must be implemented.")
