import logging
import sys


def setup(verbose: bool = False, quiet: bool = False) -> logging.Logger:
    log = logging.getLogger("source_navigator")
    log.handlers.clear()
    handler = logging.StreamHandler(sys.stderr)
    handler.setFormatter(logging.Formatter("%(message)s"))
    log.addHandler(handler)
    log.setLevel(logging.DEBUG if verbose else logging.ERROR if quiet else logging.INFO)
    return log
