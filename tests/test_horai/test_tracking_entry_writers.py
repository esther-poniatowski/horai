"""Tests of the writers of the lists `entries`: the clock writer and the writer of the inbox, with
the validation, the guard against a concurrent edit and the replacement that they share."""

from __future__ import annotations

import os
import shutil
from collections.abc import Callable
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import pytest
import yaml
from anagraphe_read import Target

from horai.tracking.io import writing
from horai.tracking.io.capture_writer import append_inbox_entry
from horai.tracking.io.clock_writer import append_clock_entry
from horai.tracking.io.schemas import SchemaSet
from horai.tracking.io.writing import FileChangedError, InvalidResultError, LayoutError
from horai.tracking.io.yaml_loader import load_yaml
from horai.tracking.records.clock import ClockEntry, ClockEvent

PLAN_A = Path(__file__).parents[1] / "fixtures" / "plans" / "tracking"
PARIS = ZoneInfo("Europe/Paris")
START = ClockEntry(
    at=datetime(2026, 12, 31, 9, 0, tzinfo=PARIS), event=ClockEvent.START, task=Target(id="x")
)
START_LINE = "  - {at: 2026-12-31T09:00+01:00, event: start, task: {id: x}}\n"


@pytest.fixture(name="plan")
def fixture_plan(tmp_path: Path) -> Path:
    """A copy of plan A, whose files the tests change."""
    target = tmp_path / "tracking"
    shutil.copytree(PLAN_A, target)
    return target


def _temporaries(folder: Path) -> list[Path]:
    """Return the temporary files of a writer left in `folder`."""
    return sorted(folder.glob(".*.tmp"))


def _umask() -> int:
    """Return the umask of the process, which has no reader of its own."""
    umask = os.umask(0)
    os.umask(umask)
    return umask


def _edit_before_the_rename(monkeypatch: pytest.MonkeyPatch, path: Path, concurrent: str) -> None:
    """Make every writer save `concurrent` in `path` after its read, as an editor would, just
    before it writes its temporary file."""
    write_temporary = writing._write_temporary

    def edit_then_write(descriptor: int, text: str) -> None:
        path.write_text(concurrent, encoding="utf-8")
        write_temporary(descriptor, text)

    monkeypatch.setattr(writing, "_write_temporary", edit_then_write)


# --- Clock writer --------------------------------------------------------------------------------


def test_clock_writer_refuses_a_result_that_fails_its_schema(
    plan: Path, schemas: SchemaSet
) -> None:
    """An entry of the clock log that fails its schema makes the result fail too: the writer
    refuses it, and the file is left unchanged."""
    path = plan / "log" / "clock" / "2026-12.yml"
    path.write_text(path.read_text() + "  - {at: 2026-12-30T10:00+01:00, event: pause}\n")
    before = path.read_bytes()
    with pytest.raises(InvalidResultError, match="horai:clock-log@1"):
        append_clock_entry(plan, START, schemas=schemas)
    assert path.read_bytes() == before and not _temporaries(path.parent)


def test_clock_writer_appends_one_line_and_keeps_the_permissions(
    plan: Path, schemas: SchemaSet
) -> None:
    """The entry is one line after the last entry, and the file keeps its permissions."""
    path = plan / "log" / "clock" / "2026-12.yml"
    path.chmod(0o640)
    before = path.read_text()
    assert append_clock_entry(plan, START, schemas=schemas) == path
    assert path.read_text() == before + START_LINE
    assert path.stat().st_mode & 0o777 == 0o640


@pytest.mark.parametrize("existing", [True, False], ids=["changed", "created"])
def test_clock_writer_refuses_a_file_changed_since_its_read(
    plan: Path, schemas: SchemaSet, monkeypatch: pytest.MonkeyPatch, existing: bool
) -> None:
    """A clock log changed after its read, or created after the writer found it absent, is left
    as the concurrent edit saved it, and no temporary file remains."""
    month = "2026-12" if existing else "2027-01"
    path = plan / "log" / "clock" / f"{month}.yml"
    concurrent = f"_schema: horai:clock-log@1\nmonth: {month}\nentries: []\n"
    _edit_before_the_rename(monkeypatch, path, concurrent)
    stop = ClockEntry(at=datetime(2027, 1, 4, tzinfo=PARIS), event=ClockEvent.STOP)
    entry = START if existing else stop
    with pytest.raises(FileChangedError, match="since it was read"):
        append_clock_entry(plan, entry, schemas=schemas)
    assert path.read_text() == concurrent and not _temporaries(path.parent)


