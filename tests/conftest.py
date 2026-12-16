import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from source_navigator.cli import main                     # noqa: E402
from source_navigator.parsers.registry import get_parser  # noqa: E402


def write(root, files):
    for name, text in files.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode("utf-8") if isinstance(text, str) else text)
    return root


def tree(root):
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in root.rglob("*") if p.is_file()}


class Analysis:
    def __init__(self, files):
        self.parser = get_parser("kotlin")
        self.models = [self.parser.parse(name, text) for name, text in files.items()]
        self.relationships, self.unresolved = self.parser.resolve(self.models)

    def uses(self, name, relation=None):
        return [(r.file, r.line, r.relation) for r in self.relationships
                if r.target.name == name and (relation is None or r.relation == relation)]

    def targets(self, name):
        return [(r.target.file, r.target.line) for r in self.relationships
                if r.target.name == name and r.relation != "IMPORT"]

    def status(self, name):
        return [u.status for u in self.unresolved if u.name == name]


@pytest.fixture(autouse=True)
def isolated_cache(tmp_path_factory, monkeypatch):
    monkeypatch.setenv("XDG_CACHE_HOME", str(tmp_path_factory.mktemp("cache")))


@pytest.fixture
def analyze():
    return lambda files: Analysis({"A.kt": files} if isinstance(files, str) else files)


@pytest.fixture
def project(tmp_path):
    return write(tmp_path / "app", {
        "src/Main.kt": "fun greet() {}\n\nfun main() {\n    greet()\n}\n",
        "assets/logo.bin": b"\x00\x01\xff",
        "README.md": "greet()\n",
    })


@pytest.fixture
def cli():
    return lambda *args: main([str(a) for a in args])
