"""
The commands that print values of `tracking`: `list` and `report time`, each in text or in JSON.

Neither command writes a file: a recurring task that its rule opened again reads as `reopened`
until a writing command names it.

`list` gives the open tasks of the plan, a task whose status on the day is neither `completed` nor
`dropped`, under at least one filter, since a complete list would restore the competition among
tasks that the commitment removes. The filters combine, and `--all` replaces them:

- a folder, relative to the current folder, holds the file of the task;
- `--due DATE`: the `deadline.due_by` or the `intended_by` of the task falls on or before the date;
- `--waiting`: the task awaits a response, by the rule on the waiting.

The tasks of the archive are not listed. The lines follow the files, then, within a file, the tasks
of the work packages before the loose tasks, each in the order of the file.

`report time` sums the time spent over a period of days, both included, the week from Monday to
Sunday that holds the day of the command by default, per task, per parent, per output or per day.
The time of verification of a task whose request holds a review takes a column of its own. The
time that the grouping assigns to no row, and the unresolved time of the clock entries whose target
names no task and no work package, each take a line, and a last line gives the total.
"""

from __future__ import annotations

import json
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from datetime import date, timedelta
from enum import StrEnum
from typing import TypeVar
from pathlib import Path

import typer

from ..tracking.formats import Family
from ..tracking.readiness import awaits_response
from ..tracking.records.work import Overhead, Task
from ..tracking.status import default_period_starts, task_status
from ..tracking.target_output import ManagementOutput
from ..tracking.time import format_duration, parse_date
from ..tracking.time_spent import Period, RecordRef, TimeSpent
from . import (
    CLOSED,
    COMPUTATION_AT_OPTION,
    CONFIG_OPTION,
    DATE_OPTION,
    FORMAT_OPTION,
    ROOT_OPTION,
    ReportFormat,
    app,
    configure,
    current_moment,
    fail,
    load,
    point_in_time,
)

_Key = TypeVar("_Key")

# --- list ----------------------------------------------------------------------------------------


@dataclass(frozen=True)
class ListedTask:
    """One line of `list`: an open task with its status and its file."""

    key: str
    """The identifier of the task."""
    status: str
    """The status of the task on the day."""
    action: str
    """The action of the task, or its question."""
    file: str
    """The file of the task, relative to the root of the plan."""


def _parsed_day(option: str, text: str) -> date:
    """Return the date of an option, or exit with status 2."""
    try:
        return parse_date(text)
    except ValueError as error:
        raise fail(f"{option}: {error}") from error


def _due(task: Task, limit: date) -> bool:
    """Whether the `deadline.due_by` or the `intended_by` of a task falls on or before `limit`."""
    dates = [task.intended_by, None if task.deadline is None else task.deadline.due_by]
    return any(found is not None and found <= limit for found in dates)


def _render_list(listed: Sequence[ListedTask], report: ReportFormat) -> str:
    """Write the lines of `list`, or their JSON list."""
    if report is ReportFormat.JSON:
        return json.dumps([vars(item) for item in listed], indent=2)
    if not listed:
        return ""
    keys = max(len(item.key) for item in listed)
    statuses = max(len(item.status) for item in listed)
    return "\n".join(
        f"{item.key:<{keys}}  {item.status:<{statuses}}  {item.action}  ({item.file})"
        for item in listed
    )


