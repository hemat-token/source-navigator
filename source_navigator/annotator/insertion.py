"""Whole comment lines are inserted and removed; no existing byte is ever edited."""
from .formatter import BEGIN, END, block


def strip_navigation(text, parser):
    """Remove blocks created earlier. Marker text inside strings is left alone."""
    if BEGIN not in text:
        return text
    lines = text.split("\n")
    comments = {}
    for token in parser.lex(text):
        if token.kind == "comment" and token.line == token.end_line \
                and not lines[token.line - 1][:token.col - 1].strip("\ufeff \t"):
            comments[token.line] = token.text.rstrip("\r")
    prefix = parser.line_comment
    drop, start = set(), None
    for number in range(1, len(lines) + 1):
        comment = comments.get(number)
        if comment == f"{prefix} {BEGIN}":
            start = number
        elif comment is None:
            start = None
        elif comment == f"{prefix} {END}" and start is not None:
            drop.update(range(start, number + 1))
            start = None
    bom = "\ufeff" if text.startswith("\ufeff") else ""
    result = "\n".join(line for n, line in enumerate(lines, 1) if n not in drop)
    return bom + result.lstrip("\ufeff")


def safe_line(line, tokens):
    """Move an insertion point above multi-line strings/comments and above KDoc."""
    changed = True
    while changed:
        changed = False
        for token in tokens:
            if token.line < line <= token.end_line and token.kind in ("string", "comment"):
                line, changed = token.line, True
            elif token.kind == "comment" and token.text.startswith("/**") and token.end_line == line - 1:
                line, changed = token.line, True
    return line


def insert_navigation(text, sections_by_line, parser):
    bom = "\ufeff" if text.startswith("\ufeff") else ""
    text = text[len(bom):]
    tokens = [t for t in parser.lex(text) if t.kind == "comment" or t.end_line > t.line]
    placed = {}
    for line, sections in sorted(sections_by_line.items()):
        target = safe_line(line, tokens)
        if target == 1 and text.startswith("#!"):
            target = 2
        placed.setdefault(target, []).extend(sections)
    lines = text.split("\n")
    newline_suffix = "\r" if "\r\n" in text else ""
    output = []
    for number, line in enumerate(lines, 1):
        if number in placed:
            indent = line[:len(line) - len(line.lstrip(" \t"))]
            output += [row + newline_suffix for row in block(placed[number], parser.line_comment, indent)]
        output.append(line)
    return bom + "\n".join(output)
