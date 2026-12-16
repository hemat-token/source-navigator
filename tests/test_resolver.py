def test_simple_function_and_unused(analyze):
    result = analyze("fun a() {}\nfun unused() {}\nfun main() {\n    a()\n}\n")
    assert result.uses("a") == [("A.kt", 4, "CALL")]
    assert result.uses("unused") == []


def test_overloads_by_type_and_count(analyze):
    result = analyze("""fun f(x: Int) {}
fun f(x: String) {}
fun f(x: Int, y: Int) {}
fun main() {
    f(1)
    f("s")
    f(1, 2)
}
""")
    assert result.targets("f") == [("A.kt", 1), ("A.kt", 2), ("A.kt", 3)]


def test_ambiguous_overload_is_not_guessed(analyze):
    result = analyze("fun f(x: Int) {}\nfun f(x: String) {}\nfun main() {\n    f(unknown())\n}\n")
    assert result.targets("f") == []
    assert result.status("f") == ["AMBIGUOUS"]


def test_unknown_receiver_is_ambiguous(analyze):
    result = analyze("class A { fun run2() {} }\nfun main() {\n    mystery { x -> x.run2() }\n}\n")
    assert result.targets("run2") == []
    assert result.status("run2") == ["AMBIGUOUS"]


def test_call_to_undeclared_function_is_a_library_value(analyze):
    result = analyze("class A { fun run2() {} }\nfun main() {\n    mystery().run2()\n}\n")
    assert result.status("run2") == ["EXTERNAL"]


def test_nested_class_companion_and_enum(analyze):
    result = analyze("""class Outer {
    class Inner { fun hi() {} }
    companion object { fun make() = Outer() }
}
enum class Color { RED }
fun main() {
    Outer.Inner().hi()
    Outer.make()
    val c = Color.RED
}
""")
    assert result.targets("hi") == [("A.kt", 2)]
    assert result.targets("make") == [("A.kt", 3)]
    assert result.uses("RED") == [("A.kt", 9, "ENUM_REFERENCE")]


def test_interface_inheritance_override_and_constructors(analyze):
    result = analyze("""interface Shape { fun area(): Int }
open class Base
class Square(val s: Int) : Base(), Shape {
    constructor() : this(1)
    override fun area() = s * s
}
data class P(val x: Int)
fun main() {
    Square(2)
    Square()
    P(x = 1).x
}
""")
    assert result.uses("Shape", "IMPLEMENTATION") == [("A.kt", 3, "IMPLEMENTATION")]
    assert result.uses("Base", "INHERITANCE") == [("A.kt", 3, "INHERITANCE")]
    assert result.uses("area", "OVERRIDE") == [("A.kt", 5, "OVERRIDE")]
    assert [t for t in result.targets("Square")] == [("A.kt", 3), ("A.kt", 4)]
    assert result.uses("x", "PROPERTY_READ") == [("A.kt", 11, "PROPERTY_READ")]


def test_extensions_generics_lambdas_references_multiline(analyze):
    result = analyze("""class Box<T>(val item: T)
fun Box<Int>.twice() = 2
val Box<Int>.half: Int get() = 1
fun <T> id(t: T) = t
fun inc(i: Int) = i + 1
fun main() {
    val b = Box(1)
    b.twice()
    b.half
    id<Int>(
        1,
    )
    listOf(1).map(::inc)
    run { inc(2) }
}
""")
    assert result.uses("twice") == [("A.kt", 8, "EXTENSION_CALL")]
    assert result.uses("half") == [("A.kt", 9, "EXTENSION_PROPERTY_READ")]
    assert result.uses("id") == [("A.kt", 10, "CALL")]
    assert result.uses("inc") == [("A.kt", 13, "FUNCTION_REFERENCE"), ("A.kt", 14, "CALL")]


def test_same_name_in_packages_and_alias_import(analyze):
    result = analyze({
        "a.kt": "package a\nfun go() {}\n",
        "b.kt": "package b\nfun go() {}\n",
        "c.kt": "package c\nimport b.go as start\nfun main() {\n    start()\n}\n",
        "d.kt": "package a\nfun main() {\n    go()\n}\n",
    })
    assert [(f, t.file) for f, t in
            [(r.file, r.target) for r in result.relationships if r.relation == "CALL"]] == \
        [("c.kt", "b.kt"), ("d.kt", "a.kt")]


