from ..analyzer.confidence import lowest

BEGIN = "SOURCE NAVIGATION [sn]"
END = "END SOURCE NAVIGATION [sn]"
MAX_USES = 40


def _clean(text):
    return " ".join(str(text).split())


def declaration_lines(symbol, uses, possible=()):
    lines = [f"ID: {symbol.id}", f"TYPE: {symbol.kind}", f"NAME: {_clean(symbol.name)}"]
    if not uses:
        return lines + ["REFERENCED BY: (no resolved references)"] + _possible(possible)
    lines.append("REFERENCED BY:")
    lines += [f"  - {_clean(u.file)}:{u.line} [{u.relation}]" for u in uses[:MAX_USES]]
    if len(uses) > MAX_USES:
        lines.append(f"  - ... and {len(uses) - MAX_USES} more (see report)")
    return lines + [f"CONFIDENCE: {lowest(*(u.confidence for u in uses))}"] + _possible(possible)


def _possible(items):
    if not items:
        return []
    lines = ["POSSIBLY REFERENCED BY (ambiguous, not confirmed):"]
    lines += [f"  - {_clean(u.file)}:{u.line}" for u in items[:MAX_USES]]
    if len(items) > MAX_USES:
        lines.append(f"  - ... and {len(items) - MAX_USES} more (see report)")
    return lines


def reference_lines(rel):
    target = rel.target
    return [f"TARGET: {_clean(target.file)}:{target.line}", f"SYMBOL: {_clean(target.name)}",
            f"TYPE: {target.kind}", f"RELATION: {rel.relation}", f"CONFIDENCE: {rel.confidence}"]


def block(sections, prefix, indent):
    lines = [f"{prefix} {BEGIN}"]
    for number, section in enumerate(sections):
        if number:
            lines.append(f"{prefix} ---")
        lines += [f"{prefix} {line}" for line in section]
    lines.append(f"{prefix} {END}")
    return [indent + line for line in lines]
