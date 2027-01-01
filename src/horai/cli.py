"""
Command-line interface of horai.

Commands
--------
check : Validate the files of a plan and the references between its records.
start : Mark the start of work on a task, or on a work package for work without a task.
stop : Mark the stop of work.
info : Print diagnostic information.

The options ``--root`` and ``--config`` and the exit statuses follow the conventions of the command
line of the workspace: 0 on success, 1 when a check finds a problem, 2 for a wrong command line or
configuration.
"""

from __future__ import annotations

import json
import os
import re
from datetime import date, datetime, time, timedelta
from enum import StrEnum
from pathlib import Path

import typer
from anagraphe_read import Target

from . import __version__, info
from .tracking.checks import check_tracking
from .tracking.checks.clock import TARGET_FAMILIES
from .tracking.io.clock_writer import append_clock_entry
from .tracking.io.config import Configuration, ConfigurationError, resolve_configuration
from .tracking.io.schemas import SchemaSet
from .tracking.io.writing import WriteRefused
from .tracking.issues import Severity, render_issues
from .tracking.formats import Family
from .tracking.loader import LoadedPlan, clock_repository, load_plan
from .tracking.records.clock import ClockEntry, ClockEvent
from .tracking.records.events import EventName
from .tracking.records.work import Task, WorkPackage
from .tracking.resolution import Named, NameIndex, Status
from .tracking.status import default_period_starts, record_status, task_status
from .tracking.time import parse_date, parse_timestamp

app = typer.Typer(add_completion=False, no_args_is_help=True)

ROOT_OPTION = typer.Option(
    None, "--root", "-r", help="Folder from which the configuration is found."
)
CONFIG_OPTION = typer.Option(
    None,
    "--config",
    "-c",
    help="Configuration file of horai; by default the file named by HORAI_CONFIG, else horai.yml "
    "at the root, in its .config/ or in its config/.",
)
DATE_OPTION = typer.Option(
    None, "--date", help="Day of the computation, in ISO 8601; today by default."
)
COMPUTATION_AT_OPTION = typer.Option(
    None,
    "--at",
    help="Moment of the computation: a time of day such as 14:00 on the day of --date, or a "
    "moment in ISO 8601, which fixes its own day; by default the end of the day, or now when "
    "earlier.",
)


class ReportFormat(StrEnum):
    """Formats of the report of `check`."""

    TEXT = "text"
    JSON = "json"


def _fail(message: str, status: int = 2) -> typer.Exit:
    """Print `message` to the standard error, and return the exit to raise."""
    typer.echo(f"horai: {message}", err=True)
    return typer.Exit(status)


def _configure(root: Path | None, config: Path | None) -> Configuration:
    """Resolve the configuration, or exit with status 2."""
    try:
        return resolve_configuration(root, config, os.environ, Path.cwd())
    except ConfigurationError as error:
        raise _fail(str(error)) from error


def _now(configuration: Configuration) -> datetime:
    """Return the current moment, in the time zone of the configuration."""
    return datetime.now(configuration.timezone).astimezone(configuration.timezone)


_TIME_OF_DAY = re.compile(r"\d{2}:\d{2}(:\d{2})?")
"""A time of day, `HH:MM` or `HH:MM:SS`, without an offset."""
_FULL_MOMENT = re.compile(r"\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}")
"""The start of a full moment in ISO 8601: a date and an hour."""


def _in_zone(naive: datetime, configuration: Configuration) -> datetime:
    """Return a moment without an offset in the time zone of the configuration, or in the local
    time zone when the configuration names none."""
    zone = configuration.timezone
    return naive.replace(tzinfo=zone) if zone else naive.astimezone()


