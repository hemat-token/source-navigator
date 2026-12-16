"""Pipeline: snapshot, copy, parse, resolve, annotate, validate, report, install."""
import hashlib
import json
import logging
import os
import stat
from collections import defaultdict
from dataclasses import dataclass, field

from ..annotator.formatter import declaration_lines, reference_lines
from ..annotator.insertion import insert_navigation, strip_navigation
from ..annotator.validator import validate_annotation
from ..config import (MANIFEST, REPORT_FILES, TOOL_ID, AnalysisError, IntegrityError, UsageError)
from ..analyzer.symbols import LOCAL_KINDS
from ..parsers.base import ParseError
from ..parsers.registry import get_parser
from ..scanner.discovery import discover
from ..scanner.filesystem import copy_snapshot, take_snapshot
from ..scanner.ignore import AnalysisFilter
from ..utils.cache import ParseCache, default_dir, parser_fingerprint
from ..utils.hashing import sha256_file
from .report import write_reports
from .transaction import Transaction

log = logging.getLogger("source_navigator")


@dataclass
class Result:
    total_files: int = 0
    analyzed: list = field(default_factory=list)
    symbols: list = field(default_factory=list)
    relationships: list = field(default_factory=list)
    unresolved: list = field(default_factory=list)
    failures: dict = field(default_factory=dict)
    skipped: dict = field(default_factory=dict)
    annotated: list = field(default_factory=list)
    integrity: dict = field(default_factory=dict)
    backup: object = None
    cache: dict = field(default_factory=dict)


def read_text(path):
    with open(path, "rb") as handle:
        return handle.read().decode("utf-8")


def is_generated(directory):
    try:
        return json.loads(read_text(directory / MANIFEST))["tool"] == TOOL_ID
    except (OSError, ValueError, KeyError, TypeError):
        return False


def scan_source(config):
    snap = take_snapshot(config.source)
    present = [f for f in REPORT_FILES if f in snap.files or f in snap.links]
    if present:
        if not is_generated(config.source):
            raise UsageError(f"Source already contains files that would be overwritten: {', '.join(present)}")
        for name in present:                  # our own old reports are regenerated
            del snap.files[name]
    return snap


def analyze(root, snap, config, parser):
    cache = None
    if config.use_cache:
        cache = ParseCache(config.cache_dir or default_dir(), parser_fingerprint(parser),
                           writable=not config.dry_run)
    result = Result(total_files=len(snap.files), skipped=snap.skipped)
    paths = discover(snap, parser.extensions, AnalysisFilter(config.excludes, config.include_hidden))
    models = []
    log.info("Parsing %d %s file(s)...", len(paths), parser.name)
    for number, rel in enumerate(paths, 1):
        try:
            text = read_text(root / rel)
            clean = strip_navigation(text, parser)
            digest = sha256_file(root / rel) if clean == text else hashlib.sha256(clean.encode()).hexdigest()
            model = cache.get(rel, digest) if cache else None
            if model is None:
                model = parser.parse(rel, clean)
                if cache:
                    cache.put(rel, digest, model)
            models.append(model)
            result.analyzed.append(rel)
        except (ParseError, UnicodeDecodeError) as error:
            result.failures[rel] = str(error)
            log.warning("Cannot parse %s: %s", rel, error)
        if number % 500 == 0:
            log.info("  parsed %d/%d", number, len(paths))
    if not models:
        raise AnalysisError("No Kotlin file could be analyzed.")
    if cache and cache.usable:
        log.info("Cache: %d hit(s), %d miss(es)", cache.hits, cache.misses)
        result.cache = {"hits": cache.hits, "misses": cache.misses}
    log.info("Resolving references...")
    result.relationships, result.unresolved = parser.resolve(models)
    result.symbols = [s for m in models for s in m.symbols if s.kind not in LOCAL_KINDS and not s.local]
    reported = {s.id for s in result.symbols}
    result.relationships = sorted((r for r in result.relationships if r.target.id in reported),
                                  key=lambda r: (r.file, r.line, r.pos, r.target.id))
    result.symbols.sort(key=lambda s: (s.file, s.line, s.pos))
    return result


