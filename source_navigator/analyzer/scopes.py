from dataclasses import dataclass, field

ORDERED_KINDS = ("function", "lambda", "block")   # declarations visible only after their position


@dataclass(eq=False)
class Scope:
    kind: str                     # file, class, function, lambda, block
    parent: "Scope" = None
    owner: object = None          # class Symbol for class scopes, function Symbol otherwise
    receiver: str = None          # extension receiver type
    names: dict = field(default_factory=dict)
    type_params: set = field(default_factory=set)
    fn: str = None                # name of the call that received this lambda
    context: tuple = None         # lambda whose 'this' is the call's receiver

    def declare(self, symbol):
        self.names.setdefault(symbol.name, []).append(symbol)

    def chain(self):
        scope = self
        while scope:
            yield scope
            scope = scope.parent

    def is_type_param(self, name):
        return any(name in s.type_params for s in self.chain())
