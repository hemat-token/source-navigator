import argparse
import os
import signal
import sys
from pathlib import Path

from . import __version__
from .config import EXIT_ERROR, EXIT_OK, EXIT_TRANSACTION, Config, NavigatorError
from .output.backup import next_backup_path
from .output.builder import run
from .utils import logging as logs
from .utils.paths import validate_paths


def build_parser():
    p = argparse.ArgumentParser(prog="source-navigator",
                                description="Add two-way navigation comments to a copy of a project.")
    p.add_argument("source", type=Path)
    p.add_argument("--output", type=Path, help="default: <source>_annotated")
    p.add_argument("--dry-run", action="store_true", help="analyze and show the plan; write nothing")
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--report-only", action="store_true", help="output contains only the reports")
    mode.add_argument("--no-annotations", action="store_true", help="copy project and reports, no comments")
    p.add_argument("--force", action="store_true",
                   help="allow replacing an output not made by this tool (it is still backed up)")
    p.add_argument("--language", default="kotlin", choices=["kotlin"])
    p.add_argument("--exclude", action="append", default=[], metavar="PATTERN",
                   help="do not analyze matching paths (they are still copied)")
    p.add_argument("--no-cache", action="store_true", help="do not read or write the parse cache")
    p.add_argument("--cache-dir", type=Path, help="default: ~/.cache/source-navigator")
    p.add_argument("--include-hidden", action="store_true", help="also analyze hidden files")
    noise = p.add_mutually_exclusive_group()
    noise.add_argument("--verbose", action="store_true")
    noise.add_argument("--quiet", action="store_true")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def plan_text(config):
    exists = os.path.lexists(config.output)
    mode = "Report only" if config.report_only else "Copy + Report" if not config.annotate \
        else "Annotate + Report"
    rows = [("Source", config.source), ("Output", config.output),
            ("Existing output", "YES" if exists else "NO"),
            ("Planned backup", next_backup_path(config.output) if exists else "-"),
            ("Analysis", config.language.capitalize()),
            ("Mode", mode + (" (dry run)" if config.dry_run else "")), ("Original source", "PROTECTED")]
    return "SOURCE NAVIGATOR\n\n" + "".join(f"{k}:\n  {v}\n\n" for k, v in rows)


def _terminate(signum, frame):
    raise KeyboardInterrupt


def main(argv=None):
    args = build_parser().parse_args(argv)       # exits 2 on bad arguments
    try:
        signal.signal(signal.SIGTERM, _terminate)    # clean up the temp directory on SIGTERM
    except (ValueError, OSError):
        pass
    log = logs.setup(args.verbose, args.quiet)
    try:
        output = args.output
        if output is None:
            resolved = args.source.resolve()
            output = resolved.with_name(resolved.name + "_annotated")
        source, output = validate_paths(args.source, output)
        config = Config(source, output, args.language, args.exclude, args.include_hidden,
                        not args.no_annotations, args.report_only, args.dry_run, args.force,
                        not args.no_cache, args.cache_dir)
        log.info(plan_text(config).rstrip())
        result = run(config)
        if not args.quiet:
            print(f"Declarations: {len(result.symbols)}  Relationships: {len(result.relationships)}  "
                  f"Parse failures: {len(result.failures)}")
            if config.dry_run:
                print("Dry run: nothing was written.")
            else:
                for key, value in result.integrity.items():
                    print(f"{key.replace('_', ' ').capitalize()}: {value}")
                print(f"Output: {output}")
                if result.backup:
                    print(f"Previous output kept at: {result.backup}")
        return EXIT_OK
    except NavigatorError as error:
        log.error("ERROR: %s", error)
        return error.exit_code
    except KeyboardInterrupt:
        log.error("Interrupted. The source and previous output were not modified.")
        return EXIT_ERROR
    except OSError as error:
        log.error("ERROR: file operation failed: %s", error)
        if args.verbose:
            raise
        return EXIT_TRANSACTION
    except Exception as error:
        if args.verbose:
            raise
        log.error("ERROR: unexpected %s: %s", type(error).__name__, error)
        return EXIT_ERROR


if __name__ == "__main__":
    sys.exit(main())
