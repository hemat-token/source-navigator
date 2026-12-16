"""Token cursor helpers, type spans, receiver chains, call arguments, expression walking."""
from ...analyzer.symbols import Reference

HARD_KEYWORDS = frozenset(
    "as break class continue do else false for fun if in interface is null object package return "
    "super this throw true try typealias typeof val var when while".split())
ASSIGN = ("=", "+=", "-=", "*=", "/=", "%=")
OPEN = {"(": ")", "[": "]", "{": "}"}


class Cursor:
    """A token list with matched brackets."""

    def __init__(self, tokens, error):
        self.tokens = tokens
        self.match = {}
        stack = []
        for i, token in enumerate(tokens):
            if token.kind != "punct":
                continue
            if token.text in OPEN:
                stack.append(i)
            elif token.text in (")", "]", "}"):
                if not stack or OPEN[tokens[stack[-1]].text] != token.text:
                    raise error(f"unbalanced '{token.text}' at line {token.line}")
                opening = stack.pop()
                self.match[opening], self.match[i] = i, opening
        if stack:
            raise error(f"unclosed '{tokens[stack[-1]].text}' at line {tokens[stack[-1]].line}")

    def text(self, i):
        """Punctuation or identifier text; '' for literals and out of range."""
        if 0 <= i < len(self.tokens) and self.tokens[i].kind in ("punct", "ident"):
            return self.tokens[i].text
        return ""

    def is_name(self, i):
        return (0 <= i < len(self.tokens) and self.tokens[i].kind == "ident"
                and self.tokens[i].text not in HARD_KEYWORDS)

    def generic_end(self, i):
        """Index of the '>' closing the type argument list at i, else None."""
        depth = 0
        for j in range(i, len(self.tokens)):
            token = self.tokens[j]
            if token.text == "<":
                depth += 1
            elif token.text == ">":
                depth -= 1
                if depth == 0:
                    return j
            elif token.kind != "ident" and token.text not in (".", ",", "?", "*", ":", "(", ")", "->"):
                return None
        return None


