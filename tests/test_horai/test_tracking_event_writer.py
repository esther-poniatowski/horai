"""Tests of the writer of events: one event appended to a task, a work package or a record of
output, every other line of the file kept byte for byte, and the refusals that leave the file
unchanged."""

from __future__ import annotations

import re
import shutil
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pytest

from horai.tracking.io import event_writer, writing
from horai.tracking.io.event_writer import append_event
from horai.tracking.io.schemas import SchemaSet
from horai.tracking.io.writing import (
    FileChangedError,
    InvalidResultError,
    LayoutError,
    RecordNotFoundError,
    WriteRefused,
)
from horai.tracking.io.yaml_loader import load_yaml
from horai.tracking.formats import Family

PLAN_A = Path(__file__).parents[1] / "fixtures" / "plans" / "tracking"
COMPLETED = {"event": "completed", "on": "2026-12-31"}
COMPLETED_LINE = "{event: completed, 'on': 2026-12-31}"


@dataclass(frozen=True)
class Call:
    """One call of the writer: the file, relative to the plan, the family and the key of the
    record, and the event."""

    place: str
    family: Family
    key: str
    event: dict[str, Any]


@pytest.fixture(name="plan")
def fixture_plan(tmp_path: Path) -> Path:
    """A copy of plan A, whose files the tests change."""
    target = tmp_path / "tracking"
    shutil.copytree(PLAN_A, target)
    return target


def _after(text: str, anchor: str, added: str) -> str:
    """Return `text` with `added` inserted after the one occurrence of the line `anchor`."""
    assert text.count(anchor) == 1
    return text.replace(anchor, anchor + added)


def _temporaries(folder: Path) -> list[Path]:
    """Return the temporary files of a writer left in `folder`."""
    return sorted(folder.glob(".*.tmp"))


def _append(path: Path, family: Family, key: str, event: dict[str, Any], schemas: SchemaSet) -> str:
    """Append `event` to the record of `family` and `key` in `path`, and return the new text,
    after checking that the event reads back as given and that no temporary file remains."""
    append_event(path, family, key, event, schemas=schemas)
    assert not _temporaries(path.parent)
    return path.read_text(encoding="utf-8")


# --- The forms of a record -----------------------------------------------------------------------


@pytest.mark.parametrize(
    ("family", "key", "anchor"),
    [
        (
            Family.TASK,
            "write-common",
            "          - {event: delegated, 'on': 2026-12-30, by: coder, to: user,"
            " reason: the coder needs a decision}\n",
        ),
        (Family.TASK, "week-planning", "      - {event: reopened, 'on': 2026-12-28}\n"),
        (
            Family.WORK_PACKAGE,
            "horai-schemas",
            "      - {event: committed, 'on': 2026-12-15, by: user, in: 2026-12-15/round}\n",
        ),
    ],
    ids=["task-of-a-work-package", "loose-task", "work-package"],
)
def test_record_of_a_store_receives_one_flow_line(
    plan: Path, schemas: SchemaSet, family: Family, key: str, anchor: str
) -> None:
    """A task nested in a work package, a loose task and a work package receive one line after
    their last event, in the flow style of their siblings, and the other lines stay as written."""
    path = plan / "plan" / "TODO.yml"
    before = path.read_text(encoding="utf-8")
    after = _append(path, family, key, COMPLETED, schemas)
    indent = anchor[: anchor.index("-")]
    assert after == _after(before, anchor, f"{indent}- {COMPLETED_LINE}\n")


