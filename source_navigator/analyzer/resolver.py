"""Binds references to declarations. When in doubt it reports, it never guesses."""
from collections import defaultdict

from ..utils.hashing import short_hash
from .confidence import HIGH, MEDIUM, lowest
from .inference import ELEMENT_LAMBDAS, SCOPE_FUNCTIONS, EXTERNAL, FACTORIES, NONE, InferenceMixin
from .relationships import Relationship, Unresolved, relation_for
from .scopes import ORDERED_KINDS
from .symbols import CALLABLE_KINDS, LOCAL_KINDS, TYPE_KINDS, Reference

LITERALS = ("String", "Char", "Int", "Long", "Float", "Double", "Boolean")
INTEGRAL = ("Int", "Long", "Short", "Byte")
IGNORED_NAMES = ("it", "field", "_")
PASSTHROUGH = frozenset("requireNotNull checkNotNull lazy run with synchronized runCatching maxOf minOf "
                        "suspendCoroutine async await coerceAtLeast coerceAtMost coerceIn emptyList "
                        "mapOf mutableMapOf buildList buildString apply also let use".split())
TRANSPARENT_LAMBDAS = frozenset(ELEMENT_LAMBDAS | set(SCOPE_FUNCTIONS) | {"lazy", "synchronized", "check", "require"})


def module_of(path):
    return path.split("/src/")[0] if "/src/" in path else ""


def source_set_of(path):
    return path.split("/src/")[1].split("/")[0] if "/src/" in path else ""


