from dataclasses import dataclass, field
from pathlib import Path

REPORT_MD = "SOURCE_NAVIGATION_REPORT.md"
REPORT_JSON = "SOURCE_NAVIGATION_REPORT.json"
MANIFEST = "SOURCE_NAVIGATION_MANIFEST.json"
REPORT_FILES = (REPORT_MD, REPORT_JSON, MANIFEST)
TOOL_ID = "source-navigator"

# Copied to the output, but never analyzed.
DEFAULT_ANALYSIS_EXCLUDES = ("build", "out", "node_modules", "__pycache__")

EXIT_OK, EXIT_ERROR, EXIT_USAGE, EXIT_ANALYSIS, EXIT_INTEGRITY, EXIT_TRANSACTION = range(6)


class NavigatorError(Exception):
    exit_code = EXIT_ERROR


class UsageError(NavigatorError):
    exit_code = EXIT_USAGE


class AnalysisError(NavigatorError):
    exit_code = EXIT_ANALYSIS


class IntegrityError(NavigatorError):
    exit_code = EXIT_INTEGRITY


class TransactionError(NavigatorError):
    exit_code = EXIT_TRANSACTION


@dataclass
class Config:
    source: Path
    output: Path
    language: str = "kotlin"
    excludes: list = field(default_factory=list)
    include_hidden: bool = False
    annotate: bool = True
    report_only: bool = False
    dry_run: bool = False
    force: bool = False
    use_cache: bool = True
    cache_dir: Path = None