@pytest.mark.parametrize(
    ("call", "anchor", "line"),
    [
        (
            Call(
                "plan/deliverables/ctx-geometry.yml", Family.DELIVERABLE, "ctx-geometry", COMPLETED
            ),
            "  - {event: committed, 'on': 2026-11-02, by: user, in: 2026-11-02/season}\n",
            f"  - {COMPLETED_LINE}\n",
        ),
        (
            Call(
                "plan/deliverables/horai.yml",
                Family.DELIVERABLE,
                "horai",
                {"event": "released", "on": "2026-12-31", "at": "2026-12-31T18:00+01:00"},
            ),
            "  - {event: resumed, 'on': 2026-12-01}\n",
            "  - {event: released, 'on': 2026-12-31, at: 2026-12-31T18:00+01:00}\n",
        ),
        (
            Call(
                "plan/assets/tool-suite.yml",
                Family.ASSET,
                "tool-suite",
                {"event": "retired", "on": "2026-12-31", "reason": "replaced: by the new suite"},
            ),
            "  - {event: created, 'on': 2026-10-01, by: user}\n",
            "  - {event: retired, 'on': 2026-12-31, reason: 'replaced: by the new suite'}\n",
        ),
        (
            Call(
                "plan/assets/tool-suite.yml",
                Family.ASSET,
                "tool-suite",
                {"event": "retired", "on": "2026-12-31", "reason": "replaced, then archived"},
            ),
            "  - {event: created, 'on': 2026-10-01, by: user}\n",
            "  - {event: retired, 'on': 2026-12-31, reason: 'replaced, then archived'}\n",
        ),
        (
            Call(
                "plan/endeavors/horai-first-release.yml",
                Family.ENDEAVOR,
                "horai-first-release",
                {"event": "paused", "on": "2026-12-31", "by": "user"},
            ),
            "  - {event: committed, 'on': 2026-12-14, by: user, in: 2026-12-14/season}\n",
            "  - {event: paused, 'on': 2026-12-31, by: user}\n",
        ),
    ],
    ids=[
        "one-shot-deliverable",
        "standing-deliverable",
        "asset",
        "comma-in-a-flow-mapping",
        "endeavor",
    ],
)
def test_record_of_output_in_its_own_file_receives_one_flow_line(
    plan: Path, schemas: SchemaSet, call: Call, anchor: str, line: str
) -> None:
    """A record of output, the top-level mapping of its file, receives one line after its last
    event; a day and a moment are written unquoted, and a text that the plain form would misread
    is quoted."""
    path = plan / call.place
    before = path.read_text(encoding="utf-8")
    after = _append(path, call.family, call.key, call.event, schemas)
    assert after == _after(before, anchor, line)
    assert load_yaml(after)["events"][-1] == call.event


def test_nested_values_of_an_event_are_flow_mappings(plan: Path, schemas: SchemaSet) -> None:
    """The performer of a delegation is written as a flow mapping inside the flow line, and reads
    back as the mapping given."""
    path = plan / "plan" / "TODO.yml"
    before = path.read_text(encoding="utf-8")
    event = {"event": "delegated", "on": "2026-12-31", "to": {"member": "coder"}}
    after = _append(path, Family.TASK, "request-data", event, schemas)
    anchor = "      - {event: created, 'on': 2026-12-09}\n"
    line = "      - {event: delegated, 'on': 2026-12-31, to: {member: coder}}\n"
    assert after == _after(before, anchor, line)
    assert load_yaml(after)["tasks"]["request-data"]["events"][-1] == event


def test_block_list_of_block_mappings_receives_a_block_mapping(
    plan: Path, schemas: SchemaSet
) -> None:
    """When the last sibling is a block mapping, the new event is a block mapping too."""
    path = plan / "plan" / "TODO.yml"
    flow = (
        "      - {event: created, 'on': 2026-12-20}\n"
        "      - {event: dropped, 'on': 2026-12-28, reason: duplicate, link: {id: write-common}}\n"
    )
    block = (
        "      - event: created\n"
        "        'on': 2026-12-20\n"
        "      - event: dropped\n"
        "        'on': 2026-12-28\n"
        "        reason: duplicate\n"
        "        link: {id: write-common}\n"
    )
    text = path.read_text(encoding="utf-8")
    assert text.count(flow) == 1
    path.write_text(text.replace(flow, block), encoding="utf-8")
    before = path.read_text(encoding="utf-8")
    event = {"event": "paused", "on": "2026-12-31"}
    after = _append(path, Family.TASK, "review-code", event, schemas)
    added = "      - event: paused\n        'on': 2026-12-31\n"
    assert after == _after(before, "        link: {id: write-common}\n", added)