def _point_in_time(
    day_text: str | None, at_text: str | None, configuration: Configuration, now: datetime
) -> tuple[date, datetime]:
    """Return the day and the moment of a command that computes, from `--date` and `--at`.

    The day is that of `--date`, today by default. `--at` holds a time of day, `HH:MM` or
    `HH:MM:SS`, which combines with that day in the time zone of the configuration, or a full
    moment in ISO 8601, which fixes its own day; a full moment without an offset takes the time
    zone of the configuration. Without `--at`, the moment is the end of the day, the start of the
    next day in the time zone of the configuration, or `now` when that end is later.

    Parameters
    ----------
    day_text : str | None
        The value of `--date`.
    at_text : str | None
        The value of `--at`.
    configuration : Configuration
        The configuration, whose time zone applies to a moment without an offset.
    now : datetime
        The current moment, in the time zone of the configuration, which the caller reads.

    Raises
    ------
    typer.Exit
        With status 2, for a value that is neither a date nor a moment, and for a full moment on
        another day than `--date`.
    """
    try:
        given = parse_date(day_text) if day_text else None
    except ValueError as error:
        raise _fail(f"--date: {error}") from error
    day = now.date() if given is None else given
    if at_text is None:
        end = _in_zone(datetime.combine(day + timedelta(days=1), time()), configuration)
        return day, min(end, now)
    if _TIME_OF_DAY.fullmatch(at_text):
        try:
            return day, _in_zone(datetime.combine(day, time.fromisoformat(at_text)), configuration)
        except ValueError as error:
            raise _fail(f"--at: {error}") from error
    if not _FULL_MOMENT.match(at_text):
        raise _fail(
            f"--at: {at_text!r} is neither a time of day such as 14:00 nor a moment in ISO 8601 "
            "such as 2026-12-31T14:00+01:00"
        )
    try:
        moment = datetime.fromisoformat(at_text)
    except ValueError as error:
        raise _fail(f"--at: {error}") from error
    if moment.tzinfo is None:
        moment = _in_zone(moment, configuration)
    if given is not None and moment.date() != given:
        raise _fail(f"--at: the moment {at_text} falls on another day than --date {given}")
    return moment.date(), moment


@app.command("check")
def cli_check(
    root: Path | None = ROOT_OPTION,
    config: Path | None = CONFIG_OPTION,
    day: str | None = DATE_OPTION,
    at: str | None = COMPUTATION_AT_OPTION,
    report: ReportFormat = typer.Option(
        ReportFormat.TEXT, "--format", help="Format of the report."
    ),
) -> None:
    """Validate the files of the plan and the references between its records."""
    configuration = _configure(root, config)
    asked, moment = _point_in_time(day, at, configuration, _now(configuration))
    loaded, found = load_plan(configuration, SchemaSet.load())
    issues = check_tracking(loaded, found, asked, moment)
    if report is ReportFormat.JSON:
        typer.echo(json.dumps([vars(issue) for issue in issues], indent=2, default=str))
    else:
        typer.echo(render_issues(issues))
    if any(issue.severity == Severity.ERROR for issue in issues):
        raise typer.Exit(1)


def _moment(at: str | None, configuration: Configuration) -> datetime:
    """Return the moment given by --at, in the configured zone when it has no offset, or now."""
    if at is None:
        return _now(configuration).replace(second=0, microsecond=0)
    try:
        moment = datetime.fromisoformat(at)
    except ValueError as error:
        raise _fail(f"--at: {error}") from error
    if moment.tzinfo is None:
        moment = (
            moment.replace(tzinfo=configuration.timezone)
            if configuration.timezone
            else moment.astimezone()
        )
    return parse_timestamp(moment.isoformat())


def _running(loaded: LoadedPlan) -> ClockEntry | None:
    """Return the entry `start` of the running session, or None when no session runs.

    The entries of every clock log of the plan are merged and sorted by their moment, as the time
    spent pairs them, and a session runs when the last of them is a `start`.
    """
    entries = sorted(
        (entry for log in loaded.plan.clock_logs for entry in log.entries), key=lambda e: e.at
    )
    return entries[-1] if entries and entries[-1].event is ClockEvent.START else None


