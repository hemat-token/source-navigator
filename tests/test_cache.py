import json
import os
import signal
import sys

import pytest

from source_navigator.utils.cache import ParseCache, default_dir
from conftest import write


def report(root):
    return json.loads((root / "SOURCE_NAVIGATION_REPORT.json").read_text(encoding="utf-8"))


def test_cache_hits_and_gives_identical_output(project, cli, tmp_path):
    assert cli(project, "--output", tmp_path / "o1", "--quiet") == 0
    assert any(default_dir().glob("*.pkl"))
    assert cli(project, "--output", tmp_path / "o2", "--quiet") == 0
    assert (tmp_path / "o1/src/Main.kt").read_bytes() == (tmp_path / "o2/src/Main.kt").read_bytes()
    assert report(tmp_path / "o1")["relationships"] == report(tmp_path / "o2")["relationships"]


def test_changed_file_is_a_cache_miss(project, cli, tmp_path):
    assert cli(project, "--output", tmp_path / "o1", "--quiet") == 0
    (project / "src/Main.kt").write_text("fun greet() {}\nfun other() {}\nfun main() { greet(); other() }\n")
    assert cli(project, "--output", tmp_path / "o2", "--quiet") == 0
    assert report(tmp_path / "o2")["summary"]["calls"] == 2


def test_cache_key_includes_parser_fingerprint(tmp_path):
    cache = ParseCache(tmp_path / "c", "v1")
    cache.put("a.kt", "h", {"x": 1})
    assert cache.get("a.kt", "h") == {"x": 1}
    assert ParseCache(tmp_path / "c", "v2").get("a.kt", "h") is None


def test_corrupt_entry_is_ignored_and_dry_run_writes_no_cache(project, cli, tmp_path):
    cache_dir = tmp_path / "c"
    assert cli(project, "--dry-run", "--cache-dir", cache_dir, "--quiet") == 0
    assert not list(cache_dir.glob("*.pkl")) if cache_dir.exists() else True
    assert cli(project, "--cache-dir", cache_dir, "--quiet") == 0
    for entry in cache_dir.glob("*.pkl"):
        entry.write_bytes(b"garbage")
    assert cli(project, "--cache-dir", cache_dir, "--quiet", "--output", tmp_path / "again") == 0


@pytest.mark.skipif(os.name == "nt", reason="POSIX permissions")
def test_group_readable_cache_directory_is_not_used(tmp_path):
    directory = tmp_path / "c"
    directory.mkdir(mode=0o755)
    os.chmod(directory, 0o755)
    assert not ParseCache(directory, "v", writable=False).usable


@pytest.mark.skipif(os.name == "nt", reason="POSIX signals")
def test_sigterm_cleans_up_and_keeps_output(project, cli, monkeypatch):
    assert cli(project, "--quiet") == 0
    from source_navigator.output import builder
    real = builder.annotate

    def terminate(*args):
        real(*args)
        os.kill(os.getpid(), signal.SIGTERM)

    monkeypatch.setattr(builder, "annotate", terminate)
    assert cli(project, "--quiet") == 1
    assert sorted(p.name for p in project.parent.iterdir()) == ["app", "app_annotated"]
