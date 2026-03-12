from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "my-repo"))

from vcs.commit import Commit
from vcs.repository import Repository


def setup_repo(tmp_path: Path):
    repo_root = tmp_path / "repo"
    repo_root.mkdir()
    repo = Repository(repo_root)
    repo.ensure()

    commit1 = Commit.create("first", "2025-01-01T00:00:00Z", None, {})
    commit2 = Commit.create("second", "2025-01-02T00:00:00Z", commit1.id, {})
    repo.store_commit(commit1)
    repo.store_commit(commit2)

    repo.write_ref("heads/main", commit2.id)
    repo.write_ref("heads/feature", commit1.id)
    repo.write_head("refs/heads/main")
    return repo, commit1, commit2


def test_resolve_head(tmp_path: Path):
    repo, _, commit2 = setup_repo(tmp_path)
    assert repo.resolve_ref("HEAD") == commit2.id


def test_resolve_head_parent(tmp_path: Path):
    repo, commit1, _ = setup_repo(tmp_path)
    assert repo.resolve_ref("HEAD~1") == commit1.id


def test_resolve_branch_name(tmp_path: Path):
    repo, commit1, _ = setup_repo(tmp_path)
    assert repo.resolve_ref("feature") == commit1.id


def test_resolve_full_commit_id(tmp_path: Path):
    repo, commit1, _ = setup_repo(tmp_path)
    assert repo.resolve_ref(commit1.id) == commit1.id


def test_resolve_unique_prefix(tmp_path: Path):
    repo, commit1, _ = setup_repo(tmp_path)
    (repo.commits_dir / "abcdef123.json").write_text("{}")
    assert repo.resolve_ref("abcdef") == "abcdef123"
    assert repo.resolve_ref(commit1.id[:7]) == commit1.id


def test_resolve_ambiguous_prefix(tmp_path: Path):
    repo, _, _ = setup_repo(tmp_path)
    (repo.commits_dir / "abc1111.json").write_text("{}")
    (repo.commits_dir / "abc2222.json").write_text("{}")
    assert repo.resolve_ref("abc") is None
