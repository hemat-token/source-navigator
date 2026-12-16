import json
from collections import Counter

from .. import __version__
from ..config import MANIFEST, REPORT_JSON, REPORT_MD, TOOL_ID

SCHEMA_VERSION = 1
LIST_LIMIT = 200


def build_data(result):
    symbols = [{"id": s.id, "name": s.name, "qualified_name": s.qualified, "type": s.kind,
                "file": s.file, "line": s.line} for s in result.symbols]
    relationships = [{"file": r.file, "line": r.line, "target_id": r.target.id, "relation": r.relation,
                      "confidence": r.confidence} for r in result.relationships]
    unresolved = [{"file": u.file, "line": u.line, "name": u.name, "status": u.status,
                   "reason": u.reason, "candidate_ids": u.candidates}
                  for u in result.unresolved if u.status != "EXTERNAL"]
    external = Counter(u.name for u in result.unresolved if u.status == "EXTERNAL")
    used = {r.target.id for r in result.relationships if r.relation != "IMPORT"}
    relations = Counter(r.relation for r in result.relationships)
    calls = sum(relations[k] for k in ("CALL", "EXTENSION_CALL", "CONSTRUCTOR", "INFIX_CALL", "OPERATOR_CALL"))
    return {
        "schema_version": SCHEMA_VERSION,
        "tool": {"name": TOOL_ID, "version": __version__},
        "summary": {
            "languages": {"kotlin": len(result.analyzed)} if result.analyzed else {},
            "total_files": result.total_files,
            "analyzed_files": len(result.analyzed),
            "declarations": len(symbols),
            "calls": calls,
            "references": sum(relations.values()) - calls,
            "inheritance": relations["INHERITANCE"],
            "implementations": relations["IMPLEMENTATION"],
            "ambiguous": sum(u["status"] == "AMBIGUOUS" for u in unresolved),
            "not_found": sum(u["status"] == "NOT_FOUND" for u in unresolved),
            "external_names": sum(external.values()),
            "confidence": dict(Counter(r.confidence for r in result.relationships)),
            "relations": dict(sorted(relations.items())),
        },
        "symbols": symbols,
        "relationships": relationships,
        "unresolved": unresolved,
        "external_names": dict(sorted(external.items())),
        "unreferenced_symbol_ids": [s["id"] for s in symbols if s["id"] not in used],
        "parse_failures": result.failures,
        "annotated_files": result.annotated,
        "not_annotated_files": sorted(result.failures),
        "skipped_entries": result.skipped,
        "integrity": result.integrity,
    }


def to_markdown(data):
    summary = data["summary"]
    by_id = {s["id"]: s for s in data["symbols"]}
    out = ["# Source Navigation Report", "", "## Summary", ""]
    out += [f"- {key.replace('_', ' ').capitalize()}: {value}"
            for key, value in summary.items() if not isinstance(value, dict)]
    out += [f"- Languages: {', '.join(summary['languages']) or 'none'}", "", "## Confidence", ""]
    out += [f"- {k}: {v}" for k, v in summary["confidence"].items()] or ["- none"]
    out += ["", "## Relationships by type", ""]
    out += [f"- {k}: {v}" for k, v in summary["relations"].items()] or ["- none"]

    def section(title, rows):
        out.extend(["", f"## {title} ({len(rows)})", ""])
        out.extend(rows[:LIST_LIMIT] or ["None."])
        if len(rows) > LIST_LIMIT:
            out.append(f"- ... {len(rows) - LIST_LIMIT} more in {REPORT_JSON}")

    def where(item):
        return f"`{item['file']}:{item['line']}`"

    for title, relation in (("Inheritance", "INHERITANCE"), ("Implementations", "IMPLEMENTATION")):
        section(title, [f"- {where(r)} → `{by_id[r['target_id']]['qualified_name']}`"
                        for r in data["relationships"] if r["relation"] == relation])
    section("Symbols without resolved references",
            [f"- `{by_id[i]['qualified_name']}` ({by_id[i]['type']}) {where(by_id[i])}"
             for i in data["unreferenced_symbol_ids"]])
    for title, status in (("Ambiguous references", "AMBIGUOUS"), ("References not found", "NOT_FOUND")):
        section(title, [f"- {where(u)} `{u['name']}`: {u['reason']}"
                        for u in data["unresolved"] if u["status"] == status])
    section("External or unknown names (not in this project)",
            [f"- `{k}`: {v}" for k, v in data["external_names"].items()])
    section("Files that failed to parse (copied, not annotated)",
            [f"- `{k}`: {v}" for k, v in data["parse_failures"].items()])
    section("Annotated files", [f"- `{f}`" for f in data["annotated_files"]])
    section("Skipped entries (not copied)", [f"- `{k}`: {v}" for k, v in data["skipped_entries"].items()])
    out += ["", "## Source integrity", ""] + [f"- {k}: {v}" for k, v in data["integrity"].items()]
    return "\n".join(out) + "\n"


def write_reports(directory, result, original_hashes):
    data = build_data(result)
    manifest = {"schema_version": SCHEMA_VERSION, "tool": TOOL_ID, "version": __version__,
                "integrity": result.integrity, "annotated_files": result.annotated,
                "original_sha256": original_hashes}
    for name, content in ((REPORT_JSON, json.dumps(data, indent=2, ensure_ascii=False)),
                          (MANIFEST, json.dumps(manifest, indent=2, ensure_ascii=False)),
                          (REPORT_MD, to_markdown(data))):
        with open(directory / name, "x", encoding="utf-8", errors="backslashreplace") as handle:
            handle.write(content)
    return data