def test_clock_writer_refuses_a_file_removed_since_its_read(
    plan: Path, schemas: SchemaSet, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A clock log removed after its read draws the refusal of a changed file, the writer
    creates no file in its place, and no temporary file remains."""
    path = plan / "log" / "clock" / "2026-12.yml"
    write_temporary = writing._write_temporary

    def remove_then_write(descriptor: int, text: str) -> None:
        path.unlink()
        write_temporary(descriptor, text)

    monkeypatch.setattr(writing, "_write_temporary", remove_then_write)
    with pytest.raises(FileChangedError, match="removed since it was read"):
        append_clock_entry(plan, START, schemas=schemas)
    assert not path.exists() and not _temporaries(path.parent)


def test_failed_rename_removes_the_temporary_file(
    plan: Path, schemas: SchemaSet, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A failure of the rename leaves the file unchanged and removes the temporary file."""
    path = plan / "log" / "clock" / "2026-12.yml"
    before = path.read_bytes()

    def fail(source: str, target: Path) -> None:
        raise OSError(f"cannot rename {source} to {target}")

    monkeypatch.setattr(os, "replace", fail)
    with pytest.raises(OSError, match="cannot rename"):
        append_clock_entry(plan, START, schemas=schemas)
    assert path.read_bytes() == before and not _temporaries(path.parent)


@pytest.mark.parametrize(("umask", "mode"), [(0o022, 0o644), (0o077, 0o600), (0o002, 0o664)])
def test_new_clock_file_takes_the_permissions_of_the_umask(
    plan: Path, schemas: SchemaSet, umask: int, mode: int
) -> None:
    """A clock file that the writer creates takes the permissions that the umask gives to a new
    file, and not the permissions of the temporary file, readable by its owner alone."""
    stop = ClockEntry(at=datetime(2027, 1, 4, tzinfo=PARIS), event=ClockEvent.STOP)
    previous = os.umask(umask)
    try:
        path = append_clock_entry(plan, stop, schemas=schemas)
    finally:
        os.umask(previous)
    assert path.name == "2027-01.yml"
    assert path.stat().st_mode & 0o777 == mode


# --- Writer of the inbox -------------------------------------------------------------------------


def test_inbox_is_created_with_its_schema(tmp_path: Path, schemas: SchemaSet) -> None:
    """An absent inbox is created with its key `_schema` and its one entry."""
    path = append_inbox_entry(tmp_path, "Answer the mail of the editor", schemas=schemas)
    assert path == tmp_path / "capture" / "inbox.yml"
    assert path.read_text() == (
        "_schema: horai:inbox@1\nentries:\n  - Answer the mail of the editor\n"
    )
    assert path.stat().st_mode & 0o777 == 0o666 & ~_umask()
    assert not _temporaries(path.parent)


def test_inbox_with_entries_receives_one_line(plan: Path, schemas: SchemaSet) -> None:
    """An entry is appended as one line after the entries, and the other lines stay as written."""
    path = plan / "capture" / "inbox.yml"
    before = path.read_text()
    append_inbox_entry(plan, "Book the room", schemas=schemas)
    assert path.read_text() == before + "  - Book the room\n"


def test_empty_inbox_becomes_a_block_list(plan: Path, schemas: SchemaSet) -> None:
    """An inbox whose list is `entries: []` becomes a block list of one entry."""
    path = plan / "capture" / "inbox.yml"
    path.write_text("_schema: horai:inbox@1\n# emptied at the week planning\nentries: []\n")
    append_inbox_entry(plan, "Book the room", schemas=schemas)
    assert path.read_text() == (
        "_schema: horai:inbox@1\n# emptied at the week planning\nentries:\n  - Book the room\n"
    )


@pytest.mark.parametrize(
    ("text", "written"),
    [
        ("Call Ana", "Call Ana"),
        ("Ask the editor: which date?", "'Ask the editor: which date?'"),
        ("Fix the defect #12", "'Fix the defect #12'"),
        ("- a dash first", "'- a dash first'"),
        ("{not a mapping}", "'{not a mapping}'"),
        ("[not a list]", "'[not a list]'"),
        ("yes", "'yes'"),
        ("null", "'null'"),
        ("2026-12-01", "2026-12-01"),
        ("2026-12-31 10:00:00", "'2026-12-31 10:00:00'"),
        ("on", "'on'"),
        ("10:00", "'10:00'"),
        ("42", "'42'"),
        ("y", "'y'"),
        ("Call Ana, then Bob", "Call Ana, then Bob"),
        ("it's the editor's turn: reply", "'it''s the editor''s turn: reply'"),
        ("  indented", "'  indented'"),
        ("tab\there", "'tab\there'"),
        ("line\u2028break", '"line\\u2028break"'),
    ],
)
def test_text_of_an_entry_reads_back_as_the_same_string(
    plan: Path, schemas: SchemaSet, text: str, written: str
) -> None:
    """The text is written plain when every reader reads the plain form alike, a comma included,
    since the entry lies in a block list, and quoted otherwise. It reads back as the same string
    through the reader of `tracking`, and as the same text through PyYAML, which reads a day as a
    date whose ISO form is that day."""
    path = plan / "capture" / "inbox.yml"
    before = path.read_text()
    append_inbox_entry(plan, text, schemas=schemas)
    after = path.read_text()
    assert after == before + f"  - {written}\n"
    assert load_yaml(after)["entries"][-1] == text
    reading = yaml.safe_load(after)["entries"][-1]
    assert (reading.isoformat() if isinstance(reading, date) else reading) == text


def _other_key_last(path: Path) -> None:
    """Move the key `_schema` after the list `entries`."""
    path.write_text("entries:\n  - Answer the mail of the editor\n_schema: horai:inbox@1\n")


def _invalid_entry(path: Path) -> None:
    """Add an entry that is a mapping, not a line of text."""
    path.write_text(path.read_text() + "  - {text: a mapping}\n")


@pytest.mark.parametrize(
    ("change", "text", "refusal"),
    [
        (_other_key_last, "Book the room", (LayoutError, "must be the last key")),
        (_invalid_entry, "Book the room", (InvalidResultError, "horai:inbox@1")),
        (None, "two\nlines", (InvalidResultError, "one line of text")),
        (None, "", (InvalidResultError, "one line of text")),
    ],
    ids=["entries-not-last", "invalid-entry", "line-break", "empty-text"],
)
def test_refused_entry_leaves_the_inbox_unchanged(
    plan: Path,
    schemas: SchemaSet,
    change: Callable[[Path], None] | None,
    text: str,
    refusal: tuple[type[Exception], str],
) -> None:
    """An inbox that does not end with its entries, a result that fails the schema, and a text
    that is not one line are refused, and the inbox is left unchanged."""
    path = plan / "capture" / "inbox.yml"
    if change is not None:
        change(path)
    before = path.read_bytes()
    error, message = refusal
    with pytest.raises(error, match=message):
        append_inbox_entry(plan, text, schemas=schemas)
    assert path.read_bytes() == before and not _temporaries(path.parent)


@pytest.mark.parametrize("existing", [True, False], ids=["changed", "created"])
def test_inbox_writer_refuses_a_file_changed_since_its_read(
    plan: Path, schemas: SchemaSet, monkeypatch: pytest.MonkeyPatch, existing: bool
) -> None:
    """An inbox changed after its read, or created after the writer found it absent, is left as
    the concurrent edit saved it, and no temporary file remains."""
    path = plan / "capture" / "inbox.yml"
    if not existing:
        path.unlink()
    concurrent = "_schema: horai:inbox@1\nentries:\n  - Saved in an editor\n"
    _edit_before_the_rename(monkeypatch, path, concurrent)
    with pytest.raises(FileChangedError, match="since it was read"):
        append_inbox_entry(plan, "Book the room", schemas=schemas)
    assert path.read_text() == concurrent and not _temporaries(path.parent)