def test_external_import_shadows_nothing(analyze):
    result = analyze({"a.kt": "package a\nfun go() {}\n",
                      "b.kt": "package a\nimport other.lib.go\nfun main() {\n    go()\n}\n"})
    assert result.targets("go") == []


def test_local_variable_shadows_property(analyze):
    result = analyze("val size = 1\nfun main() {\n    val size = 2\n    println(size)\n}\n")
    assert result.uses("size") == []


def test_stable_ids_ignore_line_numbers(analyze):
    first = analyze("fun a() {}").models[0].symbols[0].id
    assert analyze("\n\nfun a() {}").models[0].symbols[0].id == first


def test_implicit_this_extension_inside_class(analyze):
    result = analyze("class P {\n    fun use() = letter()\n}\nfun P.letter() = 'a'\n")
    assert result.uses("letter") == [("A.kt", 2, "EXTENSION_CALL")]


def test_expect_actual_prefers_expect_and_finds_actual_only_members(analyze):
    result = analyze({
        "src/commonMain/T.kt": "expect class T {\n    fun a()\n}\n",
        "src/jvmMain/T.kt": "actual class T {\n    actual fun a() {}\n    fun extra() {}\n}\n",
        "src/jvmTest/U.kt": "fun go(t: T) {\n    t.a()\n    t.extra()\n}\n",
    })
    assert result.targets("a") == [("src/commonMain/T.kt", 2)]
    assert result.targets("extra") == [("src/jvmMain/T.kt", 3)]


def test_expect_actual_overloads_are_matched_per_signature(analyze):
    result = analyze({
        "src/commonMain/F.kt": "expect fun f(a: Int)\nexpect fun f(a: String)\n",
        "src/jvmMain/F.kt": "actual fun f(a: Int) {}\nactual fun f(a: String) {}\n",
        "src/commonTest/U.kt": 'fun go() {\n    f(1)\n    f("x")\n}\n',
    })
    assert result.targets("f") == [("src/commonMain/F.kt", 1), ("src/commonMain/F.kt", 2)]


def test_infix_calls(analyze):
    result = analyze("""class V { infix fun dot(o: V) = 1 }
infix fun Int.times2(o: Int) = o
fun main() {
    val a = V()
    val x = a dot V()
    val y = 3 times2 4
    val z = 1 to 2
}
""")
    assert result.uses("dot") == [("A.kt", 5, "INFIX_CALL")]
    assert result.uses("times2") == [("A.kt", 6, "INFIX_CALL")]


def test_operators(analyze):
    result = analyze("""class V {
    operator fun plus(o: V) = V()
    operator fun get(i: Int) = i
    operator fun invoke() = 1
    operator fun contains(i: Int) = true
    operator fun component1() = 1
}
fun main() {
    val a = V()
    val b = a + V()
    a[0]
    a()
    val c = 1 in a
    val (d) = a
    val n = 1 + 2
}
""")
    assert result.uses("plus") == [("A.kt", 10, "OPERATOR_CALL")]
    assert result.uses("get") == [("A.kt", 11, "OPERATOR_CALL")]
    assert [u[1] for u in result.uses("invoke")] == [12]
    assert result.uses("contains") == [("A.kt", 13, "OPERATOR_CALL")]
    assert result.uses("component1") == [("A.kt", 14, "OPERATOR_CALL")]


def test_lambda_parameter_and_it_types(analyze):
    result = analyze("""class U { fun hi() {} }
class Other { fun hi() {} }
fun each(block: (U) -> Unit) {}
fun main(users: List<U>) {
    users.forEach { it.hi() }
    users.map { u -> u.hi() }
    each { it.hi() }
    U().let { it.hi() }
    U().apply { hi() }
    mystery { it.hi() }
}
""")
    assert result.targets("hi") == [("A.kt", 1)] * 5
    assert result.status("hi") == ["AMBIGUOUS"]


def test_generic_and_collection_results(analyze):
    result = analyze("""class U { fun hi() {} }
class Other { fun hi() {} }
class Repo<T> { fun one(): T? = null }
fun <T> id(v: T): T = v
typealias Users = List<U>
fun main(r: Repo<U>, users: Users) {
    r.one()?.hi()
    id(U()).hi()
    users.first().hi()
    listOf(U()).first().hi()
    mutableListOf<U>().filter { true }.first().hi()
}
""")
    assert result.targets("hi") == [("A.kt", 1)] * 5


