"""Declaration parsing: classes, functions, properties, constructors, typealiases."""
from ...analyzer.scopes import Scope
from ...analyzer.symbols import Param, Symbol
from ..base import ParseError
from .references import Cursor

MODIFIERS = frozenset(
    "public private protected internal open final abstract sealed data enum annotation value inline "
    "companion override lateinit const suspend operator infix tailrec external expect actual inner "
    "vararg noinline crossinline reified".split())
DECLARATORS = ("class", "interface", "object", "fun", "val", "var", "typealias", "constructor")
OPEN_BRACKETS, CLOSE_BRACKETS = ("(", "[", "{"), (")", "]", "}")
CONTINUES_AFTER = ("=", "+", "-", "*", "/", "&&", "||", "?:", ".", "?.", ",", "->", "%")
CONTINUES_BEFORE = (".", "?.", "?:", "&&", "||", "else", "as")


class DeclarationMixin:
    def declaration_start(self, c, i):
        """If a declaration starts at i, return (keyword index, modifiers), else None."""
        modifiers = set()
        while i < len(c.tokens):
            word = c.text(i)
            if word == "@":
                j = i + 1
                if c.text(j + 1) == ":":
                    j += 2
                if c.text(j) == "[":
                    i = c.match[j] + 1
                    continue
                while c.text(j + 1) == "." and c.is_name(j + 2):
                    j += 2
                j += 1
                if c.text(j) == "<" and (end := c.generic_end(j)) is not None:
                    j = end + 1
                i = c.match[j] + 1 if c.text(j) == "(" else j
            elif word in MODIFIERS:
                modifiers.add(word)
                i += 1
            elif word in DECLARATORS and c.text(i - 1) not in (".", "::"):
                if word == "fun" and c.text(i + 1) == "interface":
                    i += 1
                    continue
                return i, frozenset(modifiers)
            else:
                return None
        return None

    def declare(self, c, start, keyword, modifiers, scope):
        i = start
        while i < keyword:                      # record annotation references
            i = self.annotation(c, i, scope) if c.text(i) == "@" else i + 1
        word = c.text(keyword)
        if word in ("class", "interface", "object"):
            return self.declare_type(c, start, keyword, modifiers, scope)
        if word == "fun":
            return self.declare_function(c, start, keyword, modifiers, scope)
        if word in ("val", "var"):
            return self.declare_property(c, start, keyword, modifiers, scope)
        if word == "constructor":
            return self.declare_constructor(c, start, keyword, modifiers, scope)
        if c.is_name(keyword + 1):              # typealias
            symbol = self.symbol(c, keyword + 1, "TYPEALIAS", start, scope, modifiers)
            i = keyword + 2
            inner = Scope("block", scope)
            if c.text(i) == "<" and (end := c.generic_end(i)) is not None:
                inner.type_params = {c.text(k) for k in range(i + 1, end) if c.is_name(k)}
                i = end + 1
            if c.text(i) == "=":
                i, symbol.type = self.parse_type(c, i + 1, inner)
                symbol.type_args = self.last_args
            return i
        return keyword + 1

    def symbol(self, c, name_index, kind, start, scope, modifiers=frozenset(), name=None):
        token = c.tokens[name_index]
        local = any(s.kind in ("function", "lambda", "block") for s in scope.chain())
        symbol = Symbol(name or token.text, kind, self.model.path, token.line, token.start,
                        c.tokens[start].line, scope, modifiers, local=local, package=self.model.package)
        scope.declare(symbol)
        self.model.symbols.append(symbol)
        return symbol

    @staticmethod
    def parameter_names(c, i):
        if c.text(i) != "<" or (end := c.generic_end(i)) is None:
            return []
        names, depth = [], 0
        for k in range(i, end):
            depth += {"<": 1, ">": -1}.get(c.text(k), 0)
            if depth == 1 and c.is_name(k) and c.text(k) not in ("in", "out", "reified") \
                    and c.text(k - 1) in ("<", ",", "in", "out", "reified"):
                names.append(c.text(k))
        return names

    def type_parameters(self, c, i, scope):
        if c.text(i) != "<" or (end := c.generic_end(i)) is None:
            return i
        k = i + 1
        while k < end:
            if c.is_name(k) and c.text(k) not in ("in", "out", "reified") and c.text(k - 1) in ("<", ",", "reified", "out"):
                scope.type_params.add(c.text(k))
            if c.text(k) == ":":
                k, _ = self.parse_type(c, k + 1, scope)
            else:
                k += 1
        return end + 1

    def declare_type(self, c, start, keyword, modifiers, scope):
        word, i = c.text(keyword), keyword + 1
        if word == "object":
            kind = "COMPANION_OBJECT" if "companion" in modifiers else "OBJECT"
        elif word == "interface":
            kind = "SEALED_INTERFACE" if "sealed" in modifiers else "INTERFACE"
        else:
            kind = next((f"{m.upper()}_CLASS" for m in
                         ("enum", "annotation", "data", "sealed", "value", "abstract") if m in modifiers), "CLASS")
        if c.is_name(i):
            symbol = self.symbol(c, i, kind, start, scope, modifiers)
            i += 1
        elif "companion" in modifiers:
            symbol = self.symbol(c, keyword, kind, start, scope, modifiers, name="Companion")
        else:
            return self.anonymous_object(c, keyword, scope)
        body = symbol.body = Scope("class", scope, symbol)
        header = Scope("block", body)
        symbol.type_params = self.parameter_names(c, i)
        i = self.type_parameters(c, i, body)
        found = self.declaration_start(c, i)
        if found and c.text(found[0]) == "constructor":    # 'private constructor(...)'
            while i < found[0]:
                i = self.annotation(c, i, scope) if c.text(i) == "@" else i + 1
            i += 1
        if c.text(i) == "(":
            symbol.params = self.parameters(c, i, header, properties_in=body)
            i = c.match[i] + 1
        if c.text(i) == ":":
            i = self.supertype_list(c, i + 1, header, symbol)
        if c.text(i) == "where":
            while i < len(c.tokens) and c.text(i) != "{":
                i += 1
        if c.text(i) != "{":
            return i
        close, first = c.match[i], i + 1
        if kind == "ENUM_CLASS":
            first = self.enum_entries(c, first, close, symbol)
        self.walk(c, first, close, body)
        return close + 1

    def supertype_list(self, c, i, scope, symbol=None):
        while True:
            i, name = self.parse_type(c, i, scope, "SUPERTYPE")
            if symbol is not None and name:
                symbol.supertypes.append(name)
            if c.text(i) == "(":
                if name:
                    self.model.refs[-1].relation = "SUPERTYPE_CALL"
                self.walk(c, i + 1, c.match[i], scope)
                i = c.match[i] + 1
            if c.text(i) == "by":
                end = i + 1
                while end < len(c.tokens) and c.text(end) not in (",", "{"):
                    end = c.match[end] + 1 if c.text(end) in ("(", "[") else end + 1
                    if end < len(c.tokens) and c.tokens[end].nl_before:
                        break
                before = len(self.model.refs)
                self.walk(c, i + 1, end, scope)
                if len(self.model.refs) > before:
                    self.model.refs[before].relation = "DELEGATION"
                i = end
            if c.text(i) != ",":
                return i
            i += 1

    def anonymous_object(self, c, keyword, scope):
        i = keyword + 1
        anonymous = Scope("class", scope)
        if c.text(i) == ":":
            i = self.supertype_list(c, i + 1, scope)
        if c.text(i) == "{":
            self.walk(c, i + 1, c.match[i], anonymous)
            return c.match[i] + 1
        return i

    def enum_entries(self, c, i, close, owner):
        while i < close:
            while c.text(i) == "@":
                i = self.annotation(c, i, owner.body)
            if not c.is_name(i) or self.declaration_start(c, i):
                break
            entry = self.symbol(c, i, "ENUM_ENTRY", i, owner.body)
            entry.type = owner.name
            i += 1
            if c.text(i) == "(":
                self.add_ref(c.tokens[i - 1], owner.name, "CONSTRUCTOR", owner.body.parent,
                             args=self.call_args(c, i))
                self.model.refs.pop()           # entry construction is not a usage site
                self.walk(c, i + 1, c.match[i], owner.body)
                i = c.match[i] + 1
            if c.text(i) == "{":
                self.walk(c, i + 1, c.match[i], Scope("class", owner.body))
                i = c.match[i] + 1
            if c.text(i) == ",":
                i += 1
                continue
            break
        return i + 1 if c.text(i) == ";" else i

    def parameters(self, c, opening, scope, properties_in=None):
        params, i, close = [], opening + 1, c.match[opening]
        while i < close:
            start, modifiers = i, set()
            while c.text(i) == "@" or (c.text(i) in MODIFIERS and c.text(i + 1) != ":"):
                if c.text(i) == "@":
                    i = self.annotation(c, i, scope)
                else:
                    modifiers.add(c.text(i))
                    i += 1
            is_property = c.text(i) in ("val", "var")
            i += is_property
            if not c.is_name(i):
                i += 1
                continue
            name_index, i = i, i + 1
            param = Param(c.text(name_index), vararg="vararg" in modifiers)
            if c.text(i) == ":":
                i, param.type = self.parse_type(c, i + 1, scope)
                param.lambda_types, arguments = self.last_inputs, self.last_args
            else:
                arguments = []
            if c.text(i) == "=":
                param.has_default = True
                end = i + 1
                while end < close and c.text(end) != ",":
                    if c.text(end) in ("(", "[", "{"):
                        end = c.match[end]
                    elif c.text(end) == "<" and (g := c.generic_end(end)) is not None:
                        end = g
                    end += 1
                self.walk(c, i + 1, end, scope)
                i = end
            params.append(param)
            if is_property and properties_in is not None:
                prop = self.symbol(c, name_index, "PROPERTY", start, properties_in, frozenset(modifiers))
                prop.type, prop.type_args = param.type, arguments
            else:
                local = self.symbol(c, name_index, "PARAMETER", start, scope)
                local.type, local.type_args = param.type, arguments
            while i < close and c.text(i) != ",":
                i += 1
            i += 1
        return params

    def declare_constructor(self, c, start, keyword, modifiers, scope):
        i = keyword + 1
        if scope.kind != "class" or scope.owner is None or c.text(i) != "(":
            return i
        symbol = self.symbol(c, keyword, "CONSTRUCTOR", start, scope, modifiers, name=scope.owner.name)
        inner = Scope("function", scope, symbol)
        symbol.params = self.parameters(c, i, inner)
        i = c.match[i] + 1
        if c.text(i) == ":" and c.text(i + 2) == "(":
            self.walk(c, i + 3, c.match[i + 2], inner)
            i = c.match[i + 2] + 1
        if c.text(i) == "{":
            self.walk(c, i + 1, c.match[i], inner)
            i = c.match[i] + 1
        return i

    def declare_function(self, c, start, keyword, modifiers, scope):
        head = Scope("function", scope)
        i = self.type_parameters(c, keyword + 1, head)
        name_index = i
        while name_index < len(c.tokens) and not (
                c.is_name(name_index) and (c.text(name_index + 1) in ("(", "<"))
                and self.after_generics(c, name_index + 1) == "("):
            if c.text(name_index) in ("(", "{", "="):      # anonymous function
                break
            name_index += 1
        if c.text(name_index) == "(":
            symbol, opening = None, name_index
        else:
            opening = name_index + 1
            while c.text(opening) != "(":
                opening += 1
            symbol = self.symbol(c, name_index, "FUNCTION", start, scope, modifiers)
            head.owner = symbol
        if symbol and name_index > i and c.text(name_index - 1) in (".", "?."):
            symbol.receiver = self.receiver_type(c, i, name_index - 1, head)
            symbol.kind, head.receiver = "EXTENSION_FUNCTION", symbol.receiver
        params = self.parameters(c, opening, head)
        i = c.match[opening] + 1
        return_type, return_args = None, []
        if c.text(i) == ":":
            i, return_type = self.parse_type(c, i + 1, head)
            return_args = self.last_args
        if symbol:
            symbol.params, symbol.type, symbol.type_args = params, return_type, return_args
            symbol.type_params = self.parameter_names(c, keyword + 1)
        if c.text(i) == "where":
            while i < len(c.tokens) and c.text(i) not in ("{", "="):
                i += 1
        if c.text(i) == "{":
            self.walk(c, i + 1, c.match[i], head)
            return c.match[i] + 1
        if c.text(i) == "=":
            end = self.expression_end(c, i + 1)
            if symbol and not return_type:
                symbol.init = self.initializer_chain(c, i + 1)
            self.walk(c, i + 1, end, head)
            return end
        return i

    def receiver_type(self, c, start, dot, scope):
        """Type between 'fun'/'val' and the '.' before the declared name."""
        part = Cursor(c.tokens[start:dot], ParseError)
        _, name = self.parse_type(part, 0, scope)
        return name or "?"

    @staticmethod
    def after_generics(c, i):
        if c.text(i) == "<":
            end = c.generic_end(i)
            return c.text(end + 1) if end is not None else ""
        return c.text(i)

    def expression_end(self, c, i):
        while i < len(c.tokens):
            if c.text(i) in (")", "]", "}", ";"):
                return i
            last = i
            if c.text(i) in ("(", "[", "{"):
                last = c.match[i]
            following = last + 1
            if following >= len(c.tokens):
                return following
            if c.tokens[following].nl_before:
                control = c.text(last) == ")" and c.text(c.match[last] - 1) in ("if", "when", "for", "while")
                if not (control or c.text(last) in CONTINUES_AFTER or c.text(last) == "else"
                        or c.text(following) in CONTINUES_BEFORE):
                    return following
            i = following
        return i

    def declare_property(self, c, start, keyword, modifiers, scope):
        inner = Scope("block", scope)
        i = self.type_parameters(c, keyword + 1, inner)
        local = any(s.kind in ("function", "lambda", "block") for s in scope.chain())
        kind = "LOCAL" if local else "CONSTANT" if "const" in modifiers else "PROPERTY"
        if c.text(i) == "(":                                   # destructuring
            for k in range(i + 1, c.match[i]):
                if c.is_name(k) and c.text(k - 1) in ("(", ","):
                    self.symbol(c, k, kind, start, scope, modifiers)
                elif c.text(k) == ":":
                    self.parse_type(c, k + 1, inner)
            close = c.match[i]
            if c.text(close + 1) == "=" and (chain := self.initializer_chain(c, close + 2)):
                count = sum(c.is_name(k) and c.text(k - 1) in ("(", ",") for k in range(i + 1, close))
                for n in range(1, count + 1):
                    self.add_ref(c.tokens[i], f"component{n}", "OPERATOR", scope, chain, [])
            return close + 1
        j = i
        while j < len(c.tokens) and c.text(j) not in (":", "=", "by") \
                and not (j > i and c.tokens[j].nl_before):
            if c.text(j) == "<" and (end := c.generic_end(j)) is not None:
                j = end
            j += 1
        name_index = j - 1
        while name_index > i and not c.is_name(name_index):
            name_index -= 1
        if not c.is_name(name_index):
            return j
        symbol = self.symbol(c, name_index, kind, start, scope, modifiers)
        if name_index > i:
            symbol.receiver = self.receiver_type(c, i, name_index - 1, inner)
            symbol.kind = "EXTENSION_PROPERTY"
        i = name_index + 1
        if c.text(i) == ":":
            i, symbol.type = self.parse_type(c, i + 1, inner)
            symbol.type_args = self.last_args
        if c.text(i) in ("=", "by"):
            if c.text(i) == "=" and not symbol.type:
                symbol.init = self.initializer_chain(c, i + 1)
            elif c.text(i) == "by" and c.is_name(i + 1):
                self.pending_delegate = c.tokens[i + 1].start
            i += 1
        return i

    def initializer_chain(self, c, i):
        """Receiver chain for 'a.b.c()' style initializers, used for type inference."""
        if i >= len(c.tokens):
            return None
        end = self.expression_end(c, i)
        depth, cast = 0, None
        for k in range(i, end):                       # 'a ?: b' keeps a; 'expr as T' is T
            if c.text(k) in ("(", "[", "{"):
                depth += 1
            elif c.text(k) in (")", "]", "}"):
                depth -= 1
            elif depth == 0 and c.text(k) == "as" and c.is_name(k + 1 + (c.text(k + 1) == "?")):
                return [(c.text(k + 1 + (c.text(k + 1) == "?")), True)]
        for k in range(i, end):
            if c.text(k) in OPEN_BRACKETS:
                depth += 1
            elif c.text(k) in CLOSE_BRACKETS:
                depth -= 1
            elif depth == 0 and c.text(k) == "?:":
                end = k
                break
        while c.text(end - 1) == "!!":
            end -= 1
        if end - i == 1:
            hint = self.type_hint(c, i, end)
            return [(hint, True)] if isinstance(hint, str) else hint
        chain = []
        while i < end and c.is_name(i):
            call = False
            following = i + 1
            if c.text(following) == "<" and (g := c.generic_end(following)) is not None:
                following = g + 1
            if c.text(following) == "(":
                call, following = True, c.match[following] + 1
            if c.text(following) == "{":                  # trailing lambda
                call, following = True, c.match[following] + 1
            chain.append((c.text(i), call))
            if following == end:
                return chain
            if c.text(following) not in (".", "?."):
                return None
            i = following + 1
        return None
