"""
The commands `start` and `stop`, which mark the start and the stop of work in the clock log.

`start` names a task, or a work package for work without a task. When that record has no event
`started`, the command first appends `started`, with the day and the moment of the mark, to the
record; a later start writes the clock entry alone. A recurring task that its rule opened again
first receives the event `reopened`, dated on the day on which the rule opened it. The events are
written before the clock entry, so a refused entry leaves the events written, and the message says
so.
"""

from __future__ import annotations

from datetime import date, datetime
from pathlib import Path

import typer
from anagraphe_read import Target

from ..tracking.checks.clock import TARGET_FAMILIES
from ..tracking.formats import Family
from ..tracking.io.clock_writer import append_clock_entry
from ..tracking.io.config import Configuration
from ..tracking.io.writing import WriteRefused
from ..tracking.loader import LoadedPlan, clock_repository
from ..tracking.records.clock import ClockEntry, ClockEvent
from ..tracking.records.events import EventName
from ..tracking.resolution import Named
from . import (
    CLOSED,
    CONFIG_OPTION,
    KeyedRecord,
    RECORD_AT_OPTION,
    RECORD_DATE_OPTION,
    ROOT_OPTION,
    app,
    configure,
    current_moment,
    fail,
    load,
    record_file,
    recorded_time,
    resolve_key,
    shown,
    status_on,
    timestamp,
)
from .events import Written, write_reopening, write_event


def _running(loaded: LoadedPlan) -> ClockEntry | None:
    """Return the entry `start` of the running session, or None when no session runs.

    The entries of every clock log of the plan are merged and sorted by their moment, as the time
    spent pairs them, and a session runs when the last of them is a `start`.
    """
    entries = sorted(
        (entry for log in loaded.plan.clock_logs for entry in log.entries), key=lambda e: e.at
    )
    return entries[-1] if entries and entries[-1].event is ClockEvent.START else None


def _mark_moment(
    day: str | None, at: str | None, root: Path | None, config: Path | None
) -> tuple[Configuration, datetime]:
    """Return the configuration and the moment of a mark, the current moment to the minute
    without `--at`."""
    configuration = configure(root, config)
    now = current_moment(configuration)
    _, moment = recorded_time(day, at, configuration, now)
    return configuration, now.replace(second=0, microsecond=0) if moment is None else moment


def _startable(named: Named, day: date) -> None:
    """Refuse a record on which work may not start on `day`.

    Raises
    ------
    typer.Exit
        With status 2, for a record that is neither a task nor a work package, such as a wait or
        an appointment, which `planning` supplies, and for a task or a work package completed or
        dropped on `day`.
    """
    if named.family not in TARGET_FAMILIES:
        raise fail(f"no task or work package named {named.key}")
    status = status_on(named, day)
    if status is not None and status.value in CLOSED:
        kind = "work package" if named.family == Family.WORK_PACKAGE else "task"
        raise fail(f"the {kind} {named.key} is {status.value}")


def _clock_target(named: Named, repository: str | None) -> Target:
    """Return the target of the clock entry that names a record: `{id}` for a record of the
    repository of the clock logs, `{repository, id}` for a record of another repository.

    Raises
    ------
    typer.Exit
        With status 2, for a record of another repository that has no identity, which no target
        of the clock log can name.
    """
    if named.repository == repository:
        return Target(id=named.key)
    if named.repository is None:
        raise fail(
            f"the {named.family} {named.key} lies in a repository without identity, which a clock "
            "entry cannot name"
        )
    return Target(repository=named.repository, id=named.key)


def _needs_started(named: Named) -> bool:
    """Whether a start on a record first appends `started` to it: a task or a work package of a
    store whose events include no `started`. A task of the archive keeps its events unchanged, and
    its start writes the clock entry alone."""
    if named.family not in (Family.TASK, Family.WORK_PACKAGE):
        return False
    events = getattr(named.record, "events", ())
    return not any(event.event is EventName.STARTED for event in events)


def _is_running(loaded: LoadedPlan, target: Target, repository: str | None) -> bool:
    """Whether the running session is on the record that `target` names."""
    running = _running(loaded)
    return (
        running is not None
        and running.task is not None
        and running.task.normalized(repository) == target.normalized(repository)
    )


def _start_events(record: KeyedRecord, moment: datetime) -> list[Written]:
    """Append the events that a start writes before its clock entry: `reopened` on a recurring
    task that its rule opened again, then `started` on a record without it; return them."""
    written: list[Written] = []
    write_reopening(record, moment.date(), written)
    if _needs_started(record.named):
        started = {"event": str(EventName.STARTED), "on": moment.date().isoformat()}
        started["at"] = timestamp(moment.replace(second=0, microsecond=0))
        write_event(record, started, written)
    return written


@app.command("start")
def cli_start(
    task: str = typer.Argument(
        ..., help="Identifier of a task, or of a work package for work without a task."
    ),
    day: str | None = RECORD_DATE_OPTION,
    at: str | None = RECORD_AT_OPTION,
    root: Path | None = ROOT_OPTION,
    config: Path | None = CONFIG_OPTION,
) -> None:
    """Mark the start of work on a task, or on a work package; the task under way stops."""
    configuration, moment = _mark_moment(day, at, root, config)
    loaded, index = load(configuration)
    named = resolve_key(index, task, "task or work package")
    _startable(named, moment.date())
    repository = clock_repository(configuration)
    target = _clock_target(named, repository)
    if _is_running(loaded, target, repository):
        typer.echo(f"{task} is already running")
        return
    written = _start_events(record_file(loaded, configuration, named), moment)
    try:
        path = append_clock_entry(
            configuration.plan, ClockEntry(at=moment, event=ClockEvent.START, task=target)
        )
    except WriteRefused as error:
        raise fail(Written.suffixed(str(error), written)) from error
    typer.echo(f"started {task} ({shown(path, configuration)})")


@app.command("stop")
def cli_stop(
    day: str | None = RECORD_DATE_OPTION,
    at: str | None = RECORD_AT_OPTION,
    root: Path | None = ROOT_OPTION,
    config: Path | None = CONFIG_OPTION,
) -> None:
    """Mark the stop of work on the task under way."""
    configuration, moment = _mark_moment(day, at, root, config)
    loaded, _ = load(configuration)
    running = _running(loaded)
    if running is None or running.task is None:
        typer.echo("no task is running")
        return
    try:
        append_clock_entry(configuration.plan, ClockEntry(at=moment, event=ClockEvent.STOP))
    except WriteRefused as error:
        raise fail(str(error)) from error
    typer.echo(f"stopped {running.task.id}")
