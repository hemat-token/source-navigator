from .insertion import strip_navigation


def code_tokens(text, parser):
    return [(t.kind, t.text) for t in parser.lex(text) if t.kind != "comment"]


def validate_annotation(original, annotated, parser):
    """Removing our blocks must give the original back, and the code must be unchanged."""
    return (strip_navigation(annotated, parser) == strip_navigation(original, parser)
            and code_tokens(annotated, parser) == code_tokens(original, parser))