@pytest.mark.parametrize(
    ("written", "expected"),
    [
        (
            "    events: [{event: created, 'on': 2026-12-29, by: coder}]\n",
            f"    events: [{{event: created, 'on': 2026-12-29, by: coder}}, {COMPLETED_LINE}]\n",
        ),
        ("    events: []\n", f"    events: [{COMPLETED_LINE}]\n"),
        ("    events:\n", f"    events:\n      - {COMPLETED_LINE}\n"),
    ],
    ids=["flow-list", "empty-flow-list", "empty-key"],
)
def test_flow_or_empty_list_of_events_changes_its_one_line(
    plan: Path, schemas: SchemaSet, written: str, expected: str
) -> None:
    """A flow list changes on its one line only; an empty key `events` receives a block list."""
    path = plan / "plan" / "TODO.yml"
    events = (
        "        events:\n"
        "          - {event: created, 'on': 2026-12-29, by: coder}\n"
        "          - {event: acknowledged, 'on': 2026-12-29, by: user, as: understood}\n"
    )
    text = path.read_text(encoding="utf-8")
    assert text.count(events) == 1
    following = "  ctx-exploration:\n"
    indented = "".join(f"    {line}\n" for line in written.splitlines()) + following
    path.write_text(text.replace(events + following, indented), encoding="utf-8")
    before = path.read_text(encoding="utf-8")
    after = _append(path, Family.TASK, "choose-dialect", COMPLETED, schemas)
    assert before.count(indented) == 1
    assert after == before.replace(
        indented, "".join(f"    {line}\n" for line in expected.splitlines()) + following
    )


def test_absent_list_of_events_becomes_the_last_key_of_the_record(
    plan: Path, schemas: SchemaSet
) -> None:
    """A task without a list `events` receives the key `events` after its last key, with a block
    list of one flow mapping."""
    path = plan / "plan" / "TODO.yml"
    events = "    events:\n      - {event: created, 'on': 2026-12-09}\n"
    text = path.read_text(encoding="utf-8")
    assert text.count(events) == 1
    path.write_text(text.replace(events, ""), encoding="utf-8")
    before = path.read_text(encoding="utf-8")
    created = {"event": "created", "on": "2026-12-09"}
    after = _append(path, Family.TASK, "request-data", created, schemas)
    assert after == _after(before, "      non_negotiable_since: 2026-12-10\n", events)


@pytest.mark.parametrize(
    ("written", "expected"),
    [
        (
            "  weekly-review: {action: Hold the weekly review, serves: overhead,"
            " events: [{event: created, 'on': 2026-11-02}]}\n",
            "  weekly-review: {action: Hold the weekly review, serves: overhead,"
            f" events: [{{event: created, 'on': 2026-11-02}}, {COMPLETED_LINE}]}}\n",
        ),
        (
            "  weekly-review: {action: Hold the weekly review}\n",
            f"  weekly-review: {{action: Hold the weekly review, events: [{COMPLETED_LINE}]}}\n",
        ),
    ],
    ids=["with-events", "without-events"],
)
def test_task_written_as_one_flow_mapping_changes_its_one_line(
    plan: Path, schemas: SchemaSet, written: str, expected: str
) -> None:
    """A task written as one flow mapping receives the event within its line, in a flow list."""
    path = plan / "plan" / "TODO.yml"
    text = _after(path.read_text(encoding="utf-8"), "\ntasks:\n", written)
    path.write_text(text, encoding="utf-8")
    after = _append(path, Family.TASK, "weekly-review", COMPLETED, schemas)
    assert after == text.replace(written, expected)


COMMENTED = """\
_schema: horai:actions@1
# The loose tasks of the plan.
tasks:
  first:
    action: Write the first part  # the easy part
    events:
      - {event: created, 'on': 2026-12-01}
      # a comment after the events of first
  # The second task follows.
  second:
    action: Write the second part
    events:
      - {event: created, 'on': 2026-12-02}  # created by hand
  # The third task follows.
  third:
    action: Write the third part
    events:
      - event: created
        'on': 2026-12-03  # by hand

  fourth:
    action: Write the fourth part
    events:
      - {event: created, 'on': 2026-12-04}

# A comment after the records.
"""