_CLOSED = frozenset({EventName.COMPLETED, EventName.DROPPED})
"""The statuses of a task or of a work package on which `start` refuses to start work."""


def _closed(named: Named, day: date) -> EventName | None:
    """Return the status of a task or of a work package on `day` when it is completed or dropped,
    or None when work on it may start."""
    record = named.record
    if isinstance(record, Task):
        status = task_status(record, default_period_starts((record,), day), day).value
    elif isinstance(record, WorkPackage):
        status = record_status(record).value
    else:
        return None
    return status if status in _CLOSED else None


def _target_to_start(loaded: LoadedPlan, key: str, repository: str | None, day: date) -> Target:
    """Return the target `{id: key}` of a task or of a work package on which work may start.

    The target resolves from the repository of the clock logs, as the target of a clock entry does.

    Raises
    ------
    typer.Exit
        With status 2, when the key names no task and no work package, such as an appointment,
        which `planning` supplies, and when it names a task or a work package completed or dropped
        on `day`.
    """
    target = Target(id=key)
    resolution = NameIndex(loaded).resolve(target, repository)
    named = resolution.named if resolution.status is Status.FOUND else None
    if named is None or named.family not in TARGET_FAMILIES:
        raise _fail(f"no task or work package named {key}")
    closed = _closed(named, day)
    if closed is not None:
        kind = "work package" if named.family == Family.WORK_PACKAGE else "task"
        raise _fail(f"the {kind} {key} is {closed}")
    return target


AT_OPTION = typer.Option(None, "--at", help="Moment of the mark, in ISO 8601; now by default.")


@app.command("start")
def cli_start(
    task: str = typer.Argument(
        ..., help="Identifier of a task, or of a work package for work without a task."
    ),
    at: str | None = AT_OPTION,
    root: Path | None = ROOT_OPTION,
    config: Path | None = CONFIG_OPTION,
) -> None:
    """Mark the start of work on a task, or on a work package for work without a task; the task
    under way stops."""
    configuration = _configure(root, config)
    moment = _moment(at, configuration)
    loaded, _ = load_plan(configuration, SchemaSet.load())
    repository = clock_repository(configuration)
    target = _target_to_start(loaded, task, repository, moment.date())
    running = _running(loaded)
    if (
        running is not None
        and running.task is not None
        and running.task.normalized(repository) == target.normalized(repository)
    ):
        typer.echo(f"{task} is already running")
        return
    try:
        path = append_clock_entry(
            configuration.plan, ClockEntry(at=moment, event=ClockEvent.START, task=target)
        )
    except WriteRefused as error:
        raise _fail(str(error)) from error
    typer.echo(f"started {task} ({path.relative_to(configuration.plan)})")


@app.command("stop")
def cli_stop(
    at: str | None = AT_OPTION,
    root: Path | None = ROOT_OPTION,
    config: Path | None = CONFIG_OPTION,
) -> None:
    """Mark the stop of work on the task under way."""
    configuration = _configure(root, config)
    loaded, _ = load_plan(configuration, SchemaSet.load())
    running = _running(loaded)
    if running is None or running.task is None:
        typer.echo("no task is running")
        return
    try:
        append_clock_entry(
            configuration.plan, ClockEntry(at=_moment(at, configuration), event=ClockEvent.STOP)
        )
    except WriteRefused as error:
        raise _fail(str(error)) from error
    typer.echo(f"stopped {running.task.id}")


@app.command("info")
def cli_info() -> None:
    """Display version and platform diagnostics."""
    typer.echo(info())


def _print_version(value: bool) -> None:
    """Print the version string and exit before any command is required."""
    if value:
        typer.echo(__version__)
        raise typer.Exit()


@app.callback()
def main_callback(  # pylint: disable=unused-argument  # typer reads the option
    version: bool = typer.Option(
        False,
        "--version",
        "-v",
        callback=_print_version,
        is_eager=True,
        help="Show the package version and exit.",
    )
) -> None:
    """Organize tasks, priorities and schedules from the YAML records of a plan."""
