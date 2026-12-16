"""Plugin contract for languages."""
from abc import ABC, abstractmethod


class ParseError(Exception):
    pass


class LanguageParser(ABC):
    name: str
    extensions: tuple
    line_comment: str

    @abstractmethod
    def parse(self, path: str, text: str):
        """Return a FileModel or raise ParseError."""

    @abstractmethod
    def lex(self, text: str) -> list:
        """Return tokens with kind, text, line and end_line (comments included)."""

    @abstractmethod
    def resolve(self, models: list):
        """Return (list of Relationship, list of Unresolved)."""
