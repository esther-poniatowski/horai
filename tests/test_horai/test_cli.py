"""Tests of the command-line interface against the conventions of the workspace."""

from __future__ import annotations

import json
import shutil
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import pytest
import typer
from typer.testing import CliRunner, Result

from horai import __version__, cli
from horai.cli import app
from horai.tracking.io.config import resolve_configuration

runner = CliRunner()
PLAN_A = Path(__file__).parents[1] / "fixtures" / "plans" / "tracking"
PLAN_A_DAY = ["--date", "2026-12-31"]


@pytest.fixture(name="plan_a_folder")
def fixture_plan_a_folder(tmp_path: Path) -> Path:
    """A copy of plan A beside an empty folder `repo1`, the second root of its configuration."""
    target = tmp_path / "tracking"
    shutil.copytree(PLAN_A, target)
    (tmp_path / "repo1").mkdir()
    return target


@pytest.mark.parametrize("flag", ["-v", "--version"])
def test_version_prints_and_exits_zero(flag: str) -> None:
    """`-v` and `--version` print the version and exit with 0."""
    result = runner.invoke(app, [flag])
    assert result.exit_code == 0
    assert result.stdout.strip() == __version__


def test_info_exits_zero() -> None:
    """`info` prints its diagnostics and exits with 0."""
    assert runner.invoke(app, ["info"]).exit_code == 0


@pytest.mark.parametrize("arguments", [["--bogus"], ["info", "--bogus"], ["unknown"]])
def test_usage_error_exits_two(arguments: list[str]) -> None:
    """An unknown option or command exits with 2."""
    assert runner.invoke(app, arguments).exit_code == 2


def test_check_passes_on_the_fixture(plan_a_folder: Path) -> None:
    """Plan A draws warnings only, so `check` exits 0."""
    result = runner.invoke(app, ["check", "--root", str(plan_a_folder), *PLAN_A_DAY])
    assert result.exit_code == 0, result.stdout
    assert "0 error(s), 2 warning(s)" in result.stdout


def test_check_fails_with_status_one_and_reports_json(plan_a_folder: Path) -> None:
    """An undeclared party is an error: `check` exits 1, and the report names the rule and the
    record."""
    path = plan_a_folder / "plan" / "TODO.yml"
    path.write_text(path.read_text().replace("supplied_by: consortium", "supplied_by: absent"))
    root = ["--root", str(plan_a_folder)]
    result = runner.invoke(app, ["check", *root, "--format", "json", *PLAN_A_DAY])
    assert result.exit_code == 1
    issues = json.loads(result.stdout)
    errors = [(i["rule"], i["record"], i["path"]) for i in issues if i["severity"] == "error"]
    assert errors == [("reference/party", "horai-schemas", "plan/TODO.yml")]


# --- Day and moment of the check ---------------------------------------------------------------

PARIS = ZoneInfo("Europe/Paris")
NOW = datetime(2027, 1, 1, 10, 0, tzinfo=PARIS)
PLAN_A_CONFIGURATION = resolve_configuration(PLAN_A, None, {}, PLAN_A)


