from dataclasses import dataclass, field

TYPE_KINDS = ("CLASS", "ABSTRACT_CLASS", "DATA_CLASS", "SEALED_CLASS", "VALUE_CLASS", "ENUM_CLASS",
              "ANNOTATION_CLASS", "INTERFACE", "SEALED_INTERFACE", "OBJECT", "COMPANION_OBJECT", "TYPEALIAS")
CALLABLE_KINDS = ("FUNCTION", "EXTENSION_FUNCTION", "CONSTRUCTOR")
LOCAL_KINDS = ("PARAMETER", "LOCAL")


@dataclass(eq=False)
class Param:
    name: str
    type: str = None
    lambda_types: list = None     # parameter types of a function-typed parameter
    has_default: bool = False
    vararg: bool = False


@dataclass(eq=False)
class Symbol:
    name: str
    kind: str
    file: str
    line: int
    pos: int
    anchor_line: int
    scope: object
    modifiers: frozenset = frozenset()
    body: object = None                 # Scope opened by a class
    params: list = field(default_factory=list)
    type: str = None                    # declared property type or return type
    init: list = None                   # receiver chain used to infer a property type
    receiver: str = None                # extension receiver
    type_args: list = field(default_factory=list)      # 'User' in List<User>
    type_params: list = field(default_factory=list)    # declared <T, ...> in order
    context: tuple = None               # (receiver chain, function name) of a lambda parameter
    supertypes: list = field(default_factory=list)
    local: bool = False
    package: str = ""
    id: str = ""

    @property
    def qualified(self):
        parts = [self.name]
        scope = self.scope
        while scope and scope.kind != "file":
            if scope.owner is not None:
                parts.append(scope.owner.name)
            scope = scope.parent
        return ".".join(([self.package] if self.package else []) + parts[::-1])


@dataclass(eq=False)
class Reference:
    file: str
    line: int
    pos: int
    name: str
    relation: str
    scope: object
    chain: list = None          # receiver segments [(name, is_call)], [None] if unknown
    args: list = None           # [(argument name, type hint)]


@dataclass(eq=False)
class Import:
    path: str
    alias: str
    star: bool
    line: int


@dataclass(eq=False)
class FileModel:
    path: str
    package: str = ""
    imports: list = field(default_factory=list)
    casts: list = field(default_factory=list)      # (scope, variable, type name) from 'x is T' / 'x as T'
    symbols: list = field(default_factory=list)
    refs: list = field(default_factory=list)
    scope: object = None
