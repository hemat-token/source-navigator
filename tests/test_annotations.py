from source_navigator.annotator.insertion import strip_navigation
from source_navigator.parsers.registry import get_parser
from conftest import write

SOURCE = '''#!/usr/bin/env kotlin
fun target() = 1

/** KDoc stays attached. */
@Deprecated("x")
fun documented(v: Int = target()) {
    // my comment
    val s = """
        ${target()}
    """
}
'''


def annotated(tmp_path, cli, text, name="Main.kt"):
    source = write(tmp_path / "src", {name: text})
    assert cli(source, "--quiet") == 0
    return (tmp_path / "src_annotated" / name).read_bytes().decode()


def test_placement_and_reversibility(tmp_path, cli):
    out = annotated(tmp_path, cli, SOURCE)
    assert out.startswith("#!/usr/bin/env kotlin\n")
    assert '/** KDoc stays attached. */\n@Deprecated("x")\nfun documented' in out
    assert 'val s = """\n        ${target()}\n    """' in out
    assert "// my comment" in out
    assert strip_navigation(out, get_parser("kotlin")) == SOURCE


def test_crlf_bom_and_no_final_newline(tmp_path, cli):
    text = "\ufefffun a() {}\r\nfun main() {\r\n    a()\r\n}"
    out = annotated(tmp_path, cli, text)
    assert out.startswith("\ufeff//")
    assert "\n" not in out.replace("\r\n", "")
    assert strip_navigation(out, get_parser("kotlin")) == text


def test_marker_inside_raw_string_is_not_removed(analyze):
    text = 'val s = """\n// SOURCE NAVIGATION [sn]\nx\n// END SOURCE NAVIGATION [sn]\n"""\n'
    assert strip_navigation(text, get_parser("kotlin")) == text


def test_running_twice_does_not_duplicate(tmp_path, cli):
    first = annotated(tmp_path, cli, SOURCE)
    assert cli(tmp_path / "src_annotated", "--quiet") == 0
    again = (tmp_path / "src_annotated_annotated" / "Main.kt").read_bytes().decode()
    assert again == first


def test_block_goes_above_annotations_of_the_declaration(tmp_path, cli):
    text = "annotation class Mark\nclass A\n@Mark\nfun f(a: A) {}\n"
    out = annotated(tmp_path, cli, text)
    assert "@Mark\nfun f(a: A) {}" in out