@pytest.mark.parametrize(
    ("day", "at", "expected"),
    [
        (None, None, (date(2027, 1, 1), NOW)),
        ("2026-12-31", None, (date(2026, 12, 31), datetime(2027, 1, 1, tzinfo=PARIS))),
        ("2027-01-01", None, (date(2027, 1, 1), NOW)),
        ("2027-01-05", None, (date(2027, 1, 5), NOW)),
        ("2026-07-01", None, (date(2026, 7, 1), datetime(2026, 7, 2, tzinfo=PARIS))),
        (None, "14:00", (date(2027, 1, 1), datetime(2027, 1, 1, 14, tzinfo=PARIS))),
        (None, "14:00:30", (date(2027, 1, 1), datetime(2027, 1, 1, 14, 0, 30, tzinfo=PARIS))),
        ("2026-12-31", "09:30", (date(2026, 12, 31), datetime(2026, 12, 31, 9, 30, tzinfo=PARIS))),
        (
            None,
            "2026-12-30T08:00+01:00",
            (date(2026, 12, 30), datetime(2026, 12, 30, 8, tzinfo=PARIS)),
        ),
        (None, "2026-12-30T08:00", (date(2026, 12, 30), datetime(2026, 12, 30, 8, tzinfo=PARIS))),
        (
            "2026-12-30",
            "2026-12-30T08:00+01:00",
            (date(2026, 12, 30), datetime(2026, 12, 30, 8, tzinfo=PARIS)),
        ),
    ],
    ids=[
        "now",
        "past-day-ends-at-midnight",
        "today-bounded-by-now",
        "later-day-bounded-by-now",
        "offset-of-the-zone-on-the-day",
        "time-of-today",
        "time-with-seconds",
        "time-of-the-day",
        "full-moment",
        "full-moment-without-offset",
        "full-moment-on-the-day",
    ],
)
def test_day_and_moment_of_a_command_that_computes(
    day: str | None, at: str | None, expected: tuple[date, datetime]
) -> None:
    """`--at` combines a time of day with the day of `--date`, today by default, or gives a full
    moment that fixes its own day; without it, the moment is the end of the day, or now when
    earlier. The current moment is given, never read."""
    assert cli.point_in_time(day, at, PLAN_A_CONFIGURATION, NOW) == expected


@pytest.mark.parametrize(
    ("day", "at"),
    [
        ("2026-12-31", "2026-12-30T08:00+01:00"),
        (None, "2pm"),
        (None, "2026-12-30"),
        (None, "14:00+01:00"),
        (None, "25:00"),
        ("31-12-2026", None),
    ],
    ids=["moment-on-another-day", "words", "date-alone", "offset-on-a-time", "hour", "date"],
)
def test_wrong_day_or_moment_is_an_error_of_the_arguments(day: str | None, at: str | None) -> None:
    """A full moment on another day than `--date`, and a value of neither form, exit with 2."""
    with pytest.raises(typer.Exit) as raised:
        cli.point_in_time(day, at, PLAN_A_CONFIGURATION, NOW)
    assert raised.value.exit_code == 2


