from __future__ import annotations

import json
from dataclasses import dataclass
from hashlib import sha1
from pathlib import Path
from typing import Dict, Iterable, List, Optional

from .commit import Commit


@dataclass(frozen=True)
class RefResolution:
    ref: str
    commit_id: Optional[str]


class Repository:
    def __init__(self, root: Path | str) -> None:
        self.root = Path(root)

    @property
    def vcs_dir(self) -> Path:
        return self.root / ".vcs"

    @property
    def commits_dir(self) -> Path:
        return self.vcs_dir / "commits"

    @property
    def refs_dir(self) -> Path:
        return self.vcs_dir / "refs"

    @property
    def head_path(self) -> Path:
        return self.vcs_dir / "HEAD"

    @property
    def index_path(self) -> Path:
        return self.vcs_dir / "index.json"

    def ensure(self) -> None:
        self.commits_dir.mkdir(parents=True, exist_ok=True)
        self.refs_dir.mkdir(parents=True, exist_ok=True)
        (self.refs_dir / "heads").mkdir(parents=True, exist_ok=True)
        (self.refs_dir / "tags").mkdir(parents=True, exist_ok=True)
        if not self.head_path.exists():
            self.head_path.write_text("refs/heads/main")

    def write_head(self, value: str) -> None:
        self.head_path.write_text(value.strip())

    def read_head(self) -> Optional[str]:
        if not self.head_path.exists():
            return None
        return self.head_path.read_text().strip() or None

    def read_ref(self, name: str) -> Optional[str]:
        ref_path = self.refs_dir / name
        if not ref_path.exists():
            return None
        return ref_path.read_text().strip() or None

    def write_ref(self, name: str, commit_id: str) -> None:
        ref_path = self.refs_dir / name
        ref_path.parent.mkdir(parents=True, exist_ok=True)
        ref_path.write_text(commit_id)

    def store_commit(self, commit: Commit) -> None:
        self.commits_dir.mkdir(parents=True, exist_ok=True)
        path = self.commits_dir / f"{commit.id}.json"
        path.write_text(json.dumps(commit.to_dict(), indent=2))

    def load_commit(self, commit_id: str) -> Commit:
        path = self.commits_dir / f"{commit_id}.json"
        data = json.loads(path.read_text())
        return Commit.from_dict(data)

    def list_commits(self) -> List[str]:
        if not self.commits_dir.exists():
            return []
        return sorted(p.stem for p in self.commits_dir.glob("*.json"))

    def resolve_ref(self, ref: str) -> Optional[str]:
        if not ref:
            return None

        if ref == "HEAD":
            head_value = self.read_head()
            if not head_value:
                return None
            if head_value.startswith("refs/"):
                head_value = head_value[len("refs/") :]
            return self.resolve_ref(head_value)

        if ref.startswith("HEAD~"):
            suffix = ref[len("HEAD~") :]
            if not suffix:
                return None
            try:
                steps = int(suffix)
            except ValueError:
                return None
            current = self.resolve_ref("HEAD")
            if current is None:
                return None
            for _ in range(steps):
                commit_path = self.commits_dir / f"{current}.json"
                if not commit_path.exists():
                    return None
                parent = self.load_commit(current).parent
                if parent is None:
                    return None
                current = parent
            return current

        if ref.startswith("refs/"):
            return self.read_ref(ref[len("refs/") :])

        direct_ref = self.read_ref(ref)
        if direct_ref:
            return direct_ref

        branch_target = self.read_ref(f"heads/{ref}")
        if branch_target:
            return branch_target

        if (self.commits_dir / f"{ref}.json").exists():
            return ref

        matches = [cid for cid in self.list_commits() if cid.startswith(ref)]
        if len(matches) == 1:
            return matches[0]
        return None

    def select_commit_range(self, spec: str, parents: Dict[str, Optional[str]]) -> List[str]:
        raise NotImplementedError("select_commit_range must be implemented.")


def hash_bytes(data: bytes) -> str:
    return sha1(data).hexdigest()
