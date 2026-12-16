import errno
import os
import shutil

import pytest

from source_navigator.output import transaction as tx
from conftest import tree


def outputs(project):
    return sorted(p.name for p in project.parent.iterdir())


def test_backups_are_numbered_and_never_removed(project, cli):
    for _ in range(4):
        assert cli(project, "--quiet") == 0
    assert outputs(project) == ["app", "app_annotated", "app_annotated-bak",
                                "app_annotated-bak-2", "app_annotated-bak-3"]


def test_foreign_output_needs_force_and_is_backed_up(project, cli):
    foreign = project.parent / "app_annotated"
    foreign.mkdir()
    (foreign / "mine.txt").write_text("keep")
    assert cli(project, "--quiet") == 2
    assert cli(project, "--quiet", "--force") == 0
    assert (project.parent / "app_annotated-bak" / "mine.txt").read_text() == "keep"


def test_rollback_when_installation_fails(project, cli, monkeypatch):
    assert cli(project, "--quiet") == 0
    previous = tree(project.parent / "app_annotated")
    real = os.rename

    def fail_install(src, dst):
        if ".tmp-" in str(src):
            raise PermissionError("locked")
        real(src, dst)

    monkeypatch.setattr(tx.os, "rename", fail_install)
    assert cli(project, "--quiet") == 5
    assert tree(project.parent / "app_annotated") == previous
    assert outputs(project) == ["app", "app_annotated"]


def test_backup_rename_failure_keeps_target(project, cli, monkeypatch):
    assert cli(project, "--quiet") == 0

    def refuse(src, dst):
        raise PermissionError("cannot rename")

    monkeypatch.setattr(tx.os, "rename", refuse)
    assert cli(project, "--quiet") == 5
    assert outputs(project) == ["app", "app_annotated"]


@pytest.mark.parametrize("error,code", [
    (OSError(errno.ENOSPC, "disk full"), 5),
    (PermissionError("denied"), 5),
    (KeyboardInterrupt(), 1),
])
def test_copy_failure_leaves_everything_intact(project, cli, monkeypatch, error, code):
    assert cli(project, "--quiet") == 0
    before, previous = tree(project), tree(project.parent / "app_annotated")

    def boom(*args, **kwargs):
        raise error

    monkeypatch.setattr(shutil, "copy2", boom)
    assert cli(project, "--quiet") == code
    assert tree(project) == before
    assert tree(project.parent / "app_annotated") == previous
    assert outputs(project) == ["app", "app_annotated"]


def test_interrupt_between_the_two_renames(project, cli, monkeypatch):
    assert cli(project, "--quiet") == 0
    real = os.rename

    def interrupt(src, dst):
        if ".tmp-" in str(src):
            raise KeyboardInterrupt
        real(src, dst)

    monkeypatch.setattr(tx.os, "rename", interrupt)
    assert cli(project, "--quiet") == 1
    assert outputs(project) == ["app", "app_annotated"]
