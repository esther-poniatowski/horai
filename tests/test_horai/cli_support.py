"""Support of the tests of the command line: a copy of plan A, a fixed current moment, and the run
of a command on the copy."""

from __future__ import annotations

import shutil
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import pytest
from typer.testing import CliRunner, Result

from horai import cli
from horai.cli import app, events, marks, reports

runner = CliRunner()
PLAN_A = Path(__file__).parents[1] / "fixtures" / "plans" / "tracking"
PARIS = ZoneInfo("Europe/Paris")
NOW = datetime(2026, 12, 31, 12, 0, tzinfo=PARIS)
"""The current moment of the commands, a Thursday, whose week runs from 2026-12-28 to 2027-01-03."""


def copy_plan_a(tmp_path: Path) -> Path:
    """Copy plan A beside an empty folder `repo1`, the second root of its configuration."""
    target = tmp_path / "tracking"
    shutil.copytree(PLAN_A, target)
    (tmp_path / "repo1").mkdir()
    return target


def freeze(monkeypatch: pytest.MonkeyPatch, moment: datetime = NOW) -> None:
    """Make every command read `moment` as the current moment."""
    for module in (cli, marks, events, reports):
        monkeypatch.setattr(module, "current_moment", lambda configuration: moment)


def run(plan: Path, *arguments: str) -> Result:
    """Run one command of horai on the plan `plan`."""
    return runner.invoke(app, [*arguments, "--root", str(plan)])


def edit(path: Path, old: str, new: str) -> None:
    """Replace the one occurrence of `old` by `new` in the file `path`."""
    text = path.read_text()
    assert text.count(old) == 1, old
    path.write_text(text.replace(old, new))


def snapshot(folder: Path) -> dict[str, bytes]:
    """Return the bytes of every file under `folder`, keyed by its path relative to `folder`."""
    return {
        str(path.relative_to(folder)): path.read_bytes()
        for path in sorted(folder.rglob("*"))
        if path.is_file()
    }


def changed(before: dict[str, bytes], after: dict[str, bytes]) -> set[str]:
    """Return the files that differ between two snapshots, the added and the removed included."""
    return {name for name in before.keys() | after.keys() if before.get(name) != after.get(name)}
