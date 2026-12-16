"""Types that are not written down: lambda parameters, generics, common stdlib calls.

A "type" is (name, project type symbols, type argument names)."""
from .symbols import Reference

SEQUENCES = ("List", "MutableList", "Set", "MutableSet", "Collection", "Iterable", "Sequence",
             "Array", "ArrayList", "Flow")
FACTORIES = {"listOf": "List", "mutableListOf": "MutableList", "setOf": "Set", "mutableSetOf": "MutableSet",
             "sequenceOf": "Sequence", "arrayOf": "Array", "arrayListOf": "ArrayList", "emptyList": "List"}
ELEMENT_LAMBDAS = frozenset(
    "forEach map mapNotNull flatMap filter filterNot first firstOrNull last lastOrNull single "
    "singleOrNull find any all none count sumOf sortedBy sortedByDescending associateBy associateWith "
    "groupBy maxByOrNull minByOrNull onEach distinctBy partition takeWhile dropWhile indexOfFirst".split())
ELEMENT_RESULTS = frozenset("first firstOrNull last lastOrNull single singleOrNull find get getOrNull "
                            "maxByOrNull minByOrNull random".split())
SAME_RESULTS = frozenset("filter filterNot sortedBy sortedByDescending sorted reversed take drop "
                         "distinct distinctBy toList toMutableList asSequence onEach".split())
SCOPE_FUNCTIONS = ("let", "also", "use", "takeIf", "takeUnless")
RETURNS_RECEIVER = ("apply", "also", "takeIf", "takeUnless", "onEach")
CONVERSIONS = {"toLong": "Long", "toInt": "Int", "toShort": "Short", "toByte": "Byte", "toDouble": "Double",
               "toFloat": "Float", "toString": "String", "toChar": "Char", "toBoolean": "Boolean",
               "toUByte": "UByte", "toUInt": "UInt", "toULong": "ULong", "toUShort": "UShort"}
EXTERNAL = "<external>"
NONE = (None, [], [])


class InferenceMixin:
    def probe(self, symbol, chain):
        return Reference(symbol.file, symbol.line, symbol.pos, "", "READ", symbol.scope)

    def expand_alias(self, kind):
        name, symbols, arguments = kind
        if len(symbols) == 1 and symbols[0].kind == "TYPEALIAS" and symbols[0].type:
            alias = symbols[0]
            found = self.lookup_type(alias.type, alias.scope, alias.file)[0]
            return alias.type, found, alias.type_args
        return kind

    def named_type(self, name, scope, file, arguments=()):
        if not name:
            return NONE
        return self.expand_alias((name, self.lookup_type(name, scope, file)[0], list(arguments)))

    def element_of(self, kind, scope, file):
        name, _, arguments = kind
        if name in SEQUENCES and len(arguments) == 1:
            return self.named_type(arguments[0], scope, file)
        return NONE

    def stdlib_member(self, kind, name, ref):
        """Result of a standard-library call on 'kind' (project members are checked first)."""
        if name in RETURNS_RECEIVER:
            return kind
        if name in CONVERSIONS and kind[0]:
            return CONVERSIONS[name], [], []
        if kind[0] in SEQUENCES:
            if name in ELEMENT_RESULTS:
                return self.element_of(kind, ref.scope, ref.file)
            if name in SAME_RESULTS:
                return kind
        return NONE

    def factory(self, name, ref, after):
        """listOf(User(...)) or listOf<User>()."""
        explicit = [r for r in self.models[ref.file].refs
                    if r.line == ref.line and r.relation == "TYPE_REFERENCE" and r.pos > after]
        arguments = [explicit[0].name] if explicit else []
        if not arguments:
            for call in self.models[ref.file].refs:
                if call.name == name and call.line == ref.line and call.args:
                    types = {self.argument_type(hint, call) for _, hint in call.args}
                    if len(types) == 1 and None not in types:
                        arguments = [types.pop()]
                    break
        return FACTORIES[name], [], arguments

    def substitute(self, member, owner_kind, result, ref):
        """Replace a class type parameter (T) by the receiver's type argument."""
        owner = member.scope.owner
        if owner is None or not member.type or len(owner_kind[1]) != 1 or owner_kind[1][0] is not owner:
            return result
        parameters = owner.type_params
        if member.type in parameters:
            index = parameters.index(member.type)
            if index < len(owner_kind[2]):
                return self.named_type(owner_kind[2][index], ref.scope, ref.file)
            return NONE
        arguments = [owner_kind[2][parameters.index(a)] if a in parameters
                     and parameters.index(a) < len(owner_kind[2]) else a for a in result[2]]
        return result[0], result[1], arguments

    def lambda_parameter(self, symbol):
        """Type of 'it' or of an untyped lambda parameter."""
        chain, function = symbol.context
        probe = self.probe(symbol, chain)
        if function == "<for>":
            iterable = self.resolve_chain(chain, probe)
            return self.element_of((iterable[0], iterable[1], iterable[4]), symbol.scope, symbol.file)
        if chain:
            receiver = self.resolve_chain(chain, probe)
            kind = receiver[0], receiver[1], receiver[4]
            members = self.member_levels(receiver[1][0], function) if len(receiver[1]) == 1 else []
            if not members:
                if function in SCOPE_FUNCTIONS:
                    return kind
                if function in ELEMENT_LAMBDAS:
                    return self.element_of(kind, symbol.scope, symbol.file)
                members = self.matching_extensions(function, kind[0], kind[1], symbol.file) if kind[0] else []
        else:
            members = []
            for level, _ in self.lookup_name(function, probe):
                members = level
                if members:
                    break
        if len(members) == 1 and members[0].params:
            last = members[0].params[-1]
            if last.lambda_types and len(last.lambda_types) == 1:
                return self.named_type(last.lambda_types[0], members[0].scope, members[0].file)
        return NONE

    def generic_result(self, function, ref):
        """'fun <T> identity(value: T): T' called with a value of a known type."""
        if function.type not in function.type_params:
            return None
        for call in self.models[ref.file].refs:
            if call.name == function.name and call.line == ref.line and call.args is not None:
                for parameter, (_, hint) in zip(function.params, call.args):
                    if parameter.type == function.type:
                        return self.named_type(self.argument_type(hint, call), ref.scope, ref.file)
        return NONE
