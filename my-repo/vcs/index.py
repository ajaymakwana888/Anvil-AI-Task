from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Set


@dataclass
class Index:
    entries: Dict[str, str]

    def __init__(self, entries: Optional[Dict[str, str]] = None) -> None:
        self.entries = dict(entries or {})

    def to_dict(self) -> Dict[str, str]:
        return dict(self.entries)

    @classmethod
    def from_dict(cls, data: Dict[str, str]) -> "Index":
        return cls(entries=dict(data))

    def save(self, path: Path) -> None:
        path.write_text(json.dumps(self.entries, indent=2))

    @classmethod
    def load(cls, path: Path) -> "Index":
        if not path.exists():
            return cls()
        return cls(entries=json.loads(path.read_text()))


def build_status(
    head_entries: Dict[str, str],
    index_entries: Dict[str, str],
    working_entries: Dict[str, str],
    ignored: Set[str],
) -> Dict[str, List[str]]:
    def not_ignored(paths: Set[str]) -> Set[str]:
        return {p for p in paths if p not in ignored}

    staged: List[str] = []
    unstaged: List[str] = []
    untracked: List[str] = []
    deleted: List[str] = []

    head_paths = not_ignored(set(head_entries))
    index_paths = not_ignored(set(index_entries))
    working_paths = not_ignored(set(working_entries))

    for path in sorted(head_paths | index_paths):
        head_hash = head_entries.get(path)
        index_hash = index_entries.get(path)
        if head_hash != index_hash:
            staged.append(path)

    for path in sorted(index_paths | working_paths):
        index_hash = index_entries.get(path)
        working_hash = working_entries.get(path)
        if index_hash != working_hash and path in index_paths and path in working_paths:
            unstaged.append(path)

    for path in sorted(working_paths):
        if path not in head_paths and path not in index_paths:
            untracked.append(path)

    for path in sorted(head_paths):
        if path in index_paths and path not in working_paths:
            deleted.append(path)

    return {
        "staged": staged,
        "unstaged": unstaged,
        "untracked": untracked,
        "deleted": deleted,
    }


def update_stage(
    index_entries: Dict[str, str],
    path: str,
    new_hash: Optional[str],
    mode: str,
) -> Dict[str, str]:
    raise NotImplementedError("update_stage must be implemented.")