@pytest.mark.parametrize(
    ("key", "anchor", "added"),
    [
        ("first", "      - {event: created, 'on': 2026-12-01}\n", f"      - {COMPLETED_LINE}\n"),
        (
            "second",
            "      - {event: created, 'on': 2026-12-02}  # created by hand\n",
            f"      - {COMPLETED_LINE}\n",
        ),
        (
            "third",
            "        'on': 2026-12-03  # by hand\n",
            "      - event: completed\n        'on': 2026-12-31\n",
        ),
        ("fourth", "      - {event: created, 'on': 2026-12-04}\n", f"      - {COMPLETED_LINE}\n"),
    ],
    ids=["comment-after-the-list", "comment-of-the-line", "block-mapping", "last-record"],
)
def test_comments_between_and_after_the_records_are_kept(
    tmp_path: Path, schemas: SchemaSet, key: str, anchor: str, added: str
) -> None:
    """The comments of a line, the comments between the records and after the last record, and the
    blank lines stay in place, and the event follows the last event of its record."""
    path = tmp_path / "TODO.yml"
    path.write_text(COMMENTED, encoding="utf-8")
    after = _append(path, Family.TASK, key, COMPLETED, schemas)
    assert after == _after(COMMENTED, anchor, added)


# --- Refusals ------------------------------------------------------------------------------------


def _comma_in_a_flow_mapping(path: Path) -> None:
    """Write an unquoted comma in a flow mapping of the record, which every reader reads as a
    second key, and which the round trip writes as `b: null`."""
    line = "          budget: PT2H\n"
    path.write_text(_after(path.read_text(), line, "          note: {text: a, b}\n"))


def _spaces_after_a_colon(path: Path) -> None:
    """Write two spaces after the colon of a key of the record, which the round trip drops."""
    text = path.read_text()
    old = "        action: Write the common definitions\n"
    assert text.count(old) == 1
    path.write_text(text.replace(old, old.replace(": ", ":  ")))


@pytest.mark.parametrize(
    ("change", "error", "line"),
    [
        (_comma_in_a_flow_mapping, LayoutError, "note: {text: a, b}"),
        (_spaces_after_a_colon, LayoutError, "action:  Write the common definitions"),
    ],
    ids=["comma-in-a-flow-mapping", "spaces-after-a-colon"],
)
def test_layout_that_the_round_trip_cannot_keep_is_refused(
    plan: Path,
    schemas: SchemaSet,
    change: Callable[[Path], None],
    error: type[WriteRefused],
    line: str,
) -> None:
    """A line that the round trip would rewrite draws a refusal that names it, and the file is left
    unchanged."""
    path = plan / "plan" / "TODO.yml"
    change(path)
    before = path.read_bytes()
    with pytest.raises(error, match=re.escape(line)):
        append_event(path, Family.TASK, "write-common", COMPLETED, schemas=schemas)
    assert path.read_bytes() == before and not _temporaries(path.parent)


