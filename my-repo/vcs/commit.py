from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha1
from typing import Dict, List, Optional, Tuple


@dataclass(frozen=True)
class Commit:
    id: str
    message: str
    timestamp: str
    parent: Optional[str]
    files: Dict[str, str]

    @staticmethod
    def compute_id(message: str, timestamp: str, parent: Optional[str], files: Dict[str, str]) -> str:
        payload = f"{message}\n{timestamp}\n{parent or ''}\n{sorted(files.items())}"
        return sha1(payload.encode()).hexdigest()

    @classmethod
    def create(
        cls,
        message: str,
        timestamp: str,
        parent: Optional[str],
        files: Dict[str, str],
    ) -> "Commit":
        commit_id = cls.compute_id(message, timestamp, parent, files)
        return cls(id=commit_id, message=message, timestamp=timestamp, parent=parent, files=dict(files))

    def to_dict(self) -> Dict[str, object]:
        return {
            "id": self.id,
            "message": self.message,
            "timestamp": self.timestamp,
            "parent": self.parent,
            "files": self.files,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, object]) -> "Commit":
        return cls(
            id=str(data["id"]),
            message=str(data["message"]),
            timestamp=str(data["timestamp"]),
            parent=data.get("parent") if data.get("parent") else None,
            files=dict(data.get("files", {})),
        )


def parse_commit_message(message: str) -> Dict[str, object]:
    lines = message.splitlines()
    filtered = [line for line in lines if not line.startswith("#")]

    title = ""
    title_index: Optional[int] = None
    for i, line in enumerate(filtered):
        if line.strip():
            title = line
            title_index = i
            break

    if title_index is None:
        return {"title": "", "body": "", "trailers": []}

    remaining = filtered[title_index + 1 :]

    def is_trailer_line(line: str) -> bool:
        if ":" not in line:
            return False
        key, value = line.split(":", 1)
        return bool(key.strip()) and bool(value.strip())

    trailers: List[Tuple[str, str]] = []
    body_lines = remaining

    idx = len(remaining)
    while idx > 0 and is_trailer_line(remaining[idx - 1]):
        idx -= 1
    if idx < len(remaining) and idx > 0 and remaining[idx - 1] == "":
        trailer_lines = remaining[idx:]
        body_lines = remaining[: idx - 1]
        for line in trailer_lines:
            key, value = line.split(":", 1)
            trailers.append((key.strip(), value.strip()))

    while body_lines and body_lines[0] == "":
        body_lines = body_lines[1:]

    body = "\n".join(body_lines).rstrip("\n")
    return {"title": title, "body": body, "trailers": trailers}


def format_log(
    entries: List[Dict[str, str]],
    width: int = 72,
    indent: int = 4,
) -> str:
    raise NotImplementedError("format_log must be implemented.")
