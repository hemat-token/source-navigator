"""Kotlin tokenizer: comments (nested), strings with templates, raw strings, chars."""
from bisect import bisect_right
from dataclasses import dataclass, field

from ..base import ParseError

PUNCT = (
    "===", "!==", "..<", "?.", "?:", "::", "->", "..", "==", "!=", "<=", ">=",
    "&&", "||", "+=", "-=", "*=", "/=", "%=", "++", "--", "!!",
)


@dataclass
class Token:
    kind: str          # ident, number, string, char, punct, comment
    text: str
    start: int
    end: int
    line: int
    col: int
    end_line: int
    nl_before: bool = False
    inner: list = field(default_factory=list)   # template expressions of a string


class Lexer:
    def __init__(self, text: str):
        self.text = text
        self.newlines = [i for i, c in enumerate(text) if c == "\n"]

    def _token(self, kind, start, end, inner=None):
        line = bisect_right(self.newlines, start - 1) + 1
        end_line = bisect_right(self.newlines, end - 2) + 1
        column = start - (self.newlines[line - 2] if line > 1 else -1)
        return Token(kind, self.text[start:end], start, end, line, column, end_line, inner=inner or [])

    def tokens(self) -> list:
        result, _ = self._code(0, in_template=False)
        return result

    def _code(self, i, in_template):
        text, size, out, depth = self.text, len(self.text), [], 0
        newline = False
        if i == 0 and text.lstrip("\ufeff").startswith("#!"):   # script shebang
            end = text.find("\n")
            i = size if end < 0 else end
            out.append(self._token("comment", 0, i))

        def emit(token):
            nonlocal newline
            if token.kind != "comment":
                token.nl_before, newline = newline, False
            out.append(token)

        while i < size:
            c = text[i]
            if c.isspace() or c == "\ufeff":
                newline = newline or c == "\n"
                i += 1
            elif text.startswith("//", i):
                end = text.find("\n", i)
                end = size if end < 0 else end
                emit(self._token("comment", i, end))
                i = end
            elif text.startswith("/*", i):
                end = self._block_comment(i)
                emit(self._token("comment", i, end))
                newline = newline or "\n" in text[i:end]
                i = end
            elif c == '"':
                end, inner = self._string(i)
                emit(self._token("string", i, end, inner))
                i = end
            elif c == "'":
                j = i + 1
                while j < size and text[j] not in "'\n":
                    j += 2 if text[j] == "\\" else 1
                if j >= size or text[j] != "'":
                    raise ParseError("unterminated character literal")
                emit(self._token("char", i, j + 1))
                i = j + 1
            elif c == "`":
                end = text.find("`", i + 1)
                if end < 0:
                    raise ParseError("unterminated backtick identifier")
                token = self._token("ident", i, end + 1)
                token.text = token.text[1:-1]
                emit(token)
                i = end + 1
            elif c.isalpha() or c == "_":
                j = i + 1
                while j < size and (text[j].isalnum() or text[j] == "_"):
                    j += 1
                emit(self._token("ident", i, j))
                i = j
            elif c.isdigit():
                j = i + 1
                while j < size and (text[j].isalnum() or text[j] == "_"
                                    or (text[j] == "." and j + 1 < size and text[j + 1].isdigit())):
                    j += 1
                emit(self._token("number", i, j))
                i = j
            else:
                if c == "{":
                    depth += 1
                elif c == "}":
                    if in_template and depth == 0:
                        return out, i + 1
                    depth -= 1
                op = next((p for p in PUNCT if text.startswith(p, i)), c)
                emit(self._token("punct", i, i + len(op)))
                i += len(op)
        if in_template:
            raise ParseError("unterminated string template")
        return out, i

    def _block_comment(self, i):
        depth, size = 0, len(self.text)
        while i < size:
            if self.text.startswith("/*", i):
                depth, i = depth + 1, i + 2
            elif self.text.startswith("*/", i):
                depth, i = depth - 1, i + 2
                if depth == 0:
                    return i
            else:
                i += 1
        raise ParseError("unterminated block comment")

    def _string(self, i):
        text, size, inner = self.text, len(self.text), []
        raw = text.startswith('"""', i)
        i += 3 if raw else 1
        while i < size:
            c = text[i]
            if raw and text.startswith('"""', i):
                while i < size and text[i] == '"':
                    i += 1
                return i, inner
            if not raw and c == '"':
                return i + 1, inner
            if not raw and c == "\n":
                break
            if not raw and c == "\\":
                i += 2
                continue
            if text.startswith("${", i):
                tokens, i = self._code(i + 2, in_template=True)
                inner.append([t for t in tokens if t.kind != "comment"])
                continue
            if c == "$" and i + 1 < size and (text[i + 1].isalpha() or text[i + 1] == "_"):
                j = i + 2
                while j < size and (text[j].isalnum() or text[j] == "_"):
                    j += 1
                inner.append([self._token("ident", i + 1, j)])
                i = j
                continue
            i += 1
        raise ParseError("unterminated string literal")
