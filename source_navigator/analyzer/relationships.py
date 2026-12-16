from dataclasses import dataclass, field

from .symbols import TYPE_KINDS


@dataclass(eq=False)
class Relationship:
    file: str
    line: int
    pos: int
    target: object
    relation: str
    confidence: str


@dataclass(eq=False)
class Unresolved:
    file: str
    line: int
    name: str
    status: str            # AMBIGUOUS, NOT_FOUND, EXTERNAL
    reason: str = ""
    candidates: list = field(default_factory=list)


def relation_for(ref, target):
    kind = target.kind
    if ref.relation in ("SUPERTYPE", "SUPERTYPE_CALL"):
        return "IMPLEMENTATION" if kind.endswith("INTERFACE") else "INHERITANCE"
    if ref.relation in ("TYPE_REFERENCE", "ANNOTATION", "FUNCTION_REFERENCE", "DELEGATION"):
        return {"ANNOTATION": "ANNOTATION_USAGE"}.get(ref.relation, ref.relation)
    if ref.relation == "CALL":
        if kind == "CONSTRUCTOR" or kind in TYPE_KINDS:
            return "CONSTRUCTOR"
        return "EXTENSION_CALL" if kind == "EXTENSION_FUNCTION" else "CALL"
    if kind == "ENUM_ENTRY":
        return "ENUM_REFERENCE"
    if kind == "EXTENSION_PROPERTY":
        return "EXTENSION_PROPERTY_" + ("WRITE" if ref.relation == "PROPERTY_WRITE" else "READ")
    if kind in ("PROPERTY", "CONSTANT"):
        return "PROPERTY_WRITE" if ref.relation == "PROPERTY_WRITE" else "PROPERTY_READ"
    if kind in ("OBJECT", "COMPANION_OBJECT"):
        return "OBJECT_ACCESS"
    if kind in TYPE_KINDS:
        return "CLASS_REFERENCE"
    return "REFERENCE"
