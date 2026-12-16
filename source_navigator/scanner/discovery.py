from .filesystem import Snapshot
from .ignore import AnalysisFilter


def discover(snap: Snapshot, extensions, analysis_filter: AnalysisFilter) -> list:
    return sorted(
        rel for rel in snap.files
        if rel.endswith(tuple(extensions)) and not analysis_filter.is_excluded(rel)
    )