def plan_annotations(result):
    """file -> line of the clean source -> comment sections."""
    uses = defaultdict(list)
    for rel in result.relationships:
        uses[rel.target.id].append(rel)
    plan = defaultdict(lambda: defaultdict(list))
    possible = defaultdict(list)
    for item in result.unresolved:
        if item.status == "AMBIGUOUS":
            for candidate in item.candidates:
                possible[candidate].append(item)
    header = {}      # (file, line inside a declaration header) -> line above its annotations
    for symbol in result.symbols:
        for line in range(symbol.anchor_line, symbol.line + 1):
            header.setdefault((symbol.file, line), symbol.anchor_line)
        plan[symbol.file][symbol.anchor_line].append(
            declaration_lines(symbol, uses[symbol.id], possible[symbol.id]))
    for rel in result.relationships:
        if rel.relation == "IMPORT":
            continue
        sections = plan[rel.file][header.get((rel.file, rel.line), rel.line)]
        section = reference_lines(rel)
        if section not in sections:
            sections.append(section)
    return plan


def write_preserving_mode(path, data):
    mode = stat.S_IMODE(os.stat(path).st_mode)
    os.chmod(path, mode | stat.S_IWUSR)
    try:
        with open(path, "wb") as handle:
            handle.write(data)
    finally:
        os.chmod(path, mode)


def annotate(staging, result, parser):
    plan = plan_annotations(result)
    log.info("Annotating %d file(s)...", len(plan))
    for rel in sorted(plan):
        original = read_text(staging / rel)
        clean = strip_navigation(original, parser)
        annotated = insert_navigation(clean, plan[rel], parser)
        if not validate_annotation(original, annotated, parser):
            raise IntegrityError(f"Annotation of {rel} would change the code; aborted.")
        if annotated != original:
            write_preserving_mode(staging / rel, annotated.encode("utf-8"))
        result.annotated.append(rel)


def verify_copy(staging, snap, annotated):
    for rel, digest in snap.files.items():
        path = staging / rel
        if not path.is_file():
            raise IntegrityError(f"File missing from output: {rel}")
        if rel not in annotated and sha256_file(path) != digest:
            raise IntegrityError(f"Unexpected change in output file: {rel}")


def verify_source(config, snap):
    now = scan_source(config)
    if (now.files, now.links, now.dirs) != (snap.files, snap.links, snap.dirs):
        changed = sorted(k for k in set(now.files) | set(snap.files) if now.files.get(k) != snap.files.get(k))
        raise IntegrityError(f"Source changed while being processed: {', '.join(changed[:5]) or 'layout'}")


def run(config):
    parser = get_parser(config.language)
    log.info("Scanning source...")
    snap = scan_source(config)
    if config.dry_run:
        return analyze(config.source, snap, config, parser)
    if config.output.is_dir() and any(config.output.iterdir()) and not config.force \
            and not is_generated(config.output):
        raise UsageError(f"Output was not created by Source Navigator: {config.output}\n"
                         "Use --force to proceed; it will be renamed to a backup, not deleted.")
    with Transaction(config.output) as transaction:
        staging = transaction.staging
        root = config.source
        if not config.report_only:
            log.info("Copying %d file(s)...", len(snap.files))
            copy_snapshot(config.source, staging, snap)
            verify_copy(staging, snap, set())
            root = staging
        result = analyze(root, snap, config, parser)
        if config.annotate and not config.report_only:
            annotate(staging, result, parser)
        if not config.report_only:
            verify_copy(staging, snap, set(result.annotated))
        verify_source(config, snap)
        copied = 0 if config.report_only else len(snap.files)
        result.integrity = {
            "original_files": len(snap.files), "copied_files": copied,
            "annotated_files": len(result.annotated),
            "unchanged_files": copied - len(result.annotated) if copied else 0,
            "failed_files": len(result.failures), "status": "PASSED",
        }
        write_reports(staging, result, snap.files)
        transaction.commit()
        result.backup = transaction.backup
    return result
