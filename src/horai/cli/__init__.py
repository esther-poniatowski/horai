"""
Command-line interface of horai.

Commands
--------
check : Validate the files of a plan and the references between its records.
list : List the open tasks of a plan under a filter.
capture : Append an entry to the inbox.
start : Mark the start of work on a task, or on a work package for work without a task.
stop : Mark the stop of work.
complete, drop, release, retire, pause, resume, acknowledge, delegate : Append one event.
report time : Report the time spent over a period.
info : Print diagnostic information.

This module holds the application, the options and the helpers that the commands share, the
commands `check` and `info`, and the option `--version`. The modules `marks`, `events`, `capture`
and `reports` hold the other commands, and register them on the application when this module
imports them, at its end.

The options ``--root`` and ``--config`` and the exit statuses follow the conventions of the command
line of the workspace: 0 on success, 1 when `check` finds an error, 2 for a wrong command line or
configuration, and for a write that a writer refuses.

Every command that reads a point in time takes its day from ``--date`` and its moment from
``--at``. A command that computes takes, without ``--at``, the end of the day or the current moment
when that end is later; a command that records a mark or an event takes, without ``--at``, the
current moment, and refuses ``--date`` alone.
"""

from __future__ import annotations

import json
import os
import re
from dataclasses import dataclass
from datetime import date, datetime, time, timedelta
from enum import StrEnum
from pathlib import Path

import typer

from .. import __version__, info
from ..tracking.checks import check_tracking
from ..tracking.formats import NAMED, Family
from ..tracking.io.config import Configuration, ConfigurationError, resolve_configuration
from ..tracking.io.schemas import SchemaSet
from ..tracking.issues import Severity, render_issues
from ..tracking.loader import LoadedPlan, load_plan
from ..tracking.records.events import EventName
from ..tracking.records.outputs import Asset, Deliverable, EndeavorRecord
from ..tracking.records.work import Task, WorkPackage
from ..tracking.resolution import Named, NameIndex
from ..tracking.status import RecordStatus, default_period_starts, record_status, task_status
from ..tracking.time import parse_date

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
RECORD_DATE_OPTION = typer.Option(
    None,
    "--date",
    help="Day of the mark or of the event, in ISO 8601, with a time of day in --at; refused "
    "without --at.",
)
RECORD_AT_OPTION = typer.Option(
    None,
    "--at",
    help="Moment of the mark or of the event: a time of day such as 14:00 on the day of --date, "
    "today by default, or a moment in ISO 8601, which fixes its own day; now by default.",
)


class ReportFormat(StrEnum):
    """Formats of a report: the text for a reader, or JSON for a program."""

    TEXT = "text"
    JSON = "json"


FORMAT_OPTION = typer.Option(ReportFormat.TEXT, "--format", help="Format of the report.")


def fail(message: str, status: int = 2) -> typer.Exit:
    """Print `message` to the standard error, and return the exit to raise."""
    typer.echo(f"horai: {message}", err=True)
    return typer.Exit(status)


def configure(root: Path | None, config: Path | None) -> Configuration:
    """Resolve the configuration, or exit with status 2."""
    try:
        return resolve_configuration(root, config, os.environ, Path.cwd())
    except ConfigurationError as error:
        raise fail(str(error)) from error


def current_moment(configuration: Configuration) -> datetime:
    """Return the current moment, in the time zone of the configuration.

    Every command reads the current moment through this function alone, so that a test replaces
    it once.
    """
    return datetime.now(configuration.timezone).astimezone(configuration.timezone)


def shown(path: Path, configuration: Configuration) -> str:
    """Return `path` relative to the root of the plan, as a command prints a file that it writes
    and as an issue names a file."""
    return os.path.relpath(path, configuration.root)


# --- Day and moment ------------------------------------------------------------------------------

_TIME_OF_DAY = re.compile(r"\d{2}:\d{2}(:\d{2})?")
"""A time of day, `HH:MM` or `HH:MM:SS`, without an offset."""
_FULL_MOMENT = re.compile(r"\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}")
"""The start of a full moment in ISO 8601: a date and an hour."""


def _in_zone(naive: datetime, configuration: Configuration) -> datetime:
    """Return a moment without an offset in the time zone of the configuration, or in the local
    time zone when the configuration names none."""
    zone = configuration.timezone
    return naive.replace(tzinfo=zone) if zone else naive.astimezone()


def _given_day(day_text: str | None) -> date | None:
    """Return the day of `--date`, or None when the option is absent.

    Raises
    ------
    typer.Exit
        With status 2, for a value that is not a date in ISO 8601.
    """
    try:
        return parse_date(day_text) if day_text else None
    except ValueError as error:
        raise fail(f"--date: {error}") from error


def _moment_of(
    at_text: str, given: date | None, day: date, configuration: Configuration
) -> datetime:
    """Return the moment of `--at`: a time of day on `day`, or a full moment on its own day.

    Raises
    ------
    typer.Exit
        With status 2, for a value that is neither a time of day nor a moment, and for a full
        moment on another day than `given`, the day of `--date`.
    """
    if _TIME_OF_DAY.fullmatch(at_text):
        try:
            return _in_zone(datetime.combine(day, time.fromisoformat(at_text)), configuration)
        except ValueError as error:
            raise fail(f"--at: {error}") from error
    if not _FULL_MOMENT.match(at_text):
        raise fail(
            f"--at: {at_text!r} is neither a time of day such as 14:00 nor a moment in ISO 8601 "
            "such as 2026-12-31T14:00+01:00"
        )
    try:
        moment = datetime.fromisoformat(at_text)
    except ValueError as error:
        raise fail(f"--at: {error}") from error
    if moment.tzinfo is None:
        moment = _in_zone(moment, configuration)
    if given is not None and moment.date() != given:
        raise fail(f"--at: the moment {at_text} falls on another day than --date {given}")
    return moment


