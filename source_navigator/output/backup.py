import os
from pathlib import Path


def next_backup_path(target: Path) -> Path:
    """target-bak, then target-bak-2, -bak-3 ... Never reuses an existing name."""
    candidate = target.with_name(f"{target.name}-bak")
    number = 2
    while os.path.lexists(candidate):
        candidate = target.with_name(f"{target.name}-bak-{number}")
        number += 1
    return candidate
