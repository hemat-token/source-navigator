"""Parse cache. Entries are keyed by file content hash, parser source hash and language.

A hit is only used if every part of the key matches, and the cache directory must be
owned by the current user with no group/other access (pickle is never loaded from a
directory others can write to)."""
import hashlib
import logging
import os
import pickle
import sys
from pathlib import Path

log = logging.getLogger("source_navigator")
FORMAT = "1"


def default_dir() -> Path:
    base = os.environ.get("XDG_CACHE_HOME") or (Path.home() / ".cache")
    return Path(base) / "source-navigator"


def parser_fingerprint(parser) -> str:
    """Hash of the code that produces a model, so any parser change invalidates the cache."""
    digest = hashlib.sha256(FORMAT.encode())
    package = Path(__file__).resolve().parents[1]
    for sub in ("parsers", "analyzer"):
        for path in sorted((package / sub).rglob("*.py")):
            digest.update(path.name.encode() + path.read_bytes())
    digest.update(parser.name.encode() + sys.version.split()[0].encode())
    return digest.hexdigest()[:16]


class ParseCache:
    def __init__(self, directory: Path, fingerprint: str, writable=True):
        self.dir, self.fingerprint, self.writable = Path(directory), fingerprint, writable
        self.hits = self.misses = 0
        self.usable = False
        if writable:
            try:
                self.dir.mkdir(parents=True, exist_ok=True, mode=0o700)
            except OSError:
                return
        try:
            info = self.dir.stat()
            self.usable = (info.st_mode & 0o077 == 0) and (not hasattr(os, "getuid") or info.st_uid == os.getuid()) \
                if os.name != "nt" else self.dir.is_dir()
        except OSError:
            pass

    def _path(self, rel: str, digest: str) -> Path:
        name = hashlib.sha256(f"{self.fingerprint}|{rel}|{digest}".encode()).hexdigest()
        return self.dir / f"{name}.pkl"

    def get(self, rel, digest):
        if not self.usable:
            return None
        try:
            with open(self._path(rel, digest), "rb") as handle:
                model = pickle.load(handle)
            self.hits += 1
            return model
        except Exception:
            self.misses += 1
            return None

    def put(self, rel, digest, model):
        if not (self.usable and self.writable):
            return
        path = self._path(rel, digest)
        temp = path.with_suffix(f".{os.getpid()}.tmp")
        try:
            limit = sys.getrecursionlimit()
            sys.setrecursionlimit(max(limit, 20000))
            with open(temp, "wb") as handle:
                pickle.dump(model, handle, protocol=pickle.HIGHEST_PROTOCOL)
            os.replace(temp, path)
        except Exception as error:               # a cache failure must never fail the run
            log.debug("cache write skipped for %s: %s", rel, error)
            try:
                temp.unlink()
            except OSError:
                pass
        finally:
            sys.setrecursionlimit(limit)