@pytest.mark.parametrize(
    ("call", "error", "message"),
    [
        (
            Call("plan/TODO.yml", Family.TASK, "absent", COMPLETED),
            RecordNotFoundError,
            "no task absent",
        ),
        (
            Call("plan/TODO.yml", Family.TASK, "dataset-reply", COMPLETED),
            RecordNotFoundError,
            "no task dataset-reply",
        ),
        (
            Call("plan/TODO.yml", Family.WORK_PACKAGE, "write-common", COMPLETED),
            RecordNotFoundError,
            "no work-package write-common",
        ),
        (
            Call("plan/TODO.yml", Family.DELIVERABLE, "ctx-geometry", COMPLETED),
            RecordNotFoundError,
            "holds no record of the family deliverable",
        ),
        (
            Call("plan/deliverables/ctx-geometry.yml", Family.TASK, "ctx-geometry", COMPLETED),
            RecordNotFoundError,
            "holds no record of the family task",
        ),
        (
            Call("plan/deliverables/ctx-geometry.yml", Family.DELIVERABLE, "horai", COMPLETED),
            RecordNotFoundError,
            "no deliverable horai",
        ),
        (
            Call(
                "plan/TODO.yml",
                Family.TASK,
                "choose-dialect",
                {"event": "released", "on": "2026-12-31"},
            ),
            InvalidResultError,
            "released",
        ),
        (
            Call(
                "plan/TODO.yml",
                Family.WORK_PACKAGE,
                "horai-schemas",
                {"event": "dropped", "on": "2026-12-31"},
            ),
            InvalidResultError,
            "without `reason`",
        ),
        (
            Call("plan/assets/tool-suite.yml", Family.ASSET, "tool-suite", COMPLETED),
            InvalidResultError,
            "fails the schema horai:asset@1",
        ),
        (
            Call("plan/absent.yml", Family.TASK, "x", COMPLETED),
            RecordNotFoundError,
            "does not exist",
        ),
    ],
    ids=[
        "missing-key",
        "key-of-another-family",
        "task-as-a-work-package",
        "deliverable-in-a-store",
        "task-in-a-deliverable",
        "other-id",
        "event-of-a-standing-output-on-a-task",
        "drop-without-reason",
        "completed-asset",
        "absent-file",
    ],
)
def test_refused_append_leaves_the_file_unchanged(
    plan: Path, schemas: SchemaSet, call: Call, error: type[WriteRefused], message: str
) -> None:
    """A key that the file lacks, a family that its format does not hold, and a result that fails
    the schema are refused, and the file is left unchanged."""
    path = plan / call.place
    before = path.read_bytes() if path.exists() else None
    with pytest.raises(error, match=message):
        append_event(path, call.family, call.key, call.event, schemas=schemas)
    assert (path.read_bytes() if path.exists() else None) == before
    assert not _temporaries(path.parent)


def test_family_without_events_is_a_wrong_argument(plan: Path, schemas: SchemaSet) -> None:
    """A party receives no event: the call is a wrong argument, not a refused write."""
    path = plan / "settings" / "parties.yml"
    with pytest.raises(ValueError, match="family party"):
        append_event(path, Family.PARTY, "consortium", COMPLETED, schemas=schemas)


def test_rewrite_that_reads_back_otherwise_is_refused(
    plan: Path, schemas: SchemaSet, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A rewrite that inserts lines within the record, but reads back as another event than the
    one given, is refused, and the file is left unchanged."""
    path = plan / "plan" / "TODO.yml"
    before = path.read_bytes()
    append = event_writer._append

    def append_another(document: Any, location: tuple[str, ...], event: Any) -> None:
        append(document, location, {**event, "on": "2026-12-30"})

    monkeypatch.setattr(event_writer, "_append", append_another)
    with pytest.raises(LayoutError, match="would not read back"):
        append_event(path, Family.TASK, "write-common", COMPLETED, schemas=schemas)
    assert path.read_bytes() == before and not _temporaries(path.parent)


# --- Guard against a concurrent edit --------------------------------------------------------------


def test_file_changed_between_the_read_and_the_rename_is_refused(
    plan: Path, schemas: SchemaSet, monkeypatch: pytest.MonkeyPatch
) -> None:
    """An edit saved after the read and before the rename draws a refusal: the file keeps the
    concurrent edit, and no temporary file remains."""
    path = plan / "plan" / "TODO.yml"
    concurrent = path.read_text(encoding="utf-8") + "# saved in an editor\n"
    write_temporary = writing._write_temporary

    def edit_then_write(descriptor: int, text: str) -> None:
        path.write_text(concurrent, encoding="utf-8")
        write_temporary(descriptor, text)

    monkeypatch.setattr(writing, "_write_temporary", edit_then_write)
    with pytest.raises(FileChangedError, match="changed since it was read"):
        append_event(path, Family.TASK, "write-common", COMPLETED, schemas=schemas)
    assert path.read_text(encoding="utf-8") == concurrent
    assert not _temporaries(path.parent)
