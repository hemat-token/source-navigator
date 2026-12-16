from ...analyzer.scopes import Scope
from ...analyzer.symbols import FileModel, Import
from ..base import LanguageParser, ParseError
from .declarations import DeclarationMixin
from .lexer import Lexer
from .references import Cursor, ReferenceMixin


class _FileParser(DeclarationMixin, ReferenceMixin):
    def __init__(self, path):
        self.model = FileModel(path)
        self.model.scope = Scope("file")
        self.pending_delegate = None
        self.last_args, self.last_inputs = [], None

    def header(self, c):
        i = 0
        while i < len(c.tokens):
            if c.text(i) == "@" and c.text(i + 2) == ":":
                i = self.annotation(c, i, self.model.scope)
            elif c.text(i) in ("package", "import"):
                keyword, line, j = c.text(i), c.tokens[i].line, i + 1
                parts = [c.text(j)]
                while c.text(j + 1) == "." and not c.tokens[j + 1].nl_before:
                    parts.append(c.text(j + 2))
                    j += 2
                j += 1
                if keyword == "package":
                    self.model.package = ".".join(parts)
                else:
                    star = parts[-1] == "*"
                    parts = parts[:-1] if star else parts
                    alias = parts[-1]
                    if c.text(j) == "as":
                        alias, j = c.text(j + 1), j + 2
                    self.model.imports.append(Import(".".join(parts), alias, star, line))
                i = j + 1 if c.text(j) == ";" else j
            else:
                break
        return i

    def walk(self, c, i, end, scope):
        """Walk statements and expressions in c.tokens[i:end]."""
        while i < end:
            token, word = c.tokens[i], c.text(i)
            if token.kind == "string":
                for part in token.inner:
                    sub = Cursor(part, ParseError)
                    self.walk(sub, 0, len(part), scope)
                i += 1
                continue
            found = self.declaration_start(c, i)
            if found:
                i = max(i + 1, self.declare(c, i, found[0], found[1], scope))
            elif word == "@":
                if c.text(i - 1) in ("return", "break", "continue", "this", "super"):
                    i += 2
                else:
                    i = self.annotation(c, i, scope)
            elif word == "{":
                self.braces(c, i, scope)
                i = c.match[i] + 1
            elif word in ("as", "is") and token.kind == "ident":
                operator_at, j = i, i + 1 + (c.text(i + 1) == "?")
                i, cast = self.parse_type(c, j, scope)
                if cast and c.is_name(operator_at - 1) and c.text(operator_at - 2) not in (".", "?."):
                    self.model.casts.append((scope, c.text(operator_at - 1), cast))
            elif word == "for" and c.text(i + 1) == "(":
                i = self.for_loop(c, i, scope)
            elif word == "catch" and c.text(i + 1) == "(" and c.text(i - 1) == "}":
                i = self.catch_block(c, i, scope)
            elif word in ("get", "set") and self.is_accessor(c, i, scope):
                i = self.accessor(c, i, scope)
            elif word == "init" and scope.kind == "class" and c.text(i + 1) == "{":
                self.walk(c, i + 2, c.match[i + 1], Scope("block", scope))
                i = c.match[i + 1] + 1
            elif c.is_name(i):
                before = len(self.model.refs)
                i = self.name_use(c, i, scope)
                if token.start == self.pending_delegate and len(self.model.refs) > before:
                    self.model.refs[-1].relation = "DELEGATION"
            else:
                if token.kind == "punct" or word == "in":
                    self.operator_use(c, i, scope)
                i += 1

    def lambda_context(self, c, opening):
        """(receiver chain, function name) of the call that takes this lambda."""
        j = opening - 1
        if c.text(j) == ")":
            call = c.match[j]
            j, arguments = call - 1, call
        else:
            arguments = None
        if not c.is_name(j) or c.text(j) in ("if", "when", "for", "while", "catch", "try",
                                             "finally", "else", "do", "init", "get", "set"):
            return None
        name = c.text(j)
        if name == "with" and arguments is not None:
            chain = self.receiver_chain(c, c.match[arguments] + 1)
        else:
            chain = self.receiver_chain(c, j) if c.text(j - 1) in (".", "?.") else None
        return chain, name

    def braces(self, c, opening, scope):
        close, first = c.match[opening], opening + 1
        previous = c.text(opening - 1)
        is_when = previous == "when" or (previous == ")" and c.text(c.match[opening - 1] - 1) == "when")
        block = Scope("lambda", scope)
        context = None if is_when else self.lambda_context(c, opening)
        block.fn = context[1] if context else None
        if context and context[1] in ("apply", "run", "with") and context[0]:
            block.context = context
        explicit = False
        if not is_when:
            j = first
            while j < close and (c.is_name(j) or c.text(j) in (",", ":", "(", ")", "<", ">", "?", ".")):
                j += 1
            if j < close and c.text(j) == "->":
                k = first
                while k < j:
                    if c.is_name(k):
                        local = self.symbol(c, k, "PARAMETER", k, block)
                        local.context = context
                        if c.text(k + 1) == ":":
                            k, local.type = self.parse_type(c, k + 2, block)
                            continue
                    k += 1
                first, explicit = j + 1, True
        if context and not explicit:
            implicit = self.symbol(c, opening, "PARAMETER", opening, block, name="it")
            implicit.context = context
        self.walk(c, first, close, block)

    def for_loop(self, c, i, scope):
        opening = i + 1
        close = c.match[opening]
        block = Scope("block", scope)
        j = opening + 1
        declared = []
        while j < close and c.text(j) != "in":
            if c.is_name(j) and c.text(j - 1) != ":":
                declared.append(self.symbol(c, j, "LOCAL", j, block))
            elif c.text(j) == ":":
                j, declared[-1].type = self.parse_type(c, j + 1, block)
                continue
            j += 1
        if len(declared) == 1 and c.text(opening + 1) != "(" and not declared[0].type:
            chain = self.simple_chain(c, j + 1, close)
            if chain:
                declared[0].context = (chain, "<for>")
        self.walk(c, j + 1, close, scope)
        if c.text(close + 1) == "{":
            self.walk(c, close + 2, c.match[close + 1], block)
            return c.match[close + 1] + 1
        end = self.expression_end(c, close + 1)
        self.walk(c, close + 1, end, block)
        return end

    def catch_block(self, c, i, scope):
        opening = i + 1
        close = c.match[opening]
        block = Scope("block", scope)
        self.parameters(c, opening, block)
        if c.text(close + 1) == "{":
            self.walk(c, close + 2, c.match[close + 1], block)
            return c.match[close + 1] + 1
        return close + 1

    @staticmethod
    def is_accessor(c, i, scope):
        if scope.kind not in ("class", "file") or c.text(i + 1) != "(":
            return False
        return c.text(c.match[i + 1] + 1) in ("{", "=", ":")

    def accessor(self, c, i, scope):
        opening = i + 1
        close = c.match[opening]
        block = Scope("function", scope)
        owner = next((s for s in reversed(self.model.symbols)
                      if s.scope is scope and s.kind.endswith("PROPERTY")), None)
        if owner:
            block.receiver = owner.receiver
        for k in range(opening + 1, close):
            if c.is_name(k) and c.text(k - 1) == "(":
                self.symbol(c, k, "PARAMETER", k, block)
        j = close + 1
        if c.text(j) == ":":
            j, _ = self.parse_type(c, j + 1, block)
        if c.text(j) == "{":
            self.walk(c, j + 1, c.match[j], block)
            return c.match[j] + 1
        end = self.expression_end(c, j + 1)
        self.walk(c, j + 1, end, block)
        return end


class KotlinParser(LanguageParser):
    name = "kotlin"
    extensions = (".kt", ".kts")
    line_comment = "//"

    def lex(self, text):
        return Lexer(text).tokens()

    def parse(self, path, text):
        tokens = [t for t in self.lex(text) if t.kind != "comment"]
        parser = _FileParser(path)
        try:
            cursor = Cursor(tokens, ParseError)
            parser.walk(cursor, parser.header(cursor), len(tokens), parser.model.scope)
        except (IndexError, KeyError, RecursionError) as error:
            raise ParseError(f"unsupported or malformed syntax ({type(error).__name__})") from error
        return parser.model

    def resolve(self, models):
        from ...analyzer.resolver import Resolver
        return Resolver(models).run()