def test_check_takes_the_moment_of_its_options(
    plan_a_folder: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """`check` reads the current moment once, through `current_moment`, and passes the moment of
    its options to the checks: a moment on another day than `--date` exits with 2 before the plan
    is read, and a time of the day passes on plan A."""
    monkeypatch.setattr(cli, "current_moment", lambda configuration: NOW)
    root = ["--root", str(plan_a_folder)]
    wrong = runner.invoke(app, ["check", *root, *PLAN_A_DAY, "--at", "2026-12-30T08:00+01:00"])
    assert wrong.exit_code == 2
    assert "another day than --date 2026-12-31" in wrong.stderr
    passed = runner.invoke(app, ["check", *root, *PLAN_A_DAY, "--at", "23:00"])
    assert passed.exit_code == 0, passed.stdout
    assert "0 error(s), 2 warning(s)" in passed.stdout


def test_wrong_configuration_exits_two(plan_a_folder: Path) -> None:
    """A configuration file named by `--config` and absent exits with 2."""
    result = runner.invoke(app, ["check", "--config", str(plan_a_folder / "absent.yml")])
    assert result.exit_code == 2


def test_configuration_in_another_folder_is_read_only_when_named(plan_a_folder: Path) -> None:
    """An invalid configuration outside the three places is skipped by the loader, and read only
    when `--config` names it."""
    path = plan_a_folder / "settings" / "horai.yml"
    path.write_text("_schema: horai:configuration@1\nunknown_key: true\n")
    root = ["--root", str(plan_a_folder)]
    assert runner.invoke(app, ["check", *root, *PLAN_A_DAY]).exit_code == 0
    assert runner.invoke(app, ["check", *root, "--config", str(path), *PLAN_A_DAY]).exit_code == 2


# --- Start and stop ------------------------------------------------------------------------------


def _clock(plan_folder: Path, month: str) -> Path:
    """Return the clock log of `month` in the plan `plan_folder`."""
    return plan_folder / "log" / "clock" / f"{month}.yml"


def _mark(arguments: list[str], plan_folder: Path, at: str | None = None) -> Result:
    """Run `start` or `stop` on the plan `plan_folder`, at the moment `at` when it is given."""
    moment = [] if at is None else ["--at", at]
    return runner.invoke(app, [*arguments, *moment, "--root", str(plan_folder)])


def test_start_and_stop_append_clock_entries(plan_a_folder: Path) -> None:
    """`start` appends an entry whose task is a logical target, writes nothing for the task already
    running, and ends the running session when it starts another task; `stop` closes the session,
    and writes nothing when no session runs. The plan still passes `check`."""
    first = _mark(["start", "choose-dialect"], plan_a_folder, "2026-12-31T09:00+01:00")
    again = _mark(["start", "choose-dialect"], plan_a_folder, "2026-12-31T09:05+01:00")
    other = _mark(["start", "request-data"], plan_a_folder, "2026-12-31T09:30+01:00")
    stop = _mark(["stop"], plan_a_folder, "2026-12-31T10:00+01:00")
    idle = _mark(["stop"], plan_a_folder)
    assert [r.exit_code for r in (first, again, other, stop, idle)] == [0, 0, 0, 0, 0]
    assert "choose-dialect is already running" in again.stdout
    assert "stopped request-data" in stop.stdout and "no task is running" in idle.stdout
    written = _clock(plan_a_folder, "2026-12").read_text()
    assert written.endswith(
        "  - {at: 2026-12-29T15:00+01:00, event: stop, recalled: true}\n"
        "  - {at: 2026-12-31T09:00+01:00, event: start, task: {id: choose-dialect}}\n"
        "  - {at: 2026-12-31T09:30+01:00, event: start, task: {id: request-data}}\n"
        "  - {at: 2026-12-31T10:00+01:00, event: stop}\n"
    )
    checked = runner.invoke(app, ["check", "--root", str(plan_a_folder), *PLAN_A_DAY])
    assert checked.exit_code == 0 and "0 error(s), 2 warning(s)" in checked.stdout


def test_start_takes_a_work_package_for_work_without_a_task(plan_a_folder: Path) -> None:
    """A work package is the target of work without a task, and the entry names it."""
    result = _mark(["start", "ctx-exploration"], plan_a_folder, "2026-12-31T09:00+01:00")
    assert result.exit_code == 0, result.stderr
    written = _clock(plan_a_folder, "2026-12").read_text()
    assert written.endswith(
        "  - {at: 2026-12-31T09:00+01:00, event: start, task: {id: ctx-exploration}}\n"
    )
    checked = runner.invoke(app, ["check", "--root", str(plan_a_folder), *PLAN_A_DAY])
    assert checked.exit_code == 0 and "0 error(s), 2 warning(s)" in checked.stdout


def test_start_creates_the_file_of_a_new_month(plan_a_folder: Path) -> None:
    """The first entry of a month creates its clock log, with its `_schema` and its month."""
    result = _mark(["start", "choose-dialect"], plan_a_folder, "2027-01-04T09:00+01:00")
    assert result.exit_code == 0
    assert _clock(plan_a_folder, "2027-01").read_text() == (
        "_schema: horai:clock-log@1\nmonth: 2027-01\nentries:\n"
        "  - {at: 2027-01-04T09:00+01:00, event: start, task: {id: choose-dialect}}\n"
    )


@pytest.mark.parametrize(
    ("key", "message"),
    [
        ("absent", "no task or work package named absent"),
        ("dataset-reply", "no task or work package named dataset-reply"),
        ("fit-model", "the task fit-model is completed"),
        ("review-code", "the task review-code is dropped"),
    ],
    ids=["unknown", "wait", "completed-task", "dropped-task"],
)
def test_start_rejects_unknown_or_completed_tasks(
    plan_a_folder: Path, key: str, message: str
) -> None:
    """A key that names no task and no work package, such as a wait, and a task completed or
    dropped on the day of the moment, exit with 2, and no entry is written."""
    before = _clock(plan_a_folder, "2026-12").read_text()
    result = _mark(["start", key], plan_a_folder, "2026-12-31T09:00+01:00")
    assert result.exit_code == 2 and message in result.stderr
    assert _clock(plan_a_folder, "2026-12").read_text() == before


def test_start_refuses_a_completed_work_package(plan_a_folder: Path) -> None:
    """A work package whose last event is `completed` is refused with 2, as a completed task is."""
    path = plan_a_folder / "plan" / "TODO.yml"
    created = "      - {event: created, 'on': 2026-12-01}\n    tasks:\n      fit-model:\n"
    completed = "      - {event: completed, 'on': 2026-12-20}\n    tasks:\n      fit-model:\n"
    text = path.read_text()
    assert text.count(created) == 1
    path.write_text(text.replace(created, created.split("    tasks:", maxsplit=1)[0] + completed))
    result = _mark(["start", "ctx-exploration"], plan_a_folder, "2026-12-31T09:00+01:00")
    assert result.exit_code == 2
    assert "the work package ctx-exploration is completed" in result.stderr


def test_start_refuses_an_appointment(plan_a_folder: Path) -> None:
    """`lab-meeting`, the appointment that `request-data` prepares, is refused with 2 until
    `planning` supplies the appointments, and no entry is written."""
    before = _clock(plan_a_folder, "2026-12").read_text()
    result = _mark(["start", "lab-meeting"], plan_a_folder, "2026-12-31T09:00+01:00")
    assert result.exit_code == 2
    assert "no task or work package named lab-meeting" in result.stderr
    assert _clock(plan_a_folder, "2026-12").read_text() == before


def test_running_session_is_read_across_clock_files(plan_a_folder: Path) -> None:
    """A session started in the clock log of December still runs once the log of January exists
    without an entry: `start` on its task writes nothing, and `stop` closes it in the log of
    January."""
    started = _mark(["start", "choose-dialect"], plan_a_folder, "2026-12-31T23:00+01:00")
    january = _clock(plan_a_folder, "2027-01")
    january.write_text("_schema: horai:clock-log@1\nmonth: 2027-01\nentries: []\n")
    again = _mark(["start", "choose-dialect"], plan_a_folder, "2027-01-01T00:30+01:00")
    stop = _mark(["stop"], plan_a_folder, "2027-01-01T01:00+01:00")
    assert [r.exit_code for r in (started, again, stop)] == [0, 0, 0]
    assert "choose-dialect is already running" in again.stdout
    assert "stopped choose-dialect" in stop.stdout
    assert january.read_text() == (
        "_schema: horai:clock-log@1\nmonth: 2027-01\nentries:\n"
        "  - {at: 2027-01-01T01:00+01:00, event: stop}\n"
    )


def test_start_refuses_a_clock_file_not_ending_with_its_entries(plan_a_folder: Path) -> None:
    """A clock log whose last key is not `entries` exits with 2, and is left as written."""
    path = _clock(plan_a_folder, "2026-12")
    path.write_text(path.read_text().replace("month: 2026-12\n", "") + "month: 2026-12\n")
    before = path.read_text()
    result = _mark(["start", "choose-dialect"], plan_a_folder, "2026-12-31T09:00+01:00")
    assert result.exit_code == 2 and path.read_text() == before


def test_start_refuses_a_clock_file_that_fails_its_schema(plan_a_folder: Path) -> None:
    """A clock log whose result would fail its schema exits with 2, and is left as written."""
    path = _clock(plan_a_folder, "2026-12")
    path.write_text(path.read_text() + "  - {at: 2026-12-30T10:00+01:00, event: pause}\n")
    before = path.read_text()
    result = _mark(["start", "choose-dialect"], plan_a_folder, "2026-12-31T09:00+01:00")
    assert result.exit_code == 2 and "horai:clock-log@1" in result.stderr
    assert path.read_text() == before


def test_help_lists_the_fifteen_commands() -> None:
    """The help of horai lists the fifteen commands of the release without planning, `report`
    holding `time`."""
    commands = {
        "check",
        "list",
        "capture",
        "start",
        "stop",
        "complete",
        "drop",
        "release",
        "retire",
        "pause",
        "resume",
        "acknowledge",
        "delegate",
        "report",
        "info",
    }
    listed = typer.main.get_command(app).commands  # type: ignore[attr-defined]
    assert set(listed) == commands
    assert set(listed["report"].commands) == {"time"}
