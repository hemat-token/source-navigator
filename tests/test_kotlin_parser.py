import pytest

from source_navigator.parsers.base import ParseError


def kinds(analyze, source):
    return {(s.name, s.kind) for s in analyze(source).models[0].symbols}


def test_declaration_kinds(analyze):
    source = """
abstract class A
data class B(val x: Int)
sealed class C
sealed interface D
annotation class E
@JvmInline value class F(val v: String)
enum class G { H, I; }
object J
class K { companion object }
interface L
typealias M = List<Int>
const val N = 1
fun String.o() = 1
val String.p: Int get() = 1
fun <T : Any> q(t: T) = t
class R { constructor(x: Int) }
"""
    expected = {("A", "ABSTRACT_CLASS"), ("B", "DATA_CLASS"), ("C", "SEALED_CLASS"),
                ("D", "SEALED_INTERFACE"), ("E", "ANNOTATION_CLASS"), ("F", "VALUE_CLASS"),
                ("G", "ENUM_CLASS"), ("H", "ENUM_ENTRY"), ("I", "ENUM_ENTRY"), ("J", "OBJECT"),
                ("Companion", "COMPANION_OBJECT"), ("L", "INTERFACE"), ("M", "TYPEALIAS"),
                ("N", "CONSTANT"), ("o", "EXTENSION_FUNCTION"), ("p", "EXTENSION_PROPERTY"),
                ("q", "FUNCTION"), ("R", "CONSTRUCTOR"), ("x", "PROPERTY")}
    assert expected <= kinds(analyze, source)


def test_names_in_strings_and_comments_are_not_references(analyze):
    result = analyze('''fun go() {}
fun main() {
    val a = "go()"
    val b = """go()"""
    // go()
    /* outer /* go() */ go() */
    val c = 'g'
}
''')
    assert result.uses("go") == []


def test_template_expressions_are_references(analyze):
    result = analyze('fun go() = 1\nfun main() {\n    println("a ${go()} b")\n}\n')
    assert result.uses("go") == [("A.kt", 3, "CALL")]


@pytest.mark.parametrize("source", ["fun a( {", 'val a = "open', "/* open", "fun a() }"])
def test_malformed_source_is_rejected(analyze, source):
    with pytest.raises(ParseError):
        analyze(source)
