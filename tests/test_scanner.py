import os
import sys

import pytest

from source_navigator.scanner.discovery import discover
from source_navigator.scanner.filesystem import take_snapshot
from source_navigator.scanner.ignore import AnalysisFilter
from conftest import write


def test_discovery_and_excludes(tmp_path):
    root = write(tmp_path, {"a.kt": "", "build/b.kt": "", ".h/c.kt": "", "gen/d.kt": "", "e.txt": ""})
    snap = take_snapshot(root)
    assert discover(snap, (".kt",), AnalysisFilter(["gen"])) == ["a.kt"]
    assert len(snap.files) == 5


@pytest.mark.skipif(sys.platform == "win32", reason="symlinks need privileges on Windows")
def test_symlinks_escaping_the_source_are_skipped(tmp_path):
    root = write(tmp_path / "p", {"a.kt": ""})
    (tmp_path / "secret").write_text("x")
    os.symlink("../secret", root / "out")
    os.symlink("a.kt", root / "in")
    snap = take_snapshot(root)
    assert list(snap.links) == ["in"] and list(snap.skipped) == ["out"]


def test_large_file(analyze):
    body = "".join(f"fun f{i}() = {i}\n" for i in range(3000))
    result = analyze(body + "fun main() {\n" + "".join(f"    f{i}()\n" for i in range(3000)) + "}\n")
    assert len(result.relationships) == 3000


def test_thousands_of_files(tmp_path, cli):
    files = {f"f{i}.kt": f"fun g{i}() {{ g{(i + 1) % 2000}() }}\n" for i in range(2000)}
    write(tmp_path / "big", files)
    assert cli(tmp_path / "big", "--quiet") == 0
