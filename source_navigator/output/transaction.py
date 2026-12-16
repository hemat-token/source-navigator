import logging
import os
import shutil
import tempfile
from pathlib import Path

from ..config import TransactionError
from .backup import next_backup_path

log = logging.getLogger("source_navigator")


class Transaction:
    """Build into a sibling temp directory, then swap it in with renames.

    The previous output is renamed to a backup and is never deleted. The only
    thing ever removed is the temp directory that this object created.
    """

    def __init__(self, target: Path):
        self.target = target
        self.staging = None
        self.backup = None
        self.committed = False

    def __enter__(self):
        self.target.parent.mkdir(parents=True, exist_ok=True)
        self.staging = Path(tempfile.mkdtemp(prefix=f".{self.target.name}.tmp-", dir=self.target.parent))
        os.chmod(self.staging, 0o755)
        return self

    def commit(self):
        had_target = os.path.lexists(self.target)
        backup = next_backup_path(self.target) if had_target else None
        try:
            if backup:
                os.rename(self.target, backup)
            if os.path.lexists(self.target):
                raise OSError("target appeared during installation")
            os.rename(self.staging, self.target)
        except BaseException as error:
            self._rollback(backup)
            if isinstance(error, KeyboardInterrupt):
                raise
            raise TransactionError(f"Could not install output: {error}") from error
        self.backup = backup
        self.committed = True

    def _rollback(self, backup):
        if not backup or not os.path.lexists(backup):
            return
        if os.path.lexists(self.target):
            raise TransactionError(f"Rollback blocked; the previous output is preserved at {backup}")
        try:
            os.rename(backup, self.target)
        except OSError as error:
            raise TransactionError(f"Rollback failed; the previous output is preserved at {backup}: {error}")

    def __exit__(self, *exc):
        if not self.committed and self.staging and self.staging.exists():
            try:
                shutil.rmtree(self.staging)
            except OSError as error:
                log.warning("Temporary directory left behind: %s (%s)", self.staging, error)
        return False