@app.command("list")
def cli_list(  # pylint: disable=too-many-arguments,too-many-positional-arguments,too-many-locals
    folder: Path | None = typer.Argument(
        None, help="Folder, relative to the current folder, under which the files of the tasks lie."
    ),
    due: str | None = typer.Option(
        None, "--due", help="Date on or before which the deadline or intended_by of a task falls."
    ),
    awaiting: bool = typer.Option(False, "--waiting", help="The tasks that await a response."),
    every: bool = typer.Option(False, "--all", help="Every open task, in place of the filters."),
    day: str | None = DATE_OPTION,
    at: str | None = COMPUTATION_AT_OPTION,
    report: ReportFormat = FORMAT_OPTION,
    root: Path | None = ROOT_OPTION,
    config: Path | None = CONFIG_OPTION,
) -> None:
    """List the open tasks under a folder, due by a date or awaiting a response, or --all."""
    filtered = folder is not None or due is not None or awaiting
    if not filtered and not every:
        raise fail(
            "list requires a filter: a FOLDER, --due DATE or --waiting; --all lists every open task"
        )
    if filtered and every:
        raise fail("list: --all replaces the filters; give either --all or the filters")
    configuration = configure(root, config)
    asked, _ = point_in_time(day, at, configuration, current_moment(configuration))
    limit = None if due is None else _parsed_day("--due", due)
    under = None if folder is None else (Path.cwd() / folder).resolve()
    if under is not None and not under.is_dir():
        raise fail(f"list: the folder {folder} does not exist")
    loaded, index = load(configuration)
    plan = loaded.plan
    tasks = [
        *(task for package in plan.work_packages.values() for task in package.tasks.values()),
        *plan.tasks.values(),
    ]
    starts = default_period_starts(tasks, asked)
    listed: list[ListedTask] = []
    for task in tasks:
        status = task_status(task, starts, asked).value
        origin = loaded.origins.get((Family.TASK, task.key))
        if status in CLOSED or origin is None:
            continue
        path = (configuration.root / origin.path).resolve()
        if under is not None and not path.is_relative_to(under):
            continue
        if limit is not None and not _due(task, limit):
            continue
        if awaiting and not awaits_response(task, loaded, index, starts, asked):
            continue
        action = task.action if task.action is not None else task.question or ""
        listed.append(ListedTask(task.key, str(status), action, origin.path))
    listed.sort(key=lambda item: item.file)
    text = _render_list(listed, report)
    if text:
        typer.echo(text)


# --- report time ---------------------------------------------------------------------------------

report_app = typer.Typer(no_args_is_help=True, help="Report the values that the plan records.")
app.add_typer(report_app, name="report")


class Grouping(StrEnum):
    """The groups of `report time`."""

    TASK = "task"
    PARENT = "parent"
    OUTPUT = "output"
    DAY = "day"


_NONE_LABELS: Mapping[Grouping, str] = {
    Grouping.TASK: "no task",
    Grouping.PARENT: "no parent",
    Grouping.OUTPUT: "no output",
}
"""The label of the time that each grouping assigns to no row: the time on a work package without a
task, of a loose task without a parent, or without a target output."""


def hours(value: timedelta) -> str:
    """Write a duration in hours and minutes, rounded to the minute.

    Examples
    --------
    >>> hours(timedelta(hours=2, minutes=5)), hours(timedelta(minutes=45)), hours(timedelta(0))
    ('2h05', '0h45', '0h00')
    """
    minutes = round(value.total_seconds() / 60)
    return f"{minutes // 60}h{minutes % 60:02d}"


def _label(key: object) -> str:
    """Return the label of a row: the key of a record, `overhead`, the management output of a
    record of the overhead, or a day."""
    if isinstance(key, RecordRef):
        return key.key
    if isinstance(key, (Overhead, ManagementOutput)):
        return str(key)
    if isinstance(key, date):
        return key.isoformat()
    return str(key)


def _labelled(grouped: Mapping[_Key, timedelta]) -> dict[str, timedelta]:
    """Key the rows of a grouping by their labels."""
    return {_label(key): length for key, length in grouped.items()}


@dataclass(frozen=True)
class TimeReport:
    """The time spent over a period, grouped, with its remainders and its total."""

    period: Period
    """The days of the report, both included."""
    by: Grouping
    """The grouping of the rows."""
    rows: tuple[tuple[str, timedelta, timedelta | None], ...]
    """Each row: its label, its time, and, per task, its time of verification or None."""
    none: timedelta
    """The resolved time that the grouping assigns to no row."""
    unresolved: timedelta
    """The time of the clock entries whose target names no task and no work package."""
    total: timedelta
    """The time of every span over the period."""