class ReferenceMixin:
    def add_ref(self, token, name, relation, scope, chain=None, args=None):
        self.model.refs.append(Reference(self.model.path, token.line, token.start, name, relation,
                                         scope, chain, args))

    def parse_type(self, c, i, scope, relation="TYPE_REFERENCE"):
        """Consume a type starting at i. Returns (next index, outer type name or None)."""
        while c.text(i) in ("@", "suspend"):
            i = self.annotation(c, i, scope) if c.text(i) == "@" else i + 1
        type_args, inputs = [], None
        if c.text(i) == "(":
            close = c.match[i]
            j, inputs = i + 1, []
            while j < close:
                if c.is_name(j) and c.text(j + 1) != ":" and c.text(j - 1) != ".":
                    j, inner = self.parse_type(c, j, scope)
                    inputs.append(inner)
                else:
                    j += 1
            i, name = close + 1, None
        else:
            if not c.is_name(i):
                return i, None
            names, first = [c.text(i)], c.tokens[i]
            i += 1
            while True:
                if c.text(i) == "<" and (end := c.generic_end(i)) is not None:
                    j = i + 1
                    type_args = []
                    while j < end:
                        if c.is_name(j) and c.text(j) != "out":
                            j, inner = self.parse_type(c, j, scope)
                            type_args.append(inner)
                        else:
                            j += 1
                    i = end + 1
                if c.text(i) == "." and c.is_name(i + 1):
                    names.append(c.text(i + 1))
                    first = c.tokens[i + 1]
                    i += 2
                    continue
                break
            name = ".".join(names)
            if not scope.is_type_param(name):
                chain = [(n, False) for n in names[:-1]] or None
                self.add_ref(first, names[-1], relation, scope, chain)
        while c.text(i) == "?":
            i += 1
        function_type = c.text(i) == "->"
        if c.text(i) == "." and c.text(i + 1) == "(":          # receiver function type
            i, _ = self.parse_type(c, i + 1, scope)
            name = None
        if c.text(i) == "->":
            i, _ = self.parse_type(c, i + 1, scope)
            name = None
        self.last_args, self.last_inputs = type_args, inputs if function_type else None
        return i, name

    def annotation(self, c, i, scope):
        """Consume '@Name(...)' (or '@file:Name'); returns the next index."""
        j = i + 1
        if c.text(j + 1) == ":":
            j += 2
        if c.text(j) == "[":
            self.walk(c, j + 1, c.match[j], scope)
            return c.match[j] + 1
        if not c.is_name(j):
            return j
        while c.text(j + 1) == "." and c.is_name(j + 2):
            j += 2
        self.add_ref(c.tokens[j], c.text(j), "ANNOTATION", scope)
        j += 1
        if c.text(j) == "<" and (end := c.generic_end(j)) is not None:
            j = end + 1
        if c.text(j) == "(" and not c.tokens[j].nl_before:
            self.walk(c, j + 1, c.match[j], scope)
            j = c.match[j] + 1
        return j

    def receiver_chain(self, c, i):
        """Segments left of the '.' preceding token i."""
        segments, j = [], i - 2
        while True:
            while c.text(j) == "!!":
                j -= 1
            if c.text(j) == "}":                          # trailing lambda: name { } or name(...) { }
                k = c.match[j] - 1
                if c.text(k) == ")":
                    k = c.match[k] - 1
                if not c.is_name(k):
                    return [None]
                segments.append((c.text(k), True))
                j = k - 1
            elif c.text(j) == ")" and not c.is_name(c.match[j] - 1) and c.text(c.match[j] - 1) != ">":
                cast = self.cast_in_parentheses(c, c.match[j], j)
                if not cast:
                    return [None]
                segments.append((cast, True))
                j = c.match[j] - 1
            elif c.text(j) == ")":
                opening = c.match[j]
                k = opening - 1
                if c.text(k) == ">":                      # name<Type>(...)
                    k = next((m for m in range(k - 1, -1, -1)
                              if c.text(m) == "<" and c.generic_end(m) == k), None)
                    k = None if k is None else k - 1
                if k is None or not c.is_name(k):
                    return [None]
                segments.append((c.text(k), True))
                j = k - 1
            elif j >= 0 and c.tokens[j].kind in ("string", "number", "char"):
                hint = self.type_hint(c, j, j + 1)
                segments.append((hint, True))
                j -= 1
            elif j >= 0 and c.tokens[j].kind == "ident":
                segments.append((c.text(j), False))
                j -= 1
            else:
                return [None]
            if c.text(j) not in (".", "?."):
                return segments[::-1]
            j -= 1

    @staticmethod
    def cast_in_parentheses(c, opening, close):
        """Type name T of '(expression as T)' / '(expression as? T)'."""
        depth, last = 0, None
        for k in range(opening + 1, close):
            if c.text(k) in ("(", "[", "{"):
                depth += 1
            elif c.text(k) in (")", "]", "}"):
                depth -= 1
            elif depth == 0 and c.text(k) == "as":
                last = k + 1 + (c.text(k + 1) == "?")
        if last is None or not c.is_name(last):
            return None
        end = last
        while c.text(end + 1) == "." and c.is_name(end + 2):
            end += 2
        return c.text(end) if end + 1 == close or (c.text(end + 1) == "?" and end + 2 == close) else None

    def type_hint(self, c, start, end):
        if start >= end:
            return None
        token = c.tokens[start]
        if end - start == 1:
            if token.kind == "string":
                return "String"
            if token.kind == "char":
                return "Char"
            if token.kind == "number":
                text = token.text.lower()
                if text.startswith(("0x", "0b")):
                    return "Long" if text.endswith("l") else "Int"
                if text.endswith("f"):
                    return "Float"
                if "." in text or "e" in text:
                    return "Double"
                return "Long" if text.endswith("l") else "Int"
            if token.text in ("true", "false"):
                return "Boolean"
            if c.is_name(start):
                return [(token.text, False)]
        if c.is_name(start) and c.text(start + 1) == "(" and c.match[start + 1] == end - 1:
            return [(token.text, True)]
        return self.simple_chain(c, start, end)

    def simple_chain(self, c, start, end):
        """'a.b(x).c' covering exactly tokens [start, end) as receiver segments."""
        segments, i = [], start
        if c.tokens[start].kind in ("number", "string", "char") and c.text(start + 1) == ".":
            segments.append((self.type_hint(c, start, start + 1), True))
            i = start + 2
        while i < end:
            if not (c.is_name(i) or c.text(i) == "this"):
                return None
            name, i = c.text(i), i + 1
            if c.text(i) == "<" and (g := c.generic_end(i)) is not None:
                i = g + 1
            call = c.text(i) == "("
            if call:
                i = c.match[i] + 1
            while c.text(i) == "!!":
                i += 1
            segments.append((name, call))
            if i == end:
                return segments
            if c.text(i) not in (".", "?."):
                return None
            i += 1
        return None

    def call_args(self, c, opening):
        args, start, i, close = [], opening + 1, opening + 1, c.match[opening]
        while i <= close:
            if i == close or c.text(i) == ",":
                if i > start:
                    name = None
                    if c.is_name(start) and c.text(start + 1) == "=":
                        name, start = c.text(start), start + 2
                    args.append((name, self.type_hint(c, start, i)))
                start = i + 1
            elif c.text(i) in OPEN:
                i = c.match[i]
            elif c.text(i) == "<" and c.is_name(i - 1) and (end := c.generic_end(i)) is not None:
                i = end
            i += 1
        if c.text(close + 1) == "{":
            args.append((None, None))
        return args

    def name_use(self, c, i, scope):
        """Classify an identifier found in expression position."""
        token, name, previous = c.tokens[i], c.text(i), c.text(i - 1)
        following = c.text(i + 1)
        if following == "@" and c.tokens[i + 1].start == token.end:
            return i + 2                                          # label
        if following == "=" and previous in ("(", ","):
            return i + 2                                          # named argument
        if self.is_infix(c, i) and self.left_operand(c, i):
            self.add_ref(token, name, "INFIX", scope, self.receiver_chain(c, i + 1),
                         [(None, self.type_hint(c, i + 1, self.operand_end(c, i + 1)))])
            return i + 1
        chain = self.receiver_chain(c, i) if previous in (".", "?.") else None
        if previous == "::":
            chain = None
            if c.is_name(i - 2):
                chain = [(c.text(i - 2), False)]
            elif c.text(i - 2) == "this":
                chain = [("this", False)]
            self.add_ref(token, name, "FUNCTION_REFERENCE", scope, chain)
            return i + 1
        j = i + 1
        if following == "<" and (end := c.generic_end(j)) is not None \
                and c.text(end + 1) in ("(", "{", "::", "."):
            k = j + 1
            while k < end:
                if c.is_name(k):
                    k, _ = self.parse_type(c, k, scope)
                else:
                    k += 1
            j = end + 1
        if c.text(j) == "(" and not c.tokens[j].nl_before:
            self.add_ref(token, name, "CALL", scope, chain, self.call_args(c, j))
        elif c.text(j) == "{" and not c.tokens[j].nl_before and not self.is_header_brace(c, i):
            self.add_ref(token, name, "CALL", scope, chain, [(None, None)])
        elif c.text(j) in ASSIGN or c.text(j) in ("++", "--") or previous in ("++", "--"):
            self.add_ref(token, name, "PROPERTY_WRITE", scope, chain)
        else:
            self.add_ref(token, name, "READ", scope, chain)
        return j

    @staticmethod
    def ends_operand(c, i):
        if i < 0:
            return False
        token = c.tokens[i]
        return token.kind in ("number", "string", "char") or c.text(i) in (")", "]", "this") or c.is_name(i)

    def is_infix(self, c, i):
        """'left name right' on one line."""
        if i < 1 or i + 1 >= len(c.tokens) or c.tokens[i].nl_before or c.tokens[i + 1].nl_before:
            return False
        following = c.tokens[i + 1]
        starts = following.kind in ("number", "string", "char") or c.is_name(i + 1) or c.text(i + 1) == "this"
        if not starts or not self.ends_operand(c, i - 1):
            return False
        if c.text(i - 1) == ")":
            opening = c.match[i - 1]
            return c.text(opening - 1) not in ("if", "while", "for", "when")
        return True

    @staticmethod
    def operand_end(c, i):
        j = i + 1
        while c.text(j) in (".", "?.") and c.is_name(j + 1):
            j += 2
        return c.match[j] + 1 if c.text(j) == "(" else j

    def left_operand(self, c, i):
        """Receiver chain ending right before the operator at i, only when the operator
        is the first one of its expression (so precedence cannot mislead)."""
        if not self.ends_operand(c, i - 1) or c.text(i - 1) == "]":
            return None
        j = i - 1
        while True:
            j = c.match[j] - 1 if c.text(j) == ")" else j
            if c.text(j - 1) not in (".", "?."):
                break
            j -= 2
        boundary = j == 0 or c.tokens[j].nl_before or c.text(j - 1) in (
            "=", "(", ",", "{", "->", "return", ";", "&&", "||")
        chain = self.receiver_chain(c, i + 1)
        return chain if boundary and chain != [None] else None

    def operator_use(self, c, i, scope):
        """a + b, a[i], a in b, -a. Recorded quietly: only project operators are reported."""
        token, word = c.tokens[i], c.text(i)
        binary = {"+": "plus", "-": "minus", "*": "times", "/": "div", "%": "rem", "..": "rangeTo",
                  "..<": "rangeUntil", "<": "compareTo", ">": "compareTo", "<=": "compareTo",
                  ">=": "compareTo", "+=": "plusAssign", "-=": "minusAssign", "*=": "timesAssign",
                  "/=": "divAssign"}
        if word in binary and i + 1 < len(c.tokens):
            chain = self.left_operand(c, i)
            hint = [(None, self.type_hint(c, i + 1, self.operand_end(c, i + 1)))]
            if chain:
                self.add_ref(token, binary[word], "OPERATOR", scope, chain, hint)
            elif word == "-" and not self.ends_operand(c, i - 1) and c.is_name(i + 1):
                self.add_ref(token, "unaryMinus", "OPERATOR", scope, [(c.text(i + 1), False)], [])
        elif word == "[" and self.ends_operand(c, i - 1) and not token.nl_before:
            chain, close = self.receiver_chain(c, i + 1), c.match[i]
            if chain != [None]:
                name = "set" if c.text(close + 1) == "=" else "get"
                self.add_ref(token, name, "OPERATOR", scope, chain)
        elif word == "in" and c.is_name(i + 1) and self.ends_operand(c, i - 1):
            end = self.operand_end(c, i + 1)
            self.add_ref(token, "contains", "OPERATOR", scope, self.receiver_chain(c, end + 1),
                         [(None, self.type_hint(c, i - 1, i))])

    @staticmethod
    def is_header_brace(c, i):
        """True in 'for (x in items) {' style positions where '{' is not a trailing lambda."""
        return c.text(i - 1) in ("in", "is", "else") and c.text(i - 2) != "."
