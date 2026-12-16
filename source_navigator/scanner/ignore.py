import fnmatch

from ..config import DEFAULT_ANALYSIS_EXCLUDES


class AnalysisFilter:
    """Decides which files are analyzed. It never affects what is copied."""

    def __init__(self, patterns=(), include_hidden=False):
        self.patterns = list(patterns)
        self.include_hidden = include_hidden

    def is_excluded(self, rel: str) -> bool:
        parts = rel.split("/")
        if any(p in DEFAULT_ANALYSIS_EXCLUDES for p in parts[:-1]):
            return True
        if not self.include_hidden and any(p.startswith(".") for p in parts):
            return True
        for pattern in self.patterns:
            pattern = pattern.rstrip("/")
            if fnmatch.fnmatch(rel, pattern) or any(fnmatch.fnmatch(p, pattern) for p in parts):
                return True
            if rel.startswith(pattern + "/"):
                return True
        return False
