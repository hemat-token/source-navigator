import json

import pytest

from source_navigator.output import builder
from conftest import tree, write


def test_source_untouched_and_all_files_copied(project, cli):
    before = tree(project)
    assert cli(project, "--quiet") == 0
    out = project.parent / "app_annotated"
    assert tree(project) == before
    after = tree(out)
    assert set(after) - set(before) == {"SOURCE_NAVIGATION_REPORT.md", "SOURCE_NAVIGATION_REPORT.json",
                                        "SOURCE_NAVIGATION_MANIFEST.json"}
    assert after["assets/logo.bin"] == before["assets/logo.bin"]
    report = json.loads(after["SOURCE_NAVIGATION_REPORT.json"])
    assert report["integrity"]["status"] == "PASSED" and report["summary"]["calls"] == 1


@pytest.mark.parametrize("output", [".", "inside", ".."])
def test_dangerous_output_paths_are_refused(project, cli, output):
    assert cli(project, "--output", project / output, "--quiet") == 2


def test_source_changed_during_run_fails(project, cli, monkeypatch):
    real = builder.annotate

    def modify(*args):
        real(*args)
        (project / "README.md").write_text("changed")

    monkeypatch.setattr(builder, "annotate", modify)
    assert cli(project, "--quiet") == 4
    assert not (project.parent / "app_annotated").exists()


def test_dry_run_writes_nothing(project, cli):
    assert cli(project, "--dry-run") == 0
    assert list(project.parent.iterdir()) == [project]


def test_report_only_and_no_annotations(project, cli, tmp_path):
    assert cli(project, "--report-only", "--output", tmp_path / "r", "--quiet") == 0
    assert len(tree(tmp_path / "r")) == 3
    assert cli(project, "--no-annotations", "--output", tmp_path / "n", "--quiet") == 0
    assert (tmp_path / "n/src/Main.kt").read_bytes() == (project / "src/Main.kt").read_bytes()


def test_bad_file_is_reported_and_copied_unchanged(tmp_path, cli):
    write(tmp_path / "p", {"ok.kt": "fun a() {}\n", "bad.kt": "fun (", "latin.kt": b"// \xff\n"})
    assert cli(tmp_path / "p", "--quiet") == 0
    out = tmp_path / "p_annotated"
    assert (out / "bad.kt").read_text(encoding="utf-8") == "fun ("
    report = json.loads((out / "SOURCE_NAVIGATION_REPORT.json").read_text(encoding="utf-8"))
    assert sorted(report["parse_failures"]) == ["bad.kt", "latin.kt"]


def test_no_analyzable_files_is_an_analysis_error(tmp_path, cli):
    write(tmp_path / "p", {"a.txt": "x"})
    assert cli(tmp_path / "p", "--quiet") == 3


def test_user_file_with_report_name_is_protected(project, cli):
    (project / "SOURCE_NAVIGATION_REPORT.md").write_text("mine")
    assert cli(project, "--quiet") == 2
