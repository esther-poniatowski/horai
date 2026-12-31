"""Tests of the author, the assignee and the acknowledgement of a task, read from its events."""

from __future__ import annotations

from datetime import date

from horai.tracking.performers import acknowledgement, assignee, author
from horai.tracking.records.events import Acknowledgement, Event, EventName, Performer
from horai.tracking.records.work import Task

CODER = Performer(member="coder")
COLLEAGUE = Performer(party="colleague-b")


def _task(*events: Event) -> Task:
    return Task(key="task", action="Act", events=events)


def test_task_created_by_a_member_and_delegated_twice() -> None:
    """The author is the actor of `created`; the assignee the performer of the last delegation."""
    task = _task(
        Event(event=EventName.CREATED, on=date(2026, 12, 1), by="coder"),
        Event(event=EventName.DELEGATED, on=date(2026, 12, 2), by="coder", to=Performer()),
        Event(event=EventName.DELEGATED, on=date(2026, 12, 3), by="user", to=COLLEAGUE),
    )
    assert author(task) == CODER
    assert assignee(task) == COLLEAGUE


def test_task_never_delegated_is_performed_by_its_author() -> None:
    """Without an event `delegated`, the assignee is the author."""
    task = _task(Event(event=EventName.CREATED, by="coder"), Event(event=EventName.STARTED))
    assert assignee(task) == author(task) == CODER


def test_task_without_event_created_is_created_by_the_user() -> None:
    """A task without `created`, or whose `created` names `user` or no actor, has the user as
    author and as assignee."""
    assert author(_task()).is_user and assignee(_task()).is_user
    assert author(_task(Event(event=EventName.CREATED, by="user"))).is_user
    assert author(_task(Event(event=EventName.CREATED))).is_user


def test_first_event_created_gives_the_author() -> None:
    """Of several events `created`, the first in the order of the list gives the author."""
    task = _task(
        Event(event=EventName.CREATED, by="coder"), Event(event=EventName.CREATED, by="user")
    )
    assert author(task) == CODER


def test_last_acknowledgement_counts() -> None:
    """The acknowledgement is the value `as` of the last event `acknowledged`."""
    task = _task(
        Event(event=EventName.CREATED, by="coder"),
        Event(event=EventName.ACKNOWLEDGED, as_=Acknowledgement.NEEDS_CLARIFICATION),
        Event(event=EventName.ACKNOWLEDGED, as_=Acknowledgement.UNDERSTOOD),
    )
    assert acknowledgement(task) is Acknowledgement.UNDERSTOOD
    assert acknowledgement(_task(Event(event=EventName.CREATED))) is None
