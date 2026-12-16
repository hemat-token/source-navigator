from ..config import UsageError


def get_parser(language: str):
    if language == "kotlin":
        from .kotlin.parser import KotlinParser
        return KotlinParser()
    raise UsageError(f"Unsupported language: {language} (supported: kotlin)")