def point_in_time(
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
    given = _given_day(day_text)
    day = now.date() if given is None else given
    if at_text is None:
        end = _in_zone(datetime.combine(day + timedelta(days=1), time()), configuration)
        return day, min(end, now)
    moment = _moment_of(at_text, given, day, configuration)
    return moment.date(), moment


def recorded_time(
    day_text: str | None, at_text: str | None, configuration: Configuration, now: datetime
) -> tuple[date, datetime | None]:
    """Return the day of a mark or of an event, and the moment that `--at` gives, or None.

    Without `--at`, the day is that of `now`, and no moment is given: a mark then takes `now`, and
    an event states its day alone. `--at` is read as `point_in_time` reads it.

    Raises
    ------
    typer.Exit
        With status 2, for `--date` without `--at`, and for the values that `point_in_time`
        refuses.
    """
    given = _given_day(day_text)
    if at_text is None:
        if given is not None:
            raise fail(
                "--date needs --at: a mark or an event without --at takes the current moment; "
                "give the time of day in --at"
            )
        return now.date(), None
    moment = _moment_of(at_text, given, now.date() if given is None else given, configuration)
    return moment.date(), moment


def timestamp(moment: datetime) -> str:
    """Write a moment as a record states it, in ISO 8601 with its offset, to the minute, or to the
    second when it states seconds.

    Examples
    --------
    >>> from datetime import timezone
    >>> paris = timezone(timedelta(hours=1))
    >>> timestamp(datetime(2026, 12, 31, 9, 5, tzinfo=paris))
    '2026-12-31T09:05+01:00'
    >>> timestamp(datetime(2026, 12, 31, 9, 5, 30, tzinfo=paris))
    '2026-12-31T09:05:30+01:00'
    """
    return moment.isoformat(timespec="seconds" if moment.second else "minutes")


# --- Records named by a key ----------------------------------------------------------------------


@dataclass(frozen=True)
class KeyedRecord:
    """A record named by a key of the command line, with the file that holds it."""

    named: Named
    """The record, as the index of the named records designates it."""
    path: Path
    """The absolute path of the file that holds the record."""
    relative: str
    """That file relative to the root of the plan, as the command prints it."""


def resolve_key(index: NameIndex, key: str, kind: str = "record") -> Named:
    """Return the record that a key of the command line names, across the plan.

    A bare identifier is unique in the plan, so the key names one record of any repository.
    `kind` names, in the message of a key that names no record, the records that the command
    takes.

    Raises
    ------
    typer.Exit
        With status 2, for a key whose record is excluded, and for a key that names no record.
    """
    if key in index.excluded:
        raise fail(
            f"the record {key} is excluded: it fails its schema, or several records hold its "
            "identifier; horai check names the defect"
        )
    named = index.records.get(key)
    if named is None or named.record is None or named.family not in NAMED:
        raise fail(f"no {kind} named {key}")
    return named


def record_file(loaded: LoadedPlan, configuration: Configuration, named: Named) -> KeyedRecord:
    """Return a record with the file that holds it, its origin in the loaded plan."""
    origin = loaded.origins[(Family(named.family), named.key)]
    return KeyedRecord(named, configuration.root / origin.path, origin.path)


def status_on(named: Named, day: date) -> RecordStatus | None:
    """Return the status of a task, a work package or a record of output on `day`, or None for a
    record whose status no event gives, such as a wait."""
    record = named.record
    if isinstance(record, Task):
        return task_status(record, default_period_starts((record,), day), day)
    if isinstance(record, (WorkPackage, Deliverable, Asset, EndeavorRecord)):
        return record_status(record)
    return None


CLOSED = frozenset({EventName.COMPLETED, EventName.DROPPED})
"""The statuses of a task that no longer counts as open."""


def load(configuration: Configuration) -> tuple[LoadedPlan, NameIndex]:
    """Load the plan of the configuration, and index its named records."""
    loaded, _ = load_plan(configuration, SchemaSet.load())
    return loaded, NameIndex(loaded)


# --- Commands ------------------------------------------------------------------------------------


@app.command("check")
def cli_check(
    root: Path | None = ROOT_OPTION,
    config: Path | None = CONFIG_OPTION,
    day: str | None = DATE_OPTION,
    at: str | None = COMPUTATION_AT_OPTION,
    report: ReportFormat = FORMAT_OPTION,
) -> None:
    """Validate the files of the plan and the references between its records."""
    configuration = configure(root, config)
    asked, moment = point_in_time(day, at, configuration, current_moment(configuration))
    loaded, found = load_plan(configuration, SchemaSet.load())
    issues = check_tracking(loaded, found, asked, moment)
    if report is ReportFormat.JSON:
        typer.echo(json.dumps([vars(issue) for issue in issues], indent=2, default=str))
    else:
        typer.echo(render_issues(issues))
    if any(issue.severity == Severity.ERROR for issue in issues):
        raise typer.Exit(1)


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
    """Track the work of a plan from its YAML records: its tasks, its events and the time spent."""


# The modules of the other commands read the names above, and register their commands on `app`.
# pylint: disable=wrong-import-position,cyclic-import
from . import capture, events, marks, reports  # noqa: E402

# pylint: enable=wrong-import-position,cyclic-import


@app.command("info")
def cli_info() -> None:
    """Display version and platform diagnostics."""
    typer.echo(info())


__all__ = ["app", "capture", "events", "marks", "reports"]