def test_infix_respects_precedence_and_aliases(analyze):
    result = analyze("""infix fun Int.both(o: Int) = o
typealias Id = Int
fun take(x: Id) {}
fun main() {
    val n: Id = 1
    take(n)
    val a = 1 + 2 both 3
}
""")
    assert result.uses("both") == []
    assert result.uses("take") == [("A.kt", 6, "CALL")]


def test_use_let_and_conversions_keep_types(analyze):
    result = analyze("""class H { fun size(): Long = 1 }
class Opener { fun open(): H = H() }
class Other { fun size(): Long = 2 }
fun take(x: Long) {}
fun take(x: String) {}
fun main(o: Opener) {
    o.open().use { h -> h.size() }
    o.open().takeIf { true }?.size()
    take(1.toLong())
    take("a".toString())
}
""")
    assert result.targets("size") == [("A.kt", 1)] * 2
    assert result.targets("take") == [("A.kt", 4), ("A.kt", 5)]


def test_library_receivers_are_external_not_ambiguous(analyze):
    result = analyze("""class Box { fun toLong() = 1L }
fun main(data: ByteArray) {
    data.size.toLong()
}
""")
    assert result.status("toLong") == ["EXTERNAL"]


def test_generics_over_project_types_stay_ambiguous(analyze):
    result = analyze("""class Box { fun go() = 1 }
class Other { fun go() = 2 }
fun main(items: List<Box>, raw: ByteArray) {
    items.size.go()
    raw.size.go()
}
""")
    assert sorted(result.status("go")) == ["AMBIGUOUS", "EXTERNAL"]


def test_smart_cast_from_is_check(analyze):
    result = analyze("""open class Base
class Child : Base() { val closed = true }
fun check(b: Base) {
    if (b is Child && b.closed) {}
}
""")
    assert result.targets("closed") == [("A.kt", 2)]


def test_argument_type_from_call_chain(analyze):
    result = analyze("""class N { fun big(): Long = 1 }
fun f(x: Int) {}
fun f(x: Long) {}
fun main(n: N) {
    f(n.big())
}
""")
    assert result.targets("f") == [("A.kt", 3)]


def test_extension_on_int_needs_exact_type(analyze):
    result = analyze("""infix fun Int.and(o: Long) = o
fun main(a: Int, b: Long) {
    a and 0xff
    a and b
}
""")
    assert result.uses("and") == [("A.kt", 4, "INFIX_CALL")]


def test_this_inside_a_receiver_lambda_is_not_the_outer_class(analyze):
    result = analyze("""class Sink
class Enc {
    fun encode(s: Sink) {}
    fun encode(s: Int) {}
    fun one(s: Sink) {}
    fun go(write: Sink.() -> Unit) {
        write { encode(this) }
        write { one(this) }
    }
}
""")
    assert result.status("encode") == ["AMBIGUOUS"]       # 'this' is the lambda receiver, not Enc
    assert result.targets("one") == [("A.kt", 5)]          # a single candidate is still bound


def test_for_loop_variable_types(analyze):
    result = analyze("""class U { fun hi() {} }
class Other { fun hi() {} }
fun main(users: List<U>, others: Array<Other>) {
    for (u in users) u.hi()
    for (o in others) {
        o.hi()
    }
}
""")
    assert result.targets("hi") == [("A.kt", 1), ("A.kt", 2)]


def test_initializer_forms(analyze):
    result = analyze("""class U { fun hi() {} }
class Other { fun hi() {} }
fun make(): U? = null
fun main(x: Any) {
    val a = make() ?: U()
    val b = x as U
    val c = U().apply { }
    val d = make()!!
    a.hi(); b.hi(); c.hi(); d.hi()
    (x as U).hi()
}
""")
    assert result.targets("hi") == [("A.kt", 1)] * 5


def test_heads_declared_nowhere_are_library_values(analyze):
    result = analyze("""class Seg { fun limit() = 1 }
fun main() {
    val bb = java.nio.ByteBuffer.allocate(4)
    bb.limit()
    System.nanoTime().limit()
}
""")
    assert sorted(result.status("limit")) == ["EXTERNAL", "EXTERNAL"]
