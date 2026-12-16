import os
import shutil
from dataclasses import dataclass, field
from pathlib import Path

from ..utils.hashing import sha256_file
from ..utils.paths import is_within


@dataclass
class Snapshot:
    files: dict = field(default_factory=dict)     # rel -> sha256
    dirs: list = field(default_factory=list)
    links: dict = field(default_factory=dict)     # rel -> link target (safe links only)
    skipped: dict = field(default_factory=dict)   # rel -> reason


def take_snapshot(root: Path) -> Snapshot:
    """Walk the tree without following symlinks and hash every regular file."""
    snap = Snapshot()

    def fail(error):
        raise error

    for current, dirs, files in os.walk(root, followlinks=False, onerror=fail):
        dirs.sort()
        for name in sorted(dirs) + sorted(files):
            path = Path(current) / name
            rel = path.relative_to(root).as_posix()
            if path.is_symlink():
                target = os.readlink(path)
                resolved = Path(os.path.realpath(path))
                if not os.path.isabs(target) and is_within(resolved, root):
                    snap.links[rel] = target
                else:
                    snap.skipped[rel] = "symlink is absolute or points outside the source"
            elif path.is_dir():
                snap.dirs.append(rel)
            elif path.is_file():
                snap.files[rel] = sha256_file(path)
            else:
                snap.skipped[rel] = "not a regular file"
    return snap


def copy_snapshot(source: Path, dest: Path, snap: Snapshot) -> None:
    for rel in snap.dirs:
        (dest / rel).mkdir(parents=True, exist_ok=True)
    for rel in snap.files:
        shutil.copy2(source / rel, dest / rel, follow_symlinks=False)
    for rel, target in snap.links.items():
        os.symlink(target, dest / rel)
