"""
Command-line interface of horai.

Commands
--------
check : Validate the files of a plan and the references between its records.
next : Apply the selection rule and print the candidates, in tiers.
view week : Print the view of the current week.
start : Mark the start of work on a task.
stop : Mark the stop of work.
stages : Create the milestones of the stages that the active deliverables have reached.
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

from . import __version__, info
from .domain.records import WEEKDAYS, ClockEntry, Plan
from .domain.time import parse_date, parse_timestamp
from .io.clock_writer import ClockFileError, append_clock_entry
from .io.config import Configuration, ConfigurationError, resolve_configuration
from .io.loader import Discovery, load_plan
from .io.actions_writer import ActionsFileError, append_stage_milestone
from .io.schemas import SchemaSet
from .issues import Issue, Severity
from .render.text import render_issues, render_selection, render_week
from .rules.calendar import calendar_day
from .rules.calendar_checks import appointment_ids
from .rules.selection import marked, select
from .rules.stages import missing_stages
from .rules.time_spent import spans
from .tracking.checks import check_tracking
from .tracking.loader import load_plan as load_tracking

app = typer.Typer(add_completion=False, no_args_is_help=True)
view_app = typer.Typer(no_args_is_help=True, help="Print a view of the plan.")
app.add_typer(view_app, name="view")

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


def _day(value: str | None, configuration: Configuration) -> date:
    """Return the day given by --date, or today."""
    try:
        return parse_date(value) if value else _now(configuration).date()
    except ValueError as error:
        raise _fail(f"--date: {error}") from error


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


def _load(configuration: Configuration) -> tuple[Plan, list[Issue]]:
    """Load the plan named by the configuration."""
    return load_plan(
        configuration.plan,
        SchemaSet.load(),
        Discovery(
            configuration.record_roots,
            configuration.exclude,
            configuration.root,
            configuration.actions_file,
        ),
    )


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
    loaded, found = load_tracking(configuration, SchemaSet.load())
    issues = check_tracking(loaded, found, asked, moment)
    if report is ReportFormat.JSON:
        typer.echo(json.dumps([vars(issue) for issue in issues], indent=2, default=str))
    else:
        typer.echo(render_issues(issues))
    if any(issue.severity == Severity.ERROR for issue in issues):
        raise typer.Exit(1)


def _low_energy(plan: Plan, moment: datetime) -> bool:
    """Whether `moment` lies outside the hours of high energy that the profile states."""
    if plan.profile is None or not plan.profile.energy:
        return False
    minute = moment.hour * 60 + moment.minute
    hours = plan.profile.energy.get(WEEKDAYS[moment.weekday()], ())
    return not any(start <= minute < end for start, end in hours)


def _current_stream(plan: Plan, moment: datetime) -> str | None:
    """Return the stream of the block of the calendar that holds `moment`, or None."""
    for block in calendar_day(plan, moment.date()).blocks():
        start = datetime.combine(moment.date(), block.start, moment.tzinfo)
        if start <= moment < start + block.length:
            return block.stream
    return None


@app.command("next")
def cli_next(
    stream: str | None = typer.Option(None, "--stream", help="Stream of the current block."),
    root: Path | None = ROOT_OPTION,
    config: Path | None = CONFIG_OPTION,
    day: str | None = DATE_OPTION,
) -> None:
    """Apply the selection rule and print the candidates, in tiers."""
    configuration = _configure(root, config)
    plan, _ = _load(configuration)
    now = _now(configuration)
    on = _day(day, configuration)
    work = spans(plan.clock, now)
    if stream is None and marked(plan) == (None, None):
        stream = _current_stream(plan, now)
        if stream is None:
            raise _fail("no block of the calendar holds this moment; name the stream with --stream")
    if stream is not None and plan.profile and stream not in plan.profile.streams:
        raise _fail(f"no stream {stream} in the profile")
    selection = select(plan, on, stream, work, low_energy=_low_energy(plan, now))
    typer.echo(render_selection(selection, stream))


@view_app.command("week")
def cli_view_week(
    root: Path | None = ROOT_OPTION,
    config: Path | None = CONFIG_OPTION,
    day: str | None = DATE_OPTION,
) -> None:
    """Print the view of the current week."""
    configuration = _configure(root, config)
    plan, _ = _load(configuration)
    work = spans(plan.clock, _now(configuration))
    typer.echo(render_week(plan, _day(day, configuration), work))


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


def _running(plan: Plan) -> str | None:
    """Return the task under way, from the last clock entry, or None."""
    entries = sorted(plan.clock, key=lambda e: e.at)
    return entries[-1].task if entries and entries[-1].event == "start" else None


AT_OPTION = typer.Option(None, "--at", help="Moment of the mark, in ISO 8601; now by default.")


@app.command("start")
def cli_start(
    task: str = typer.Argument(
        ..., help="Identifier of a task, of a milestone or a question, or of an appointment."
    ),
    at: str | None = AT_OPTION,
    root: Path | None = ROOT_OPTION,
    config: Path | None = CONFIG_OPTION,
) -> None:
    """Mark the start of work on a task; the task under way stops."""
    configuration = _configure(root, config)
    plan, _ = _load(configuration)
    found = plan.find_task(task)
    if found is None and task not in plan.items and task not in appointment_ids(plan):
        raise _fail(f"no task, milestone or appointment named {task}")
    if found is not None and not found[1].is_open:
        raise _fail(f"the task {task} is completed")
    if _running(plan) == task:
        typer.echo(f"{task} is already running")
        return
    try:
        path = append_clock_entry(
            configuration.plan, ClockEntry(_moment(at, configuration), "start", task)
        )
    except ClockFileError as error:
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
    plan, _ = _load(configuration)
    running = _running(plan)
    if running is None:
        typer.echo("no task is running")
        return
    try:
        append_clock_entry(configuration.plan, ClockEntry(_moment(at, configuration), "stop"))
    except ClockFileError as error:
        raise _fail(str(error)) from error
    typer.echo(f"stopped {running}")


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


def _deliverable_folder(plan: Plan, deliverable: str, configuration: Configuration) -> Path:
    """Return the folder whose store holds the milestones of `deliverable`.

    A deliverable of the central folder has its milestones in the central store, `plan/`; a
    distributed one, in the store of its own folder.
    """
    source = plan.sources.get(deliverable, "")
    if source.startswith("plan/deliverables/") and (configuration.plan / source).is_file():
        return configuration.plan / "plan"
    return (configuration.root / source).parent


# A command of Typer takes each option as a parameter.
@app.command("stages")
def cli_stages(  # pylint: disable=too-many-arguments,too-many-positional-arguments
    deliverable: str | None = typer.Option(
        None, "--deliverable", help="Identifier of the one deliverable to examine."
    ),
    stream: str | None = typer.Option(
        None, "--stream", help="Stream of the milestones whose deliverable has no shared stream."
    ),
    into: Path | None = typer.Option(
        None,
        "--into",
        help="Folder whose store receives the milestones; that of the deliverable by default.",
    ),
    dry_run: bool = typer.Option(False, "--dry-run", help="List the missing stages only."),
    root: Path | None = ROOT_OPTION,
    config: Path | None = CONFIG_OPTION,
) -> None:
    """Create the milestones of the stages that the active deliverables have reached."""
    configuration = _configure(root, config)
    plan, _ = _load(configuration)
    if deliverable is not None and deliverable not in plan.deliverables:
        raise _fail(f"no deliverable named {deliverable}")
    if stream is not None and plan.profile and stream not in plan.profile.streams:
        raise _fail(f"no stream {stream} in the profile")
    missing = missing_stages(plan, deliverable)
    if not missing:
        typer.echo("no stage is missing")
        return
    unplaced = []
    for milestone in missing:
        chosen = milestone.stream or stream
        if chosen is None:
            unplaced.append(milestone.name)
            continue
        if dry_run:
            typer.echo(f"missing {milestone.name} ({chosen})")
            continue
        store = (into or _deliverable_folder(plan, milestone.deliverable.id, configuration)) / (
            configuration.actions_file
        )
        try:
            path = append_stage_milestone(store, milestone, chosen)
        except ActionsFileError as error:
            raise _fail(str(error)) from error
        typer.echo(f"added {milestone.name} to {path}")
    if unplaced:
        raise _fail(
            "the milestones of these deliverables share no stream; name it with --stream: "
            + ", ".join(unplaced)
        )
