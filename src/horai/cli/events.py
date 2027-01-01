"""
The eight commands that append one event to a record: `complete`, `drop`, `release`, `retire`,
`pause`, `resume`, `acknowledge` and `delegate`.

Each command is named by the verb of its event, and appends `{event, on}` with the day, and `at`
only when `--at` is given; no event states `by`, since an event without `by` has the user as its
actor. The record named by the key of the command is its output, so the command writes it without a
confirmation. One function, `record_event`, carries every command, and the table `APPLIES` states
the records to which each command applies:

- `complete` and `drop` apply to a task, a work package, a one-shot deliverable and an endeavor
  record, and refuse a standing output;
- `release` and `retire` apply to a standing output, a standing deliverable or an asset;
- `pause` and `resume` apply to every record that can be paused;
- `acknowledge` and `delegate` apply to a task.

A command refuses any other record with the names of the commands that apply to it. `drop` requires
a reason on a work package and on a record of output, and accepts one on a task; `retire` requires
a reason; `acknowledge` requires the acknowledgement, and `delegate` the performer. `complete`
refuses a task whose review has not accepted its output. A command refuses a record that is
completed, dropped or retired, except `resume`, which the schemas admit after every event. A
recurring task that its rule opened again first receives the event `reopened`, dated on the day on
which the rule opened it.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from datetime import date, datetime
from enum import StrEnum
from pathlib import Path
from types import MappingProxyType

import typer

from ..tracking.formats import Family
from ..tracking.io.event_writer import append_event
from ..tracking.io.writing import WriteRefused
from ..tracking.loader import LoadedPlan
from ..tracking.records.events import Acknowledgement, EventName
from ..tracking.records.outputs import Asset, Deliverable, EndeavorRecord
from ..tracking.records.work import Task, WorkPackage
from ..tracking.recurrence import Opening
from ..tracking.resolution import Named
from . import (
    CONFIG_OPTION,
    RECORD_AT_OPTION,
    RECORD_DATE_OPTION,
    ROOT_OPTION,
    KeyedRecord,
    app,
    configure,
    current_moment,
    fail,
    load,
    record_file,
    recorded_time,
    resolve_key,
    status_on,
    timestamp,
)


class Kind(StrEnum):
    """The kind of a record that receives events, by the events that its schema admits."""

    TASK = "task"
    WORK_PACKAGE = "work package"
    ONE_SHOT_DELIVERABLE = "one-shot deliverable"
    STANDING_DELIVERABLE = "standing deliverable"
    ASSET = "asset"
    ENDEAVOR = "endeavor record"


def kind_of(named: Named) -> Kind | None:
    """Return the kind of a record of the plan, or None for a record that receives no event of a
    command: a wait, a task of the archive, which keeps its tasks unchanged, and an intermediate
    output, which has no record."""
    record = named.record
    if named.family == Family.TASK and isinstance(record, Task):
        return Kind.TASK
    if isinstance(record, WorkPackage):
        return Kind.WORK_PACKAGE
    if isinstance(record, Deliverable):
        return Kind.ONE_SHOT_DELIVERABLE if record.is_one_shot else Kind.STANDING_DELIVERABLE
    if isinstance(record, Asset):
        return Kind.ASSET
    if isinstance(record, EndeavorRecord):
        return Kind.ENDEAVOR
    return None


_EFFORTS = frozenset({Kind.TASK, Kind.WORK_PACKAGE, Kind.ONE_SHOT_DELIVERABLE, Kind.ENDEAVOR})
_STANDING = frozenset({Kind.STANDING_DELIVERABLE, Kind.ASSET})

APPLIES: Mapping[EventName, frozenset[Kind]] = MappingProxyType(
    {
        EventName.COMPLETED: _EFFORTS,
        EventName.DROPPED: _EFFORTS,
        EventName.RELEASED: _STANDING,
        EventName.RETIRED: _STANDING,
        EventName.PAUSED: _EFFORTS | _STANDING,
        EventName.RESUMED: _EFFORTS | _STANDING,
        EventName.ACKNOWLEDGED: frozenset({Kind.TASK}),
        EventName.DELEGATED: frozenset({Kind.TASK}),
    }
)
"""The kinds of record to which the command of each event applies."""

COMMANDS: Mapping[EventName, str] = MappingProxyType(
    {
        EventName.COMPLETED: "complete",
        EventName.DROPPED: "drop",
        EventName.RELEASED: "release",
        EventName.RETIRED: "retire",
        EventName.PAUSED: "pause",
        EventName.RESUMED: "resume",
        EventName.ACKNOWLEDGED: "acknowledge",
        EventName.DELEGATED: "delegate",
    }
)
"""The command of each event, named by its verb."""

REASON_REQUIRED: Mapping[EventName, frozenset[Kind]] = MappingProxyType(
    {
        EventName.DROPPED: frozenset({Kind.WORK_PACKAGE, Kind.ONE_SHOT_DELIVERABLE, Kind.ENDEAVOR}),
        EventName.RETIRED: _STANDING,
    }
)
"""The kinds of record on which an event requires its `reason`, as their schemas state."""

ENDED = frozenset({EventName.COMPLETED, EventName.DROPPED, EventName.RETIRED})
"""The statuses of a record on which a command writes no event, except `resumed`."""


@dataclass(frozen=True)
class Written:
    """An event that a command has written, as the command prints it."""

    event: str
    """The name of the event."""
    key: str
    """The key of the record."""
    relative: str
    """The file of the record, relative to the root of the plan."""

    def __str__(self) -> str:
        return f"{self.event} {self.key} ({self.relative})"

    @staticmethod
    def suffixed(message: str, written: list[Written]) -> str:
        """Return the message of a refusal, followed by the events already written, if any.

        Examples
        --------
        >>> Written.suffixed("refused", [Written("started", "t", "plan/TODO.yml")])
        'refused; already written: started t (plan/TODO.yml)'
        """
        if not written:
            return message
        return message + "; already written: " + ", ".join(str(item) for item in written)


def write_event(record: KeyedRecord, event: Mapping[str, object], written: list[Written]) -> None:
    """Append `event` to the record, print the line of the write, and add it to `written`.

    Raises
    ------
    typer.Exit
        With status 2, when the writer refuses the write; the message names the events already
        written.
    """
    named = record.named
    try:
        append_event(record.path, Family(named.family), named.key, event)
    except WriteRefused as error:
        raise fail(Written.suffixed(str(error), written)) from error
    done = Written(str(event["event"]), named.key, record.relative)
    typer.echo(str(done))
    written.append(done)


def write_reopening(record: KeyedRecord, day: date, written: list[Written]) -> None:
    """Append `reopened` to a recurring task of a store that its rule opened again by `day`, dated
    on the day on which the rule opened it; write nothing for any other record."""
    named = record.named
    if named.family != Family.TASK or not isinstance(named.record, Task):
        return
    status = status_on(named, day)
    answer = None if status is None else status.reopening
    if answer is None or answer.opening is not Opening.REOPENED or answer.opens_on is None:
        return
    reopened = {"event": str(EventName.REOPENED), "on": answer.opens_on.isoformat()}
    write_event(record, reopened, written)


def _applicable(named: Named, event: EventName) -> Kind:
    """Return the kind of a record to which the command of `event` applies.

    Raises
    ------
    typer.Exit
        With status 2, for a record to which the command does not apply, with the names of the
        commands that apply to it.
    """
    kind = kind_of(named)
    command = COMMANDS[event]
    if kind is None:
        what = str(named.family).replace("-", " ")
        raise fail(f"{command}: no command of events applies to the {what} {named.key}")
    if kind not in APPLIES[event]:
        others = ", ".join(COMMANDS[name] for name, kinds in APPLIES.items() if kind in kinds)
        raise fail(
            f"{command} does not apply to the {kind} {named.key}; the commands that apply to it "
            f"are {others}"
        )
    return kind


def _review_refusal(task: Task, day: date) -> str | None:
    """Return why `complete` refuses a task whose review has not accepted its output on `day`, or
    None."""
    request = None if task.coordination is None else task.coordination.request
    review = None if request is None else request.review
    if review is None or (review.accepted_on is not None and review.accepted_on <= day):
        return None
    return (
        f"complete: the review of the task {task.key} has not accepted its output, by its test "
        f"{review.test!r}; record its accepted_on first"
    )


def _performer(loaded: LoadedPlan, key: str) -> str | dict[str, str]:
    """Return the value `to` of the performer that `--to` names: `user`, or the key of a member or
    of a party with the name of its map.

    Raises
    ------
    typer.Exit
        With status 2, for a key that the team and the file of the parties both hold, or neither.
    """
    if key == "user":
        return "user"
    plan = loaded.plan
    maps = [
        name for name, held in (("member", plan.members), ("party", plan.parties)) if key in held
    ]
    if not maps:
        raise fail(f"delegate: --to {key} names no member of the team and no party")
    if len(maps) > 1:
        raise fail(f"delegate: --to {key} names both a member of the team and a party")
    return {maps[0]: key}


@dataclass(frozen=True)
class EventFields:
    """The fields of an event that the options of a command give, beside its day and moment."""

    reason: str | None = None
    """The justification, `--reason`."""
    acknowledgement: Acknowledgement | None = None
    """The acknowledgement of `acknowledge`, `--as`."""
    performer: str | None = None
    """The key of the performer of `delegate`, `--to`."""


def _event(
    event: EventName,
    day: date,
    moment: datetime | None,
    fields: EventFields,
    loaded: LoadedPlan,
) -> dict[str, object]:
    """Return the event to append, with its keys in the order of the schema of an event."""
    written: dict[str, object] = {"event": str(event), "on": day.isoformat()}
    if moment is not None:
        written["at"] = timestamp(moment)
    if fields.performer is not None:
        written["to"] = _performer(loaded, fields.performer)
    if fields.acknowledgement is not None:
        written["as"] = str(fields.acknowledgement)
    if fields.reason is not None:
        written["reason"] = fields.reason
    return written


def _write_after_reopening(record: KeyedRecord, day: date, content: Mapping[str, object]) -> None:
    """Append the event `content` to a record, after `reopened` when the rule of a recurring task
    opened it again."""
    written: list[Written] = []
    write_reopening(record, day, written)
    write_event(record, content, written)


def _admit(named: Named, event: EventName, fields: EventFields, day: date) -> None:
    """Refuse a record that may not receive `event` on `day` from its command.

    Raises
    ------
    typer.Exit
        With status 2, for a record to which the command does not apply, a missing reason, a record
        that is completed, dropped or retired, and a task whose review has not accepted its output.
    """
    command = COMMANDS[event]
    kind = _applicable(named, event)
    if fields.reason is None and kind in REASON_REQUIRED.get(event, frozenset()):
        raise fail(f"{command}: the {kind} {named.key} requires --reason")
    status = status_on(named, day)
    if status is not None and status.value in ENDED and event is not EventName.RESUMED:
        raise fail(
            f"{command}: the {kind} {named.key} is {status.value}; it receives no event {event}"
        )
    if event is EventName.COMPLETED and isinstance(named.record, Task):
        refusal = _review_refusal(named.record, day)
        if refusal is not None:
            raise fail(refusal)


def record_event(  # pylint: disable=too-many-arguments,too-many-positional-arguments
    event: EventName,
    key: str,
    fields: EventFields,
    day_text: str | None,
    at_text: str | None,
    root: Path | None,
    config: Path | None,
) -> None:
    """Append `event` to the record named `key`, the one function that carries the eight commands.

    Raises
    ------
    typer.Exit
        With status 2, for a wrong day or moment, a key that names no record or an excluded one, a
        record to which the command does not apply, a missing reason, a record that is completed,
        dropped or retired, a task whose review has not accepted its output, a performer that
        names no member and no party, and a write that the writer refuses.
    """
    configuration = configure(root, config)
    day, moment = recorded_time(day_text, at_text, configuration, current_moment(configuration))
    loaded, index = load(configuration)
    named = resolve_key(index, key)
    _admit(named, event, fields, day)
    content = _event(event, day, moment, fields, loaded)
    _write_after_reopening(record_file(loaded, configuration, named), day, content)


KEY_ARGUMENT = typer.Argument(..., help="Identifier of the record.")


@app.command("complete")
def cli_complete(
    key: str = KEY_ARGUMENT,
    day: str | None = RECORD_DATE_OPTION,
    at: str | None = RECORD_AT_OPTION,
    root: Path | None = ROOT_OPTION,
    config: Path | None = CONFIG_OPTION,
) -> None:
    """Record the completion of a task, a work package, a one-shot deliverable or an endeavor."""
    record_event(EventName.COMPLETED, key, EventFields(), day, at, root, config)


@app.command("drop")
def cli_drop(  # pylint: disable=too-many-arguments,too-many-positional-arguments  # options
    key: str = KEY_ARGUMENT,
    reason: str | None = typer.Option(
        None,
        "--reason",
        help="Why the record is dropped; required on a work package and on a record of output.",
    ),
    day: str | None = RECORD_DATE_OPTION,
    at: str | None = RECORD_AT_OPTION,
    root: Path | None = ROOT_OPTION,
    config: Path | None = CONFIG_OPTION,
) -> None:
    """Record that a task, a work package, a one-shot deliverable or an endeavor is dropped."""
    record_event(EventName.DROPPED, key, EventFields(reason=reason), day, at, root, config)


@app.command("release")
def cli_release(
    key: str = KEY_ARGUMENT,
    day: str | None = RECORD_DATE_OPTION,
    at: str | None = RECORD_AT_OPTION,
    root: Path | None = ROOT_OPTION,
    config: Path | None = CONFIG_OPTION,
) -> None:
    """Record the release of a standing output, a standing deliverable or an asset."""
    record_event(EventName.RELEASED, key, EventFields(), day, at, root, config)


@app.command("retire")
def cli_retire(  # pylint: disable=too-many-arguments,too-many-positional-arguments  # options
    key: str = KEY_ARGUMENT,
    reason: str = typer.Option(..., "--reason", help="Why the service of the output ends."),
    day: str | None = RECORD_DATE_OPTION,
    at: str | None = RECORD_AT_OPTION,
    root: Path | None = ROOT_OPTION,
    config: Path | None = CONFIG_OPTION,
) -> None:
    """Record the end of service of a standing output, a standing deliverable or an asset."""
    record_event(EventName.RETIRED, key, EventFields(reason=reason), day, at, root, config)


@app.command("pause")
def cli_pause(
    key: str = KEY_ARGUMENT,
    day: str | None = RECORD_DATE_OPTION,
    at: str | None = RECORD_AT_OPTION,
    root: Path | None = ROOT_OPTION,
    config: Path | None = CONFIG_OPTION,
) -> None:
    """Set a task, a work package, an endeavor or a standing output aside until it is resumed."""
    record_event(EventName.PAUSED, key, EventFields(), day, at, root, config)


@app.command("resume")
def cli_resume(
    key: str = KEY_ARGUMENT,
    day: str | None = RECORD_DATE_OPTION,
    at: str | None = RECORD_AT_OPTION,
    root: Path | None = ROOT_OPTION,
    config: Path | None = CONFIG_OPTION,
) -> None:
    """End the pause of a record, which returns to its work or to its maintenance."""
    record_event(EventName.RESUMED, key, EventFields(), day, at, root, config)


@app.command("acknowledge")
def cli_acknowledge(  # pylint: disable=too-many-arguments,too-many-positional-arguments  # options
    key: str = KEY_ARGUMENT,
    acknowledgement: Acknowledgement = typer.Option(
        ..., "--as", help="The acknowledgement of the task by the user."
    ),
    day: str | None = RECORD_DATE_OPTION,
    at: str | None = RECORD_AT_OPTION,
    root: Path | None = ROOT_OPTION,
    config: Path | None = CONFIG_OPTION,
) -> None:
    """Record that the user has processed a task by another author."""
    fields = EventFields(acknowledgement=acknowledgement)
    record_event(EventName.ACKNOWLEDGED, key, fields, day, at, root, config)


@app.command("delegate")
def cli_delegate(  # pylint: disable=too-many-arguments,too-many-positional-arguments  # options
    key: str = KEY_ARGUMENT,
    performer: str = typer.Option(
        ...,
        "--to",
        help="The performer who receives the task: user, or the key of a member of the team or of "
        "a party.",
    ),
    day: str | None = RECORD_DATE_OPTION,
    at: str | None = RECORD_AT_OPTION,
    root: Path | None = ROOT_OPTION,
    config: Path | None = CONFIG_OPTION,
) -> None:
    """Transfer a task to another performer."""
    record_event(EventName.DELEGATED, key, EventFields(performer=performer), day, at, root, config)
