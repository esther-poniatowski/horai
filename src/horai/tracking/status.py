"""
Status of a record and of a member, computed from the records of `tracking` alone.

The status of a task, a work package, an endeavor record, a deliverable and an asset is the name of
the last event of its list `events`, in the order of that list, and `created` for an empty list.
The dates of the events play no part, so a list whose dates run against its order still gives the
name of its last entry. A recorded event `reopened` is such a last event.

A recurring task whose last event is `completed` reads its rule of recurrence, through the answer
of `reopening`, on the day asked:

- a rule that has opened the task again gives `reopened`;
- a rule still pending gives `completed`;
- a last completion without a day gives `reopened`, marked as an undated completion;
- a rule that the input does not resolve leaves the task open: `reopened`, marked as an unresolved
  rule.

The marks are read by the warnings of `horai check`; this module emits no issue.

A member has left once its `left_at` is not later than the moment asked, and is active otherwise.
"""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from datetime import date, datetime
from enum import StrEnum
from typing import TypeAlias

from .records.actors import Member
from .records.events import Event, EventName
from .records.outputs import Asset, Deliverable, EndeavorRecord
from .records.work import Task, WorkPackage
from .recurrence import (
    Opening,
    PeriodStarts,
    Reopening,
    calendar_period_starts,
    last_completion,
    reopening,
)

EventRecord: TypeAlias = WorkPackage | EndeavorRecord | Deliverable | Asset
"""A record other than a task whose status is read from its events."""


class StatusMark(StrEnum):
    """Why the status of a recurring task departs from its last event `completed`."""

    UNDATED_COMPLETION = "undated-completion"
    """The last event `completed` states neither `on` nor `at`."""
    UNRESOLVED_RULE = "unresolved-rule"
    """The input of recurrence gives no series for the key of the rule."""


@dataclass(frozen=True)
class RecordStatus:
    """The status of a record on one day."""

    value: EventName
    """The status: the name of the last event, `created` for an empty list, or `reopened` for a
    recurring task that its rule keeps open."""
    mark: StatusMark | None = None
    """For a recurring task, why its status departs from its last event `completed`."""
    reopening: Reopening | None = None
    """For a recurring task whose last event is `completed`, the answer of its rule."""


def last_event(events: Sequence[Event]) -> EventName:
    """Return the name of the last event in the order of the list, or `created` for an empty list.

    Examples
    --------
    >>> last_event(()) is EventName.CREATED
    True
    >>> last_event([Event(event=EventName.DROPPED, on=date(2026, 12, 20)),
    ...             Event(event=EventName.COMPLETED, on=date(2026, 12, 1))])
    <EventName.COMPLETED: 'completed'>
    """
    return events[-1].event if events else EventName.CREATED


def record_status(record: EventRecord) -> RecordStatus:
    """Return the status of a work package, an endeavor record, a deliverable or an asset.

    Examples
    --------
    >>> package = WorkPackage(key="p", events=(Event(event=EventName.REDUCED),))
    >>> record_status(package).value
    <EventName.REDUCED: 'reduced'>
    """
    return RecordStatus(last_event(record.events))


_RULE_STATUS = {
    Opening.REOPENED: (EventName.REOPENED, None),
    Opening.PENDING: (EventName.COMPLETED, None),
    Opening.UNDATED: (EventName.REOPENED, StatusMark.UNDATED_COMPLETION),
    Opening.UNRESOLVED: (EventName.REOPENED, StatusMark.UNRESOLVED_RULE),
}
"""The status and the mark of a recurring task whose last event is `completed`, for each answer
that its rule can give after a completion."""


def task_status(task: Task, starts: PeriodStarts, day: date) -> RecordStatus:
    """Return the status of a task of a store or of the archive on `day`.

    Parameters
    ----------
    task : ~horai.tracking.records.work.Task
        The task.
    starts : ~horai.tracking.recurrence.PeriodStarts
        The input of recurrence, read only for a recurring task whose last event is `completed`;
        its series cover the days from the last completion of the task to `day`.
    day : datetime.date
        The day asked.

    Examples
    --------
    >>> task = Task(key="t", recurs="week", events=(
    ...     Event(event=EventName.COMPLETED, on=date(2026, 12, 21)),))
    >>> starts = calendar_period_starts(date(2026, 12, 21), date(2026, 12, 31))
    >>> task_status(task, starts, date(2026, 12, 27)).value
    <EventName.COMPLETED: 'completed'>
    >>> task_status(task, starts, date(2026, 12, 28)).value
    <EventName.REOPENED: 'reopened'>
    """
    value = last_event(task.events)
    if task.recurs is None or value is not EventName.COMPLETED:
        return RecordStatus(value)
    answer = reopening(task, starts, day)
    status, mark = _RULE_STATUS[answer.opening]
    return RecordStatus(status, mark, answer)


def default_period_starts(tasks: Iterable[Task], day: date) -> PeriodStarts:
    """Return the default input of recurrence that the tasks need on `day`.

    The calendar series run from the earliest last completion of the recurring tasks, or from
    `day` when none is dated or earlier, to `day`.

    Examples
    --------
    >>> task = Task(key="t", recurs="P1D", events=(
    ...     Event(event=EventName.COMPLETED, on=date(2026, 12, 28)),))
    >>> default_period_starts([task], date(2026, 12, 31)).of("D")[0]
    datetime.date(2026, 12, 28)
    """
    completions = [
        completed
        for task in tasks
        if task.recurs is not None and (completed := last_completion(task.events)) is not None
    ]
    return calendar_period_starts(min((day, *completions)), day)


class MemberStatus(StrEnum):
    """Whether a member of the team is active or has left."""

    ACTIVE = "active"
    LEFT = "left"


def member_status(member: Member, moment: datetime) -> MemberStatus:
    """Return the status of a member at `moment`, a moment with the offset of its time zone.

    The member has left once its `left_at` is not later than `moment`; `joined_at` is not read.

    Examples
    --------
    >>> from datetime import timedelta, timezone
    >>> paris = timezone(timedelta(hours=1))
    >>> member = Member(key="coder", name="Coder", joined_at=datetime(2026, 12, 1, tzinfo=paris),
    ...                 left_at=datetime(2026, 12, 15, 18, tzinfo=paris))
    >>> member_status(member, datetime(2026, 12, 15, 17, tzinfo=paris))
    <MemberStatus.ACTIVE: 'active'>
    >>> member_status(member, datetime(2026, 12, 15, 18, tzinfo=paris))
    <MemberStatus.LEFT: 'left'>
    """
    if member.left_at is not None and member.left_at <= moment:
        return MemberStatus.LEFT
    return MemberStatus.ACTIVE