def time_report(time: TimeSpent, period: Period, by: Grouping) -> TimeReport:
    """Group the time spent over `period` by `by`."""
    labelled: dict[str, timedelta]
    if by is Grouping.TASK:
        labelled = _labelled(time.by_task())
    elif by is Grouping.PARENT:
        labelled = _labelled(time.by_parent())
    elif by is Grouping.OUTPUT:
        labelled = _labelled(time.by_output())
    else:
        labelled = _labelled(time.by_day())
    verifications = time.verifications() if by is Grouping.TASK else {}
    rows = sorted((label, length, verifications.get(label)) for label, length in labelled.items())
    total = sum(time.by_day().values(), timedelta(0))
    unresolved = sum(time.unresolved().values(), timedelta(0))
    none = total - unresolved - sum(labelled.values(), timedelta(0))
    if by is Grouping.DAY:
        none = timedelta(0)
    return TimeReport(period, by, tuple(rows), none, unresolved, total)


def _render_report(report: TimeReport, form: ReportFormat) -> str:
    """Write a report of time in text, or as a JSON object."""
    if form is ReportFormat.JSON:
        rows: list[dict[str, str | None]] = []
        for label, length, verification in report.rows:
            row: dict[str, str | None] = {"key": label, "time": format_duration(length)}
            if report.by is Grouping.TASK:
                row["verification"] = (
                    None if verification is None else format_duration(verification)
                )
            rows.append(row)
        return json.dumps(
            {
                "from": report.period.first.isoformat(),
                "to": report.period.last.isoformat(),
                "by": str(report.by),
                "rows": rows,
                "none": format_duration(report.none),
                "unresolved": format_duration(report.unresolved),
                "total": format_duration(report.total),
            },
            indent=2,
        )
    lines: list[tuple[str, str, str]] = [(str(report.by), "time", "verification")]
    for label, length, verification in report.rows:
        lines.append((label, hours(length), "" if verification is None else hours(verification)))
    if report.none:
        lines.append((_NONE_LABELS[report.by], hours(report.none), ""))
    if report.unresolved:
        lines.append(("unresolved", hours(report.unresolved), ""))
    lines.append(("total", hours(report.total), ""))
    if report.by is not Grouping.TASK:
        lines = [(label, length, "") for label, length, _ in lines]
        lines[0] = (str(report.by), "time", "")
    width = max(len(label) for label, _, _ in lines)
    heading = f"Time from {report.period.first} to {report.period.last}, by {report.by}"
    body = [f"{label:<{width}}  {length:>6}  {extra}".rstrip() for label, length, extra in lines]
    return "\n".join([heading, *body])


def _period(day: date, first: str | None, last: str | None) -> Period:
    """Return the period of `--from` and `--to`, each bound by default the Monday or the Sunday of
    the week that holds `day`.

    Raises
    ------
    typer.Exit
        With status 2, for a bound that is not a date, and for a last day before the first.
    """
    monday = day - timedelta(days=day.weekday())
    start = monday if first is None else _parsed_day("--from", first)
    end = monday + timedelta(days=6) if last is None else _parsed_day("--to", last)
    if end < start:
        raise fail(f"report time: --to {end} falls before --from {start}")
    return Period(start, end)


@report_app.command("time")
def cli_report_time(  # pylint: disable=too-many-arguments,too-many-positional-arguments
    first: str | None = typer.Option(
        None, "--from", help="First day of the period, included; the Monday of the week by default."
    ),
    last: str | None = typer.Option(
        None, "--to", help="Last day of the period, included; the Sunday of the week by default."
    ),
    by: Grouping = typer.Option(Grouping.TASK, "--by", help="Grouping of the rows."),
    report: ReportFormat = FORMAT_OPTION,
    day: str | None = DATE_OPTION,
    at: str | None = COMPUTATION_AT_OPTION,
    root: Path | None = ROOT_OPTION,
    config: Path | None = CONFIG_OPTION,
) -> None:
    """Report the time spent over a period, per task, parent, output or day."""
    configuration = configure(root, config)
    asked, moment = point_in_time(day, at, configuration, current_moment(configuration))
    period = _period(asked, first, last)
    loaded, index = load(configuration)
    time = TimeSpent(loaded, index, moment, period)
    typer.echo(_render_report(time_report(time, period, by), report))
