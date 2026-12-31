"""
Performers of a task, computed from its events: the author, the assignee and the acknowledgement.

- The author is the actor `by` of the event `created`, and the user for a task without that event.
- The assignee is the performer `to` of the last event `delegated`, and the author for a task never
  delegated.
- The acknowledgement is the value `as` of the last event `acknowledged`, and none for a task never
  acknowledged.

A performer keeps the key of its map as written; whether the team or the file of the parties
declares that key is a check of `horai check`.
"""

from __future__ import annotations

from .records.events import Acknowledgement, EventName, Performer
from .records.work import Task

USER = "user"
"""The value of `by` that names the user."""


def author(task: Task) -> Performer:
    """Return the author of a task: the actor `by` of its first event `created`, or the user.

    An event `created` without `by`, or with `by: user`, names the user.

    Examples
    --------
    >>> from horai.tracking.records.events import Event
    >>> author(Task(key="t", events=(Event(event=EventName.CREATED, by="coder"),)))
    Performer(member='coder', party=None)
    >>> author(Task(key="t")).is_user
    True
    """
    created = next((event for event in task.events if event.event is EventName.CREATED), None)
    if created is None or created.by is None or created.by == USER:
        return Performer()
    return Performer(member=created.by)


def assignee(task: Task) -> Performer:
    """Return the assignee of a task: the performer `to` of its last event `delegated`, or its
    author.

    Examples
    --------
    >>> from horai.tracking.records.events import Event
    >>> task = Task(key="t", events=(
    ...     Event(event=EventName.DELEGATED, to=Performer(member="coder")),
    ...     Event(event=EventName.DELEGATED, to=Performer(party="colleague-b"))))
    >>> assignee(task)
    Performer(member=None, party='colleague-b')
    """
    for event in reversed(task.events):
        if event.event is EventName.DELEGATED and event.to is not None:
            return event.to
    return author(task)


def acknowledgement(task: Task) -> Acknowledgement | None:
    """Return the acknowledgement of a task: the value `as` of its last event `acknowledged`, or
    None."""
    for event in reversed(task.events):
        if event.event is EventName.ACKNOWLEDGED and event.as_ is not None:
            return event.as_
    return None
