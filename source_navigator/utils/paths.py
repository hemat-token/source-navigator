import os
from pathlib import Path

from ..config import UsageError


def is_within(child: Path, parent: Path) -> bool:
    """True if child is parent or lies inside it (compares inodes, so it also
    catches case-insensitive filesystems and symlinked ancestors)."""
    for candidate in (child, *child.parents):
        if candidate == parent:
            return True
        try:
            if os.path.samefile(candidate, parent):
                return True
        except OSError:
            continue
    return False


def validate_paths(source: Path, output: Path):
    """Resolve both paths and refuse any layout that could touch the source."""
    if not source.is_dir():
        raise UsageError(f"Source is not a directory: {source}")
    source = source.resolve()
    if output.is_symlink():
        raise UsageError(f"Output must not be a symlink: {output}")
    output = output.resolve()
    if output.exists() and not output.is_dir():
        raise UsageError(f"Output exists and is not a directory: {output}")
    if output.parent == output or not output.name:
        raise UsageError(f"Output path is not usable: {output}")
    if is_within(output, source):
        raise UsageError("Output must not be the source or be inside the source.")
    if is_within(source, output):
        raise UsageError("Source must not be inside the output.")
    return source, output
