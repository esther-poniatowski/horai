"""Tests of the eight commands that append one event to a record of plan A."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pytest

from horai.cli.events import APPLIES, COMMANDS, Kind
from horai.tracking.io.schemas import SchemaSet
from horai.tracking.io.yaml_loader import load_yaml
from horai.tracking.records.events import EventName

from .cli_support import changed, copy_plan_a, edit, freeze, run, snapshot

TODO = Path("plan") / "TODO.yml"
WRITE_COMMON_LAST = (
    "          - {event: delegated, 'on': 2026-12-30, by: coder, to: user,"
    " reason: the coder needs a decision}\n"
)
"""The last event of the task `write-common`, after which an event of the task is appended."""


@pytest.fixture(name="plan")
def fixture_plan(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """A copy of plan A, on which every command reads 2026-12-31 at noon as the current moment."""
    freeze(monkeypatch)
    return copy_plan_a(tmp_path)


# --- Applicability -------------------------------------------------------------------------------

RECORDS = {
    "write-common": Kind.TASK,
    "request-data": Kind.TASK,
    "horai-schemas": Kind.WORK_PACKAGE,
    "ctx-geometry": Kind.ONE_SHOT_DELIVERABLE,
    "horai": Kind.STANDING_DELIVERABLE,
    "tool-suite": Kind.ASSET,
    "horai-first-release": Kind.ENDEAVOR,
    "dataset-reply": None,
    "old-reading": None,
    "common-schema": None,
}
"""A record of each kind of plan A, a task of a work package and a loose task among them, and three
records that receive no event of a command: a wait, a task of the archive and an intermediate
output."""

EFFORTS = {Kind.TASK, Kind.WORK_PACKAGE, Kind.ONE_SHOT_DELIVERABLE, Kind.ENDEAVOR}
STANDING = {Kind.STANDING_DELIVERABLE, Kind.ASSET}
EXPECTED = {
    "complete": EFFORTS,
    "drop": EFFORTS,
    "release": STANDING,
    "retire": STANDING,
    "pause": EFFORTS | STANDING,
    "resume": EFFORTS | STANDING,
    "acknowledge": {Kind.TASK},
    "delegate": {Kind.TASK},
}
"""The kinds to which each command applies, by the bullets of the decision on tracking and
planning, written apart from the table of the module that it tests."""

OPTIONS = {
    "drop": ["--reason", "a change of plan"],
    "retire": ["--reason", "the service ends"],
    "acknowledge": ["--as", "understood"],
    "delegate": ["--to", "coder"],
}
"""The options that each command requires on every record to which it applies."""


@pytest.mark.parametrize("key", list(RECORDS))
@pytest.mark.parametrize("command", list(EXPECTED))
def test_each_command_applies_to_its_records_and_names_the_others(
    plan: Path, command: str, key: str
) -> None:
    """A command writes its event on a record of a kind to which it applies, and refuses any other
    record with status 2 and the names of the commands that apply to it."""
    kind = RECORDS[key]
    result = run(plan, command, key, *OPTIONS.get(command, []))
    if kind in EXPECTED[command]:
        assert result.exit_code == 0, result.stderr
        assert result.stdout.startswith(f"{_event(command)} {key} (")
        return
    assert result.exit_code == 2
    if kind is None:
        assert f"{command}: no command of events applies to the" in result.stderr
        return
    applying = [name for name, kinds in EXPECTED.items() if kind in kinds]
    assert f"the commands that apply to it are {', '.join(applying)}" in result.stderr


def _event(command: str) -> EventName:
    """Return the event of a command."""
    return next(event for event, name in COMMANDS.items() if name == command)


def test_table_of_the_module_matches_the_decision() -> None:
    """The table `APPLIES` of the module states the kinds of the decision for each command."""
    assert {COMMANDS[event]: set(kinds) for event, kinds in APPLIES.items()} == EXPECTED


SAMPLES: dict[Kind, tuple[str, tuple[str, ...]]] = {
    Kind.TASK: ("plan/TODO.yml", ("tasks", "request-data")),
    Kind.WORK_PACKAGE: ("plan/TODO.yml", ("work_packages", "horai-schemas")),
    Kind.ONE_SHOT_DELIVERABLE: ("plan/deliverables/ctx-geometry.yml", ()),
    Kind.STANDING_DELIVERABLE: ("plan/deliverables/horai.yml", ()),
    Kind.ASSET: ("plan/assets/tool-suite.yml", ()),
    Kind.ENDEAVOR: ("plan/endeavors/horai-first-release.yml", ()),
}
FIELDS: dict[EventName, dict[str, Any]] = {
    EventName.DROPPED: {"reason": "a change of plan"},
    EventName.RETIRED: {"reason": "the service ends"},
    EventName.ACKNOWLEDGED: {"as": "understood"},
    EventName.DELEGATED: {"to": {"member": "coder"}},
}


@pytest.mark.parametrize("kind", list(SAMPLES))
@pytest.mark.parametrize("event", list(COMMANDS))
def test_each_command_applies_where_the_schema_admits_its_event(
    schemas: SchemaSet, event: EventName, kind: Kind
) -> None:
    """The schema of a record admits the event of a command exactly on the kinds to which the
    command applies."""
    file, location = SAMPLES[kind]
    data = load_yaml((Path(__file__).parents[1] / "fixtures/plans/tracking" / file).read_text())
    record = data
    for name in location:
        record = record[name]
    record["events"].append({"event": str(event), "on": "2026-12-31", **FIELDS.get(event, {})})
    admitted = not list(schemas.errors(data["_schema"], data))
    assert admitted is (kind in APPLIES[event])


# --- Content of the event ------------------------------------------------------------------------


def test_complete_appends_the_day_alone_without_at(plan: Path) -> None:
    """Without `--at`, `complete` appends `{event, on}` with the current day, no moment and no
    actor, and prints the event, the key and the file."""
    result = run(plan, "complete", "write-common")
    assert result.exit_code == 0, result.stderr
    assert result.stdout == "completed write-common (plan/TODO.yml)\n"
    text = (plan / TODO).read_text()
    assert WRITE_COMMON_LAST + "          - {event: completed, 'on': 2026-12-31}\n" in text


@pytest.mark.parametrize(
    ("options", "written"),
    [
        (["--at", "14:00"], "{event: completed, 'on': 2026-12-31, at: 2026-12-31T14:00+01:00}"),
        (
            ["--date", "2026-12-30", "--at", "09:15"],
            "{event: completed, 'on': 2026-12-30, at: 2026-12-30T09:15+01:00}",
        ),
        (
            ["--at", "2026-12-29T18:00+01:00"],
            "{event: completed, 'on': 2026-12-29, at: 2026-12-29T18:00+01:00}",
        ),
    ],
    ids=["time-of-today", "time-of-the-day", "full-moment"],
)
def test_at_gives_the_moment_and_its_day(plan: Path, options: list[str], written: str) -> None:
    """`--at` states the moment, and its day is the day of the event: a time of day combines with
    `--date`, today by default, and a full moment fixes its own day."""
    result = run(plan, "complete", "write-common", *options)
    assert result.exit_code == 0, result.stderr
    assert WRITE_COMMON_LAST + f"          - {written}\n" in (plan / TODO).read_text()


@pytest.mark.parametrize(
    ("options", "message"),
    [
        (["--date", "2026-12-30"], "--date needs --at"),
        (["--date", "2026-12-30", "--at", "2026-12-29T18:00+01:00"], "another day than --date"),
        (["--at", "noon"], "neither a time of day"),
    ],
    ids=["date-alone", "moment-on-another-day", "words"],
)
def test_wrong_day_or_moment_of_an_event_is_refused(
    plan: Path, options: list[str], message: str
) -> None:
    """`--date` alone, a full moment on another day than `--date` and a value of neither form exit
    with 2 before the plan is read, and write nothing."""
    before = (plan / TODO).read_text()
    result = run(plan, "complete", "write-common", *options)
    assert result.exit_code == 2 and message in result.stderr
    assert (plan / TODO).read_text() == before


def test_record_of_output_receives_its_event_in_its_own_file(plan: Path) -> None:
    """`release` appends to the file of the asset, the record named by its argument."""
    result = run(plan, "release", "tool-suite")
    assert result.stdout == "released tool-suite (plan/assets/tool-suite.yml)\n"
    assert (
        (plan / "plan/assets/tool-suite.yml")
        .read_text()
        .endswith(
            "  - {event: created, 'on': 2026-10-01, by: user}\n"
            "  - {event: released, 'on': 2026-12-31}\n"
            "planning:\n"
            "  indicators:\n"
            "    tools-released: {description: released tools, bound: at_least, level: 3,"
            " per: P1Y, alert: 4}\n"
        )
    )


# --- Required fields -----------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("key", "file"),
    [
        ("horai-schemas", "plan/TODO.yml"),
        ("ctx-geometry", "plan/deliverables/ctx-geometry.yml"),
        ("horai-first-release", "plan/endeavors/horai-first-release.yml"),
    ],
    ids=["work-package", "one-shot-deliverable", "endeavor"],
)
def test_drop_requires_a_reason_on_a_work_package_and_a_record_of_output(
    plan: Path, key: str, file: str
) -> None:
    """`drop` without `--reason` is refused with 2 on a work package and on a record of output,
    which are left as written."""
    before = (plan / file).read_text()
    result = run(plan, "drop", key)
    assert result.exit_code == 2
    assert "requires --reason" in result.stderr
    assert (plan / file).read_text() == before


def test_drop_accepts_a_task_without_a_reason_and_writes_a_given_one(plan: Path) -> None:
    """`drop` accepts a task without a reason, and writes the reason that it is given."""
    bare = run(plan, "drop", "choose-dialect")
    assert bare.exit_code == 0, bare.stderr
    text = (plan / TODO).read_text()
    assert "as: understood}\n          - {event: dropped, 'on': 2026-12-31}\n" in text
    reason = run(plan, "drop", "request-data", "--reason", "a duplicate")
    assert reason.exit_code == 0, reason.stderr
    assert (
        "- {event: dropped, 'on': 2026-12-31, reason: a duplicate}\n" in (plan / TODO).read_text()
    )


def test_retire_requires_a_reason(plan: Path) -> None:
    """`retire` without `--reason` is an error of the command line."""
    assert run(plan, "retire", "tool-suite").exit_code == 2


def test_acknowledge_writes_its_value_and_refuses_another(plan: Path) -> None:
    """`acknowledge` writes `as`, and a value outside the acknowledgements exits with 2."""
    assert run(plan, "acknowledge", "write-common", "--as", "understood").exit_code == 0
    text = (plan / TODO).read_text()
    assert (
        WRITE_COMMON_LAST + "          - {event: acknowledged, 'on': 2026-12-31, as: understood}\n"
        in text
    )
    assert run(plan, "acknowledge", "write-common", "--as", "agreed").exit_code == 2
    assert run(plan, "acknowledge", "write-common").exit_code == 2


@pytest.mark.parametrize(
    ("performer", "written"),
    [("coder", "{member: coder}"), ("consortium", "{party: consortium}"), ("user", "user")],
    ids=["member", "party", "user"],
)
def test_delegate_names_the_map_of_its_performer(plan: Path, performer: str, written: str) -> None:
    """`--to` names a member, a party or the user, written with the key of its map."""
    result = run(plan, "delegate", "write-common", "--to", performer)
    assert result.exit_code == 0, result.stderr
    line = f"          - {{event: delegated, 'on': 2026-12-31, to: {written}}}\n"
    assert WRITE_COMMON_LAST + line in (plan / TODO).read_text()


def test_delegate_refuses_a_performer_of_no_map_or_of_both(plan: Path) -> None:
    """A key that names no member and no party, and a key that both maps hold, exit with 2."""
    nobody = run(plan, "delegate", "write-common", "--to", "nobody")
    assert nobody.exit_code == 2 and "names no member of the team and no party" in nobody.stderr
    edit(
        plan / "settings/team.yml",
        "  reviewer:\n",
        "  consortium:\n    name: A member\n    joined_at: 2026-12-01T09:00+01:00\n  reviewer:\n",
    )
    both = run(plan, "delegate", "write-common", "--to", "consortium")
    assert both.exit_code == 2 and "names both a member of the team and a party" in both.stderr


# --- Refusals ------------------------------------------------------------------------------------


def test_unknown_and_excluded_keys_are_refused(plan: Path) -> None:
    """A key that names no record, and the key of an excluded record, exit with 2 and say which."""
    unknown = run(plan, "complete", "absent")
    assert unknown.exit_code == 2 and "no record named absent" in unknown.stderr
    edit(plan / TODO, "waits:\n", "waits:\n  choose-dialect:\n    expects: A second holder\n")
    excluded = run(plan, "complete", "choose-dialect")
    assert excluded.exit_code == 2 and "the record choose-dialect is excluded" in excluded.stderr


@pytest.mark.parametrize(
    ("command", "key", "status"),
    [
        ("complete", "fit-model", "completed"),
        ("pause", "review-code", "dropped"),
        ("delegate", "review-code", "dropped"),
    ],
)
def test_closed_record_receives_no_event(plan: Path, command: str, key: str, status: str) -> None:
    """A completed or dropped record is refused with 2, and its file is left as written."""
    before = (plan / TODO).read_text()
    result = run(plan, command, key, *OPTIONS.get(command, []))
    assert result.exit_code == 2
    assert f"is {status}; it receives no event" in result.stderr
    assert (plan / TODO).read_text() == before


def test_resume_applies_to_a_closed_record(plan: Path) -> None:
    """`resume`, which the schemas admit after every event, is written on a completed task."""
    result = run(plan, "resume", "fit-model")
    assert result.exit_code == 0, result.stderr
    assert "          - {event: resumed, 'on': 2026-12-31}\n" in (plan / TODO).read_text()


def test_complete_refuses_a_task_whose_review_has_not_accepted_its_output(plan: Path) -> None:
    """A task whose review states no `accepted_on` is refused with 2, with its review named; once
    the review accepts the output, the task is completed."""
    path = plan / TODO
    edit(
        path,
        "      - {event: dropped, 'on': 2026-12-28, reason: duplicate, link: {id: write-common}}\n",
        "",
    )
    edit(
        path,
        "review: {test: The tests pass, accepted_on: 2026-12-28}",
        "review: {test: The tests pass}",
    )
    refused = run(plan, "complete", "review-code")
    assert refused.exit_code == 2
    assert "the review of the task review-code has not accepted its output" in refused.stderr
    assert "'The tests pass'" in refused.stderr
    edit(
        path,
        "review: {test: The tests pass}",
        "review: {test: The tests pass, accepted_on: 2026-12-30}",
    )
    accepted = run(plan, "complete", "review-code")
    assert accepted.exit_code == 0, accepted.stderr


def test_refusal_of_the_writer_exits_two_with_its_message(plan: Path) -> None:
    """A file whose layout the writer cannot keep, a leading marker `---`, exits with 2 and names
    the file, which is left as written."""
    path = plan / "plan/assets/tool-suite.yml"
    path.write_text("---\n" + path.read_text())
    before = path.read_text()
    result = run(plan, "release", "tool-suite")
    assert result.exit_code == 2 and "tool-suite.yml" in result.stderr
    assert path.read_text() == before


# --- Recurring task ------------------------------------------------------------------------------


def test_complete_on_a_reopened_recurring_task_records_the_reopening_first(plan: Path) -> None:
    """The rule `week` opened `week-planning` again on Monday 2026-12-28, after its completion of
    2026-12-21: `complete` appends `reopened` on the day of the rule, then `completed`."""
    path = plan / TODO
    edit(path, "      - {event: reopened, 'on': 2026-12-28}\n", "")
    result = run(plan, "complete", "week-planning")
    assert result.exit_code == 0, result.stderr
    assert result.stdout == (
        "reopened week-planning (plan/TODO.yml)\ncompleted week-planning (plan/TODO.yml)\n"
    )
    assert (
        "      - {event: completed, 'on': 2026-12-21}\n"
        "      - {event: reopened, 'on': 2026-12-28}\n"
        "      - {event: completed, 'on': 2026-12-31}\n"
    ) in path.read_text()


def test_recurring_task_completed_in_its_period_is_closed(plan: Path) -> None:
    """A recurring task completed within the current week waits for its rule: a second `complete`
    is refused, and no `reopened` is written."""
    assert run(plan, "complete", "week-planning").exit_code == 0
    before = (plan / TODO).read_text()
    again = run(plan, "complete", "week-planning")
    assert again.exit_code == 2 and "is completed" in again.stderr
    assert (plan / TODO).read_text() == before


# --- Files written -------------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("arguments", "files"),
    [
        (["complete", "write-common"], {"plan/TODO.yml"}),
        (["drop", "ctx-geometry", "--reason", "r"], {"plan/deliverables/ctx-geometry.yml"}),
        (["release", "horai"], {"plan/deliverables/horai.yml"}),
        (["retire", "tool-suite", "--reason", "r"], {"plan/assets/tool-suite.yml"}),
        (["pause", "horai-first-release"], {"plan/endeavors/horai-first-release.yml"}),
        (["resume", "horai-schemas"], {"plan/TODO.yml"}),
        (["acknowledge", "request-data", "--as", "needs_clarification"], {"plan/TODO.yml"}),
        (["delegate", "choose-dialect", "--to", "coder"], {"plan/TODO.yml"}),
        (["start", "choose-dialect"], {"plan/TODO.yml", "log/clock/2026-12.yml"}),
        (["capture", "Call", "the", "editor"], {"capture/inbox.yml"}),
    ],
    ids=lambda value: value[0] if isinstance(value, list) else None,
)
def test_each_writing_command_changes_its_own_file_alone(
    plan: Path, arguments: list[str], files: set[str]
) -> None:
    """Each writing command changes the record named by its argument, the clock log for `start` and
    the inbox for `capture`, and no other file of the plan or of the second root."""
    before = snapshot(plan.parent)
    result = run(plan, *arguments)
    assert result.exit_code == 0, result.stderr
    assert changed(before, snapshot(plan.parent)) == {f"tracking/{name}" for name in files}


def test_refused_event_writes_no_reopening(plan: Path) -> None:
    """Every refusal precedes the writes: a performer of no map refuses `delegate` on the reopened
    `week-planning` before its `reopened` is written."""
    path = plan / TODO
    edit(path, "      - {event: reopened, 'on': 2026-12-28}\n", "")
    before = path.read_text()
    result = run(plan, "delegate", "week-planning", "--to", "nobody")
    assert result.exit_code == 2
    assert path.read_text() == before
