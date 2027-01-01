"""Tests of `list` and `report time`, the commands that print values of tracking without writing."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from .cli_support import copy_plan_a, freeze, run, snapshot

CLOCK = Path("log") / "clock" / "2026-12.yml"


@pytest.fixture(name="plan")
def fixture_plan(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """A copy of plan A, on which every command reads 2026-12-31 at noon as the current moment."""
    freeze(monkeypatch)
    return copy_plan_a(tmp_path)


def _keys(stdout: str) -> list[str]:
    """Return the keys of the lines of `list`."""
    return [line.split()[0] for line in stdout.splitlines()]


# --- list ----------------------------------------------------------------------------------------


def test_list_without_a_filter_is_refused(plan: Path) -> None:
    """A complete list is not the default: `list` without a filter exits with 2 and names the
    filters and `--all`."""
    result = run(plan, "list")
    assert result.exit_code == 2
    assert "list requires a filter: a FOLDER, --due DATE or --waiting" in result.stderr
    assert "--all" in result.stderr


def test_list_all_gives_every_open_task_in_the_order_of_the_file(plan: Path) -> None:
    """`--all` gives the open tasks, neither completed (`fit-model`) nor dropped (`review-code`),
    a reopened recurring task included and the task of the archive excluded, with the key, the
    status, the action and the file of each, the tasks of the work packages first."""
    result = run(plan, "list", "--all")
    assert result.exit_code == 0, result.stderr
    assert result.stdout == (
        "write-common    delegated     Write the common definitions  (plan/TODO.yml)\n"
        "choose-dialect  acknowledged  Choose the form of the conditional requirement"
        "  (plan/TODO.yml)\n"
        "week-planning   reopened      Hold the week planning  (plan/TODO.yml)\n"
        "request-data    created       Request the dataset from the consortium  (plan/TODO.yml)\n"
    )


def test_list_all_with_a_filter_is_refused(plan: Path) -> None:
    """`--all` replaces the filters, so the two together exit with 2."""
    result = run(plan, "list", "--all", "--waiting")
    assert result.exit_code == 2 and "--all replaces the filters" in result.stderr


@pytest.mark.parametrize(
    ("due", "keys"),
    [
        ("2026-12-29", []),
        ("2026-12-30", ["write-common"]),
        ("2027-01-15", ["write-common", "request-data"]),
    ],
)
def test_list_due_reads_the_deadline_and_the_intended_day(
    plan: Path, due: str, keys: list[str]
) -> None:
    """`--due` keeps the tasks whose `intended_by` (`write-common`, 2026-12-30) or whose
    `deadline.due_by` (`request-data`, 2027-01-15) falls on or before the date, the date included.
    """
    result = run(plan, "list", "--due", due)
    assert result.exit_code == 0, result.stderr
    assert _keys(result.stdout) == keys


@pytest.mark.parametrize(("day", "keys"), [("2026-12-15", ["request-data"]), ("2026-12-31", [])])
def test_list_waiting_follows_the_rule_on_the_waiting(
    plan: Path, day: str, keys: list[str]
) -> None:
    """`request-data` awaits the wait `dataset-reply` from its request of 2026-12-10 until its
    reception on 2026-12-22."""
    result = run(plan, "list", "--waiting", "--date", day)
    assert result.exit_code == 0, result.stderr
    assert _keys(result.stdout) == keys


def test_list_filters_combine(plan: Path) -> None:
    """Every filter given must hold: on 2026-12-15, `--waiting` with `--due 2027-01-15` keeps
    `request-data` alone, and with `--due 2026-12-30` keeps no task."""
    both = run(plan, "list", "--waiting", "--due", "2027-01-15", "--date", "2026-12-15")
    assert _keys(both.stdout) == ["request-data"]
    neither = run(plan, "list", "--waiting", "--due", "2026-12-30", "--date", "2026-12-15")
    assert neither.exit_code == 0 and not neither.stdout


def test_list_folder_is_relative_to_the_current_folder(
    plan: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """FOLDER keeps the tasks whose file lies under it, relative to the current folder; a folder
    that does not exist exits with 2."""
    monkeypatch.chdir(plan)
    inside = run(plan, "list", "plan")
    assert _keys(inside.stdout) == [
        "write-common",
        "choose-dialect",
        "week-planning",
        "request-data",
    ]
    outside = run(plan, "list", "log")
    assert outside.exit_code == 0 and not outside.stdout
    missing = run(plan, "list", "absent")
    assert missing.exit_code == 2 and "the folder absent does not exist" in missing.stderr


def test_list_json_gives_the_fields_of_each_line(plan: Path) -> None:
    """`--format json` gives one object per task, with its key, status, action and file."""
    result = run(plan, "list", "--due", "2026-12-30", "--format", "json")
    assert json.loads(result.stdout) == [
        {
            "key": "write-common",
            "status": "delegated",
            "action": "Write the common definitions",
            "file": "plan/TODO.yml",
        }
    ]


# --- report time ---------------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("grouping", "lines"),
    [
        (
            "task",
            ["task            time  verification", "write-common    1h30", "no task         1h00"],
        ),
        ("parent", ["parent           time", "horai-schemas    2h30"]),
        ("output", ["output    time", "horai     2h30"]),
        ("day", ["day           time", "2026-12-29    2h30"]),
    ],
)
def test_report_time_groups_the_week_of_the_day(
    plan: Path, grouping: str, lines: list[str]
) -> None:
    """Without `--from` and `--to`, the report covers the week from Monday 2026-12-28 to Sunday
    2027-01-03. The 1h30 on `write-common` and the 1h00 on its work package `horai-schemas` go to
    the task and to no task, to the parent `horai-schemas`, to the output `horai` that the endeavor
    serves, and to the day 2026-12-29; a last line gives the total."""
    result = run(plan, "report", "time", "--by", grouping)
    assert result.exit_code == 0, result.stderr
    rows = result.stdout.splitlines()
    assert rows[0] == f"Time from 2026-12-28 to 2027-01-03, by {grouping}"
    assert rows[1:-1] == lines
    assert rows[-1].split() == ["total", "2h30"]


def test_report_time_is_the_task_grouping_by_default(plan: Path) -> None:
    """`--by` is `task` by default."""
    assert run(plan, "report", "time").stdout == run(plan, "report", "time", "--by", "task").stdout


@pytest.mark.parametrize(
    ("period", "total"),
    [
        (["--from", "2026-12-28", "--to", "2026-12-29"], "2h30"),
        (["--from", "2026-12-29", "--to", "2026-12-29"], "2h30"),
        (["--from", "2026-12-30", "--to", "2026-12-31"], "0h00"),
        (["--to", "2026-12-28"], "0h00"),
    ],
    ids=["last-day-included", "one-day", "after", "before-the-time"],
)
def test_report_time_includes_both_days_of_its_period(
    plan: Path, period: list[str], total: str
) -> None:
    """The period includes its first and its last day; each bound omitted keeps its default."""
    result = run(plan, "report", "time", *period)
    assert result.exit_code == 0, result.stderr
    assert result.stdout.splitlines()[-1].split() == ["total", total]


def test_report_time_refuses_a_period_that_ends_before_it_starts(plan: Path) -> None:
    """`--to` before `--from` exits with 2."""
    result = run(plan, "report", "time", "--from", "2026-12-29", "--to", "2026-12-28")
    assert result.exit_code == 2 and "falls before --from" in result.stderr


def test_report_time_gives_the_verification_of_a_reviewed_task(plan: Path) -> None:
    """The 45 minutes on `review-code`, whose request holds a review, are its verification, in the
    column of their own."""
    path = plan / CLOCK
    path.write_text(
        path.read_text()
        + "  - {at: 2026-12-30T09:00+01:00, event: start, task: {id: review-code}}\n"
        + "  - {at: 2026-12-30T09:45+01:00, event: stop}\n"
    )
    result = run(plan, "report", "time")
    assert "review-code     0h45  0h45" in result.stdout.splitlines()
    assert result.stdout.splitlines()[-1].split() == ["total", "3h15"]


def test_report_time_gives_the_unresolved_time_a_line(plan: Path) -> None:
    """A clock entry whose target names no task and no work package counts in the total and in the
    line `unresolved`, and in no row."""
    path = plan / CLOCK
    path.write_text(
        path.read_text()
        + "  - {at: 2026-12-30T09:00+01:00, event: start, task: {id: absent}}\n"
        + "  - {at: 2026-12-30T09:20+01:00, event: stop}\n"
    )
    rows = run(plan, "report", "time").stdout.splitlines()
    assert rows[-2].split() == ["unresolved", "0h20"]
    assert rows[-1].split() == ["total", "2h50"]
    assert "absent" not in "\n".join(rows)


def test_report_time_json_gives_durations_of_iso_8601(plan: Path) -> None:
    """`--format json` gives the period, the grouping, the rows and the remainders as durations of
    ISO 8601."""
    result = run(plan, "report", "time", "--format", "json")
    assert json.loads(result.stdout) == {
        "from": "2026-12-28",
        "to": "2027-01-03",
        "by": "task",
        "rows": [{"key": "write-common", "time": "PT1H30M", "verification": None}],
        "none": "PT1H",
        "unresolved": "PT0M",
        "total": "PT2H30M",
    }


@pytest.mark.parametrize(
    "arguments",
    [["list", "--all"], ["report", "time"], ["report", "time", "--format", "json"]],
)
def test_printing_commands_write_no_file(plan: Path, arguments: list[str]) -> None:
    """`list` and `report time` leave every file of the plan as written, a reopened recurring task
    included."""
    before = snapshot(plan.parent)
    assert run(plan, *arguments).exit_code == 0
    assert snapshot(plan.parent) == before