class Resolver(InferenceMixin):
    def __init__(self, models):
        self.models = {m.path: m for m in models}
        self.top = defaultdict(list)          # (package, name)
        self.by_fqn = defaultdict(list)
        self.members = defaultdict(list)      # name -> class members and extensions
        self.extensions = defaultdict(list)
        self.packages = {m.package for m in models}
        self.declared_names = {s.name for m in models for s in m.symbols}
        self.package_heads = {m.package.split('.')[0] for m in models}
        self.type_names = {s.name for m in models for s in m.symbols if s.kind in TYPE_KINDS}
        self._inferring = set()
        for model in models:
            for s in model.symbols:
                if s.local or s.kind in LOCAL_KINDS:
                    continue
                self.by_fqn[s.qualified].append(s)
                if s.scope.kind == "file":
                    self.top[(s.package, s.name)].append(s)
                elif s.scope.kind == "class" and s.kind != "CONSTRUCTOR":
                    self.members[s.name].append(s)
                if s.kind.startswith("EXTENSION"):
                    self.extensions[s.name].append(s)
        self._assign_ids(models)

    @staticmethod
    def _assign_ids(models):
        groups = defaultdict(list)
        for model in models:
            for s in model.symbols:
                key = "|".join([s.qualified, s.kind, s.receiver or "",
                                ",".join(p.type or "?" for p in s.params)])
                groups[key].append(s)
        for key, symbols in groups.items():
            seen = defaultdict(int)
            for s in symbols:
                unique = key
                if len(symbols) > 1 or s.local:
                    seen[s.file] += 1
                    unique = f"{key}|{s.file}|{seen[s.file]}"
                s.id = "sym_" + short_hash(unique)

    # ---------------- lookups ----------------
    def supertypes_of(self, cls, seen=None):
        """Project supertypes of a class symbol, nearest first, plus 'has external parent'."""
        seen = seen if seen is not None else {cls}
        result, external, queue = [], False, [cls]
        while queue:
            current = queue.pop(0)
            for name in current.supertypes:
                found = self.lookup_type(name, current.scope, current.file)[0]
                if len(found) != 1:
                    external = True
                elif found[0] not in seen:
                    seen.add(found[0])
                    result.append(found[0])
                    queue.append(found[0])
        return result, external

    def member_levels(self, cls, name, static=False):
        """Candidates per inheritance level; the nearest non-empty level wins."""
        for level in [cls, *self.supertypes_of(cls)[0]]:
            if level.body is None:
                continue
            found = list(level.body.names.get(name, []))
            found = [s for s in found if s.kind != "CONSTRUCTOR" and s.kind not in LOCAL_KINDS]
            if static and level.kind not in ("OBJECT", "COMPANION_OBJECT"):
                found = [s for s in found if s.kind in TYPE_KINDS or s.kind == "ENUM_ENTRY"]
            if level.kind == "TYPEALIAS":
                found = []
            companions = [s for group in level.body.names.values() for s in group
                          if s.kind == "COMPANION_OBJECT"]
            for companion in companions:
                found += [s for s in companion.body.names.get(name, []) if s.kind not in LOCAL_KINDS]
            if not found and "expect" in level.modifiers:      # members added by 'actual' classes
                for actual in self.by_fqn.get(level.qualified, []):
                    if "actual" in actual.modifiers and actual.body is not None:
                        found += [s for s in actual.body.names.get(name, [])
                                  if s.kind != "CONSTRUCTOR" and s.kind not in LOCAL_KINDS]
            if found:
                return found
        return []

    def visible_top(self, package, name, file):
        return [s for s in self.top.get((package, name), [])
                if "private" not in s.modifiers or s.file == file]

    def package_levels(self, name, file):
        """(candidates, confidence, is_explicit_import) in Kotlin priority order."""
        model = self.models[file]
        explicit = [i for i in model.imports if not i.star and i.alias == name]
        if explicit:
            found = [s for i in explicit for s in self.by_fqn.get(i.path, [])]
            yield found, HIGH, True
            return
        yield self.visible_top(model.package, name, file), HIGH, False
        stars = []
        for imp in model.imports:
            if imp.star:
                stars += self.visible_top(imp.path, name, file) + self.by_fqn.get(f"{imp.path}.{name}", [])
        yield list(dict.fromkeys(stars)), MEDIUM, False

    def lookup_type(self, name, scope, file):
        head, _, rest = name.partition(".")
        found, level = [], HIGH
        for s in scope.chain():
            if s.kind == "class" and s.owner is not None:
                found = [x for x in self.member_levels(s.owner, head) if x.kind in TYPE_KINDS]
            else:
                found = [x for x in s.names.get(head, []) if x.kind in TYPE_KINDS and x.local]
            if found:
                break
        if not found:
            for candidates, level, explicit in self.package_levels(head, file):
                found = [x for x in candidates if x.kind in TYPE_KINDS]
                if found or explicit:
                    break
        if rest:
            if found:
                for part in rest.split("."):
                    found = [x for f in found for x in self.member_levels(f, part) if x.kind in TYPE_KINDS]
            else:
                found = [x for x in self.by_fqn.get(name, []) if x.kind in TYPE_KINDS]
        return self.prefer(found, file), level

    def prefer(self, candidates, file):
        """Collapse expect/actual pairs and per-module duplicates, one signature at a time.
        Different overloads are never merged."""
        groups = defaultdict(list)
        for c in dict.fromkeys(candidates):
            signature = None if c.kind in TYPE_KINDS else tuple(p.type for p in c.params)
            groups[(c.qualified, c.receiver, signature)].append(c)
        result = []
        for group in groups.values():
            if len(group) > 1:
                expected = [c for c in group if "expect" in c.modifiers]
                if expected:
                    group = expected
                else:
                    local = [c for c in group if module_of(c.file) == module_of(file)] or group
                    group = [c for c in local if source_set_of(c.file) == source_set_of(file)] or local
            result += group
        return result

    def lookup_name(self, name, ref):
        """Unqualified name: yields (candidates, confidence) from innermost outwards."""
        for scope in ref.scope.chain():
            if scope.kind == "class" and scope.owner is not None:
                yield self.member_levels(scope.owner, name), HIGH
                yield self.matching_extensions(name, scope.owner.name, [scope.owner], ref.file), MEDIUM
            elif scope.kind in ORDERED_KINDS:
                yield [s for s in scope.names.get(name, [])
                       if s.kind == "PARAMETER" or s.pos < ref.pos], HIGH
            elif scope.kind == "class":
                yield list(scope.names.get(name, [])), HIGH
            if scope.context:
                receiver = self.context_receiver(scope, ref)
                if len(receiver[1]) == 1:
                    yield self.member_levels(receiver[1][0], name), MEDIUM
            if scope.receiver:
                found = self.lookup_type(scope.receiver, scope, ref.file)[0]
                if len(found) == 1:
                    yield self.member_levels(found[0], name), HIGH
                yield self.matching_extensions(name, scope.receiver, found, ref.file), MEDIUM
        for candidates, confidence, explicit in self.package_levels(name, ref.file):
            yield [c for c in candidates if not c.kind.startswith("EXTENSION")
                   or any(s.receiver for s in ref.scope.chain())], confidence
            if explicit:
                return

    def matching_extensions(self, name, type_name, type_symbols, file):
        names = {type_name.split(".")[-1], "Any"} if type_name else {"Any"}
        for symbol in type_symbols:
            names |= {symbol.name, *(s.name for s in self.supertypes_of(symbol)[0])}
        model = self.models[file]
        visible = []
        for ext in self.extensions.get(name, []):
            imported = ext.package == model.package or any(
                i.path == (ext.package if i.star else ext.qualified) for i in model.imports)
            if imported and ext.receiver.split(".")[-1] in names:
                visible.append(ext)
        return visible

    # ---------------- type inference ----------------
    def context_receiver(self, scope, ref):
        if scope in self._inferring:
            return NONE
        self._inferring.add(scope)
        try:
            probe = Reference(ref.file, ref.line, ref.pos, "", "READ", scope.parent)
            result = self.resolve_chain(scope.context[0], probe)
            return result[0], result[1], result[4]
        finally:
            self._inferring.discard(scope)

    def type_of(self, symbol, ref=None):
        """((type name, type symbols, type arguments), confidence) of a value or result."""
        if symbol.kind == "TYPEALIAS":
            return self.expand_alias((symbol.name, [symbol], [])), HIGH
        if symbol.kind in TYPE_KINDS:
            return (symbol.name, [symbol], []), HIGH
        if symbol.kind == "CONSTRUCTOR":
            return (symbol.name, [symbol.scope.owner], []), HIGH
        if symbol.type:
            if ref is not None and symbol.kind in CALLABLE_KINDS:
                generic = self.generic_result(symbol, ref)
                if generic is not None:
                    return generic, MEDIUM
            return self.named_type(symbol.type, symbol.scope, symbol.file, symbol.type_args), HIGH
        if (symbol.init or symbol.context) and symbol not in self._inferring:
            self._inferring.add(symbol)
            try:
                if symbol.context:
                    return self.lambda_parameter(symbol), MEDIUM
                probe = Reference(symbol.file, symbol.line, symbol.pos, "", "READ", symbol.scope)
                result = self.resolve_chain(symbol.init, probe)
                return (result[0], result[1], result[4]), MEDIUM
            finally:
                self._inferring.discard(symbol)
        return NONE, HIGH

    def resolve_chain(self, chain, ref):
        """(type name, type symbols, is static access, confidence, type arguments)."""
        unknown = (None, [], False, HIGH, [])
        if not chain or chain[0] is None:
            return unknown
        (name, call), rest = chain[0], chain[1:]
        static, confidence = False, HIGH
        first_variable = name if not call and name not in ("this", "super") else None
        if name in ("this", "super"):
            owner = None
            for s in ref.scope.chain():
                if s.kind == "lambda" and not s.context and s.fn not in TRANSPARENT_LAMBDAS:
                    return unknown          # 'this' may be the receiver of the lambda
                if s.context or s.receiver or (s.kind == "class" and s.owner is not None):
                    owner = s
                    break
            if owner is None:
                return unknown
            if owner.context:
                current, confidence = self.context_receiver(owner, ref), MEDIUM
            elif owner.receiver and name == "this":
                current = self.named_type(owner.receiver, owner, ref.file)
            elif name == "this":
                current = (owner.owner.name, [owner.owner], [])
            else:
                parents = self.supertypes_of(owner.owner)[0] if owner.owner else []
                current = (parents[0].name, parents[:1], []) if len(parents) == 1 else NONE
        elif name in LITERALS and call:
            current = (name, [], [])
        else:
            candidates = []
            for level, _ in self.lookup_name(name, ref):
                candidates = self.prefer(level, ref.file)
                if candidates:
                    break
            if not candidates:
                if call and name in FACTORIES:
                    current = self.factory(name, ref, -1)
                else:
                    qualified = self.resolve_qualified(chain)
                    if qualified[0] is not None or name in self.package_heads or name in IGNORED_NAMES \
                            or name in self.declared_names or name in PASSTHROUGH:
                        return qualified
                    current = (EXTERNAL, [], [])       # declared nowhere in the project
            else:
                types = [self.type_of(c, ref) for c in candidates]
                if len({t[0][0] for t in types}) != 1:
                    return unknown
                static = not call and candidates[0].kind in TYPE_KINDS
                current, confidence = types[0]
        for index, (name, call) in enumerate(rest):
            found = []
            if len(current[1]) == 1:
                found = self.member_levels(current[1][0], name, static)
            if not found and current[0]:
                found = self.matching_extensions(name, current[0], current[1], ref.file)
            if not found and index == 0 and first_variable:
                found = self.cast_members(first_variable, name, ref)
                confidence = MEDIUM if found else confidence
            if not found:
                previous = current
                current, static = self.stdlib_member(current, name, ref), False
                if current[0] is None:
                    if not self.is_external(previous):
                        return unknown
                    current = (EXTERNAL, [], [])
                confidence = MEDIUM
                continue
            types = [self.type_of(f, ref) for f in found]
            if len({t[0][0] for t in types}) != 1:
                return unknown
            static = not call and found[0].kind in TYPE_KINDS
            result = self.substitute(found[0], current, types[0][0], ref)
            current, confidence = result, lowest(confidence, types[0][1])
        return current[0], current[1], static, confidence, current[2]

    def is_external(self, kind):
        """A type that certainly is not declared in the project and carries no project type arguments."""
        name, symbols, arguments = kind
        if name == EXTERNAL:
            return True
        if not name or symbols or name.split(".")[-1] in self.type_names:
            return False
        return not any(a and a.split(".")[-1] in self.type_names for a in arguments)

    def cast_members(self, variable, name, ref):
        """Members found through 'variable is T' checks in an enclosing scope."""
        scopes = set(ref.scope.chain())
        found = []
        for scope, var, cast in self.models[ref.file].casts:
            if var == variable and scope in scopes:
                types = self.lookup_type(cast, scope, ref.file)[0]
                if len(types) == 1:
                    found += self.member_levels(types[0], name)
        return list(dict.fromkeys(found)) if len({f.qualified for f in found}) <= 1 else []

    def resolve_qualified(self, chain):
        """Receiver written as a fully qualified name."""
        parts = [n for n, _ in chain]
        for end in range(len(parts), 1, -1):
            found = self.by_fqn.get(".".join(parts[:end]), [])
            if len(found) == 1 and end == len(parts):
                (name, symbols, arguments), confidence = self.type_of(found[0])
                static = found[0].kind in TYPE_KINDS and not chain[-1][1]
                return name, symbols, static, confidence, arguments
        return None, [], False, HIGH, []

    # ---------------- overloads ----------------
    def expand_callables(self, candidates):
        result = []
        for c in candidates:
            if c.kind in TYPE_KINDS and c.kind != "TYPEALIAS" and c.body is not None:
                secondary = [s for s in c.body.names.get(c.name, []) if s.kind == "CONSTRUCTOR"]
                has_primary = bool(c.params) or not secondary
                result += ([c] if has_primary else []) + secondary
            else:
                result.append(c)
        return result

    def argument_type(self, hint, ref):
        if isinstance(hint, str):
            return hint
        if hint:
            name = self.resolve_chain(hint, ref)[0]
            return None if name == EXTERNAL else name
        return None

    def canonical(self, name, scope, file, depth=0):
        """Follow typealiases to the underlying type name."""
        found = self.lookup_type(name, scope, file)[0]
        if depth < 5 and len(found) == 1 and found[0].kind == "TYPEALIAS" and found[0].type:
            return self.canonical(found[0].type, found[0].scope, found[0].file, depth + 1)
        return name

    def compatible(self, actual, expected, candidate, ref, strict=False):
        """True, False or None (cannot tell)."""
        if not actual or not expected:
            return None
        actual = self.canonical(actual, ref.scope, ref.file)
        expected = self.canonical(expected, candidate.scope, candidate.file)
        if actual == expected or expected == "Any":
            return True
        if actual in INTEGRAL and expected in INTEGRAL:
            return False if strict else None
        found = self.lookup_type(actual, ref.scope, ref.file)[0]
        if len(found) == 1:
            parents, external = self.supertypes_of(found[0])
            if any(p.name == expected for p in parents):
                return True
            if external:
                return None
        known = self.lookup_type(expected, candidate.scope, candidate.file)[0]
        if actual in LITERALS and (expected in LITERALS or known):
            return False
        if len(found) == 1 and (expected in LITERALS or (known and known[0].kind != "TYPEALIAS")):
            return False
        return None

    def score(self, candidate, ref):
        """None if not applicable, otherwise the number of exact argument matches."""
        if candidate.kind not in CALLABLE_KINDS and candidate.kind not in TYPE_KINDS:
            return 0
        params, args = candidate.params, ref.args
        if args is None:
            return 0
        filled, exact, position = set(), 0, 0
        # members of Int/Long/... win over project extensions, so only an exact match can apply
        strict = candidate.kind == "EXTENSION_FUNCTION" and candidate.receiver in INTEGRAL
        for index, (name, hint) in enumerate(args):
            trailing_lambda = name is None and hint is None and index == len(args) - 1
            if name:
                slot = next((i for i, p in enumerate(params) if p.name == name), None)
            elif trailing_lambda and params and position < len(params) \
                    and "->" not in (params[position].type or "") and params[-1].type is None:
                slot = len(params) - 1
            else:
                slot = position
                if slot >= len(params):
                    slot = next((i for i, p in enumerate(params) if p.vararg), None)
                if slot is not None and slot < len(params) and not params[slot].vararg:
                    position += 1
            if slot is None or slot >= len(params):
                return None
            verdict = self.compatible(self.argument_type(hint, ref), params[slot].type, candidate, ref, strict)
            if verdict is False:
                return None
            exact += verdict is True
            filled.add(slot)
        if any(not (p.has_default or p.vararg or i in filled) for i, p in enumerate(params)):
            return None
        return exact

    def select(self, candidates, ref, confidence):
        """(chosen, confidence, leftovers)"""
        if ref.relation == "CALL":
            candidates = self.expand_callables(candidates)
            scored = [(c, self.score(c, ref)) for c in candidates]
            usable = [(c, s) for c, s in scored if s is not None]
            if len(candidates) > 1 and usable:
                confidence = MEDIUM
                best = max(s for _, s in usable)
                usable = [(c, s) for c, s in usable if s == best]
                count = len(ref.args or [])
                usable = [(c, s) for c, s in usable if len(c.params) == count] or usable
            candidates = [c for c, _ in usable]
        elif ref.relation in ("TYPE_REFERENCE", "SUPERTYPE", "SUPERTYPE_CALL", "ANNOTATION"):
            candidates = [c for c in candidates if c.kind in TYPE_KINDS]
        elif ref.relation == "FUNCTION_REFERENCE":
            pass
        else:
            candidates = [c for c in candidates if c.kind not in CALLABLE_KINDS]
        candidates = self.prefer(candidates, ref.file)
        if len(candidates) == 1:
            return candidates[0], confidence, []
        return None, confidence, candidates

    # ---------------- main ----------------
    def run(self):
        relationships, unresolved = [], []
        for model in self.models.values():
            for ref in model.refs:
                if ref.name not in IGNORED_NAMES:
                    if ref.relation in ("INFIX", "OPERATOR"):
                        self.bind_operator(ref, relationships, unresolved)
                    else:
                        self.bind(ref, relationships, unresolved)
            self.imports(model, relationships)
            self.overrides(model, relationships)
        return relationships, unresolved

    def invoke_target(self, candidates, ref):
        if len(candidates) != 1 or candidates[0].kind not in ("PROPERTY", "LOCAL", "PARAMETER"):
            return None
        symbols = self.type_of(candidates[0], ref)[0][1]
        if len(symbols) != 1:
            return None
        found = [m for m in self.member_levels(symbols[0], "invoke") if "operator" in m.modifiers]
        return found[0] if len(found) == 1 else None

    def bind_operator(self, ref, relationships, unresolved):
        """Infix and operator syntax. Operators are only reported when a project
        declaration marked 'operator' exists for a receiver of known type."""
        modifier = "infix" if ref.relation == "INFIX" else "operator"
        type_name, symbols, static, confidence, _ = self.resolve_chain(ref.chain, ref)
        found = []
        if len(symbols) == 1:
            found = self.member_levels(symbols[0], ref.name, static)
        if not found and type_name:
            found = self.matching_extensions(ref.name, type_name, symbols, ref.file)
        found = [f for f in found if modifier in f.modifiers or "override" in f.modifiers]
        if found:
            call = Reference(ref.file, ref.line, ref.pos, ref.name, "CALL", ref.scope, ref.chain, ref.args)
            target, confidence, rest = self.select(found, call, confidence)
            if target:
                relation = "INFIX_CALL" if ref.relation == "INFIX" else "OPERATOR_CALL"
                relationships.append(Relationship(ref.file, ref.line, ref.pos, target, relation, confidence))
            elif rest:
                unresolved.append(Unresolved(ref.file, ref.line, ref.name, "AMBIGUOUS",
                                             "several operators match", [c.id for c in rest]))
        elif ref.relation == "INFIX" and not type_name:
            possible = [m for m in self.members.get(ref.name, []) + self.extensions.get(ref.name, [])
                        if "infix" in m.modifiers]
            if possible:
                unresolved.append(Unresolved(ref.file, ref.line, ref.name, "AMBIGUOUS",
                                             "receiver type unknown", [c.id for c in dict.fromkeys(possible)]))

    def bind(self, ref, relationships, unresolved):
        def fail(status, reason, candidates=()):
            unresolved.append(Unresolved(ref.file, ref.line, ref.name, status, reason,
                                         [c.id for c in candidates]))

        def emit(target, confidence):
            if target.kind not in LOCAL_KINDS:
                relationships.append(Relationship(ref.file, ref.line, ref.pos, target,
                                                  relation_for(ref, target), confidence))

        known = bool(self.members.get(ref.name) or self.extensions.get(ref.name)
                     or any(key[1] == ref.name for key in self.top))
        if ref.chain is None:
            if ref.relation in ("TYPE_REFERENCE", "SUPERTYPE", "SUPERTYPE_CALL", "ANNOTATION"):
                found, confidence = self.lookup_type(ref.name, ref.scope, ref.file)
                levels = [(found, confidence)]
            else:
                levels = self.lookup_name(ref.name, ref)
            for candidates, confidence in levels:
                if not candidates:
                    continue
                if ref.relation == "CALL":
                    invoked = self.invoke_target(candidates, ref)
                    if invoked:
                        return emit(invoked, MEDIUM)
                if any(c.kind in LOCAL_KINDS or (c.local and c.kind not in CALLABLE_KINDS
                                                 and c.kind not in TYPE_KINDS) for c in candidates):
                    return
                target, confidence, rest = self.select(candidates, ref, confidence)
                if target:
                    return emit(target, confidence)
                if rest:
                    return fail("AMBIGUOUS", "several declarations match", rest)
            return fail("NOT_FOUND" if known else "EXTERNAL",
                        "same name exists in the project but none applies here (often a library call)")

        type_name, symbols, static, confidence, _ = self.resolve_chain(ref.chain, ref)
        if ref.chain[0] is not None:
            prefix = ".".join(n for n, _ in ref.chain)
            if prefix in self.packages and not type_name:
                symbols_found = self.by_fqn.get(f"{prefix}.{ref.name}", [])
                target, level, rest = self.select(symbols_found, ref, HIGH)
                if target:
                    return emit(target, level)
                return fail("AMBIGUOUS" if rest else "NOT_FOUND", "qualified name", rest)
        if type_name == EXTERNAL:
            builtin = [e for e in self.extensions.get(ref.name, [])
                       if not self.lookup_type(e.receiver, e.scope, e.file)[0]]
            if builtin:
                return fail("AMBIGUOUS", "extension on a library type may apply", builtin)
            return fail("EXTERNAL", "receiver is a library type")
        candidates = []
        if len(symbols) == 1:
            candidates = self.member_levels(symbols[0], ref.name, static)
        if not candidates and len(ref.chain) == 1 and ref.chain[0] and not ref.chain[0][1] and ref.chain[0][0] not in ("this", "super"):
            candidates, confidence = self.cast_members(ref.chain[0][0], ref.name, ref), MEDIUM
        extensions = self.matching_extensions(ref.name, type_name, symbols, ref.file) if type_name else []
        for group, level in ((candidates, confidence), (extensions, lowest(confidence, MEDIUM) if not symbols else confidence)):
            if group:
                target, level, rest = self.select(group, ref, level)
                if target:
                    return emit(target, level)
                if rest:
                    return fail("AMBIGUOUS", "several members match", rest)
        possible = self.members.get(ref.name, []) + [
            e for e in self.extensions.get(ref.name, []) if e.scope.kind == "file"]
        if not type_name and possible:
            return fail("AMBIGUOUS", "receiver type unknown", possible)
        fail("NOT_FOUND" if known and symbols else "EXTERNAL", "not a member of the receiver")

    def imports(self, model, relationships):
        for imp in model.imports:
            if not imp.star:
                for target in self.prefer(self.by_fqn.get(imp.path, []), model.path):
                    relationships.append(Relationship(model.path, imp.line, -1, target, "IMPORT", HIGH))

    def overrides(self, model, relationships):
        for s in model.symbols:
            if "override" not in s.modifiers or s.scope.kind != "class" or s.scope.owner is None:
                continue
            for parent in self.supertypes_of(s.scope.owner)[0]:
                matches = [m for m in (parent.body.names.get(s.name, []) if parent.body else [])
                           if len(m.params) == len(s.params)
                           and [p.type for p in m.params] == [p.type for p in s.params]]
                if len(matches) == 1:
                    relationships.append(Relationship(model.path, s.line, s.pos, matches[0],
                                                      "OVERRIDE", HIGH))
                    break
