"""Tests of the checks of the life of the records of `tracking`: each rule fires on a planted
instance, with the severity of its rule, and stays silent on the nearest valid neighbour."""

from __future__ import annotations

from dataclasses import replace
from datetime import date, datetime

import pytest
from anagraphe_read import Target

from horai.tracking.records.actors import Member
from horai.tracking.records.clock import ClockEvent
from horai.tracking.records.events import Event, EventName, Performer
from horai.tracking.records.plan import Plan
from horai.tracking.records.work import Coordination, Request, Review, Task, Wait, WorkPackage

from .tracking_checks_support import (
    DAY,
    E,
    MEMBERS,
    PARIS,
    REPLY,
    W,
    Found,
    clocked,
    found,
    messages,
)


def dated_events(*names: tuple[EventName, date | None]) -> tuple[Event, ...]:
    """Return one event per pair of a name and a day."""
    return tuple(Event(event=name, on=on) for name, on in names)


def completed_events(on: date = date(2026, 12, 20)) -> tuple[Event, ...]:
    """Return the events of a record completed on the day."""
    return dated_events((EventName.COMPLETED, on))


# --- Item 7: status marks -----------------------------------------------------------------------


@pytest.mark.parametrize(
    ("rule", "events", "expected"),
    [
        ("round", completed_events(), [("status/unresolved-rule", "t", W)]),
        ("round", (), [("status/unresolved-rule", "t", W)]),
        ("round", dated_events((EventName.DROPPED, date(2026, 12, 20))), []),
        ("week", completed_events(), []),
        ("P2W", completed_events(), []),
        ("week", (Event(event=EventName.COMPLETED),), [("status/undated-completion", "t", W)]),
    ],
    ids=["unresolved", "never-completed", "dropped", "week", "period", "undated"],
)
def test_rule_of_recurrence(rule: str, events: tuple[Event, ...], expected: Found) -> None:
    """An unresolved rule and an undated completion draw their warnings, unless the task is
    dropped."""
    assert found(Plan(tasks={"t": Task(key="t", recurs=rule, events=events)})) == expected


# --- Item 8: completion allowed and not recorded ------------------------------------------------


@pytest.mark.parametrize(
    ("tasks", "criteria", "events", "expected"),
    [
        (
            {"a": completed_events(), "b": dated_events((EventName.DROPPED, DAY))},
            (),
            (),
            [("status/completion-due", "p", W)],
        ),
        ({"a": completed_events(), "b": ()}, (), (), []),
        ({"a": completed_events()}, ("Published",), (), []),
        ({"a": completed_events()}, (), completed_events(), []),
        ({}, (), (), []),
    ],
    ids=["closed", "open-task", "criteria", "completed", "no-task"],
)
def test_work_package_whose_tasks_are_closed(
    tasks: dict[str, tuple[Event, ...]],
    criteria: tuple[str, ...],
    events: tuple[Event, ...],
    expected: Found,
) -> None:
    """A work package without criteria whose tasks are all closed awaits its event `completed`."""
    package = WorkPackage(
        key="p",
        acceptance_criteria=criteria,
        events=events,
        tasks={key: Task(key=key, events=evs) for key, evs in tasks.items()},
    )
    assert found(Plan(work_packages={"p": package})) == expected


def _reviewed(accepted_on: date | None, events: tuple[Event, ...] = ()) -> Task:
    review = Review(test="The tests pass", accepted_on=accepted_on)
    coordination = Coordination(request=Request(review=review))
    return Task(key="t", coordination=coordination, events=events)


@pytest.mark.parametrize(
    ("task", "expected"),
    [
        (_reviewed(date(2026, 12, 30)), [("status/completion-due", "t", W)]),
        (_reviewed(DAY), [("status/completion-due", "t", W)]),
        (_reviewed(date(2027, 1, 2)), []),
        (_reviewed(date(2026, 12, 30), completed_events(DAY)), []),
    ],
    ids=["accepted", "accepted-on-the-day", "accepted-later", "completed"],
)
def test_task_whose_review_accepted_its_output(task: Task, expected: Found) -> None:
    """A review accepted up to the day awaits the event `completed` of its task."""
    assert found(Plan(tasks={"t": task})) == expected


# --- Item 9: dates of a request -----------------------------------------------------------------


def _request_plan(
    sent_on: date | None, received_on: date | None, accepted_on: date | None, completed: bool
) -> Plan:
    request = Request(
        sent_on=sent_on,
        wait=Target(id="reply"),
        review=Review(test="The tests pass", accepted_on=accepted_on),
    )
    task = Task(
        key="t",
        coordination=Coordination(request=request),
        events=completed_events(DAY) if completed else (),
    )
    wait = Wait(key="reply", expects="A reply", received_on=received_on)
    return Plan(tasks={"t": task}, waits={"reply": wait})


@pytest.mark.parametrize(
    ("dates", "expected"),
    [
        ((date(2026, 12, 10), date(2026, 12, 5), date(2026, 12, 20)), [("request/dates", "t", E)]),
        ((date(2026, 12, 10), date(2026, 12, 12), date(2026, 12, 11)), [("request/dates", "t", E)]),
        ((date(2026, 12, 10), None, date(2026, 12, 20)), [("request/dates", "t", E)]),
        ((date(2026, 12, 10), date(2026, 12, 12), date(2026, 12, 20)), []),
        ((date(2026, 12, 10), date(2026, 12, 10), date(2026, 12, 10)), []),
    ],
    ids=[
        "received-before-sent",
        "accepted-before-received",
        "accepted-unreceived",
        "ordered",
        "one-day",
    ],
)
def test_dates_of_a_request_follow_its_exchange(
    dates: tuple[date, date | None, date], expected: Found
) -> None:
    """Each break of the order sent, received, accepted is an error; equal days are admitted."""
    assert found(_request_plan(*dates, completed=True)) == expected


@pytest.mark.parametrize(
    ("accepted_on", "expected"),
    [(None, [("request/review", "t", W)]), (date(2026, 12, 20), [])],
    ids=["unaccepted", "accepted"],
)
def test_completed_task_whose_review_accepted_no_output(
    accepted_on: date | None, expected: Found
) -> None:
    """A completed task whose review states a test and no `accepted_on` draws a warning."""
    plan = _request_plan(date(2026, 12, 10), date(2026, 12, 12), accepted_on, completed=True)
    assert found(plan) == expected


# --- Item 10: wait of a request -----------------------------------------------------------------


@pytest.mark.parametrize(
    ("wait", "expected"),
    [
        (None, [("request/wait", "t", W)]),
        (Target(id="absent"), [("request/wait", "t", W)]),
        (Target(id="other"), [("request/wait", "t", W)]),
        (Target(id="reply"), []),
    ],
    ids=["no-wait", "missing", "a-task", "wait"],
)
def test_sent_request_whose_wait_cannot_be_read(wait: Target | None, expected: Found) -> None:
    """A sent request without a readable wait draws `request/wait`."""
    request = Request(sent_on=date(2026, 12, 10), wait=wait)
    plan = Plan(
        tasks={
            "t": Task(key="t", coordination=Coordination(request=request)),
            "other": Task(key="other"),
        },
        waits={"reply": REPLY},
    )
    assert found(plan) == expected


# --- Member who has left -------------------------------------------------------------------------


LEFT = Member(
    key="reviewer",
    name="Reviewer",
    joined_at=datetime(2026, 11, 1, tzinfo=PARIS),
    left_at=datetime(2026, 12, 15, 18, tzinfo=PARIS),
)
LEAVING = replace(LEFT, key="leaving", left_at=datetime(2026, 12, 31, 18, tzinfo=PARIS))
TEAM = {**MEMBERS, "reviewer": LEFT, "leaving": LEAVING}


def _delegated(member: str, *closing: EventName) -> tuple[Event, ...]:
    delegated = Event(event=EventName.DELEGATED, to=Performer(member=member))
    return (delegated, *(Event(event=name, on=date(2026, 12, 20)) for name in closing))


@pytest.mark.parametrize(
    ("events", "expected"),
    [
        (_delegated("reviewer"), [("member/left", "t", W)]),
        (_delegated("reviewer", EventName.PAUSED), [("member/left", "t", W)]),
        ((Event(event=EventName.CREATED, by="reviewer"),), [("member/left", "t", W)]),
        (_delegated("leaving"), []),
        (_delegated("coder"), []),
        (_delegated("reviewer", EventName.COMPLETED), []),
        (_delegated("reviewer", EventName.DROPPED), []),
        ((*_delegated("reviewer"), Event(event=EventName.DELEGATED, to=Performer())), []),
    ],
    ids=[
        "delegated",
        "paused",
        "author-never-delegated",
        "not-yet-left",
        "active",
        "completed",
        "dropped",
        "delegated-again",
    ],
)
def test_open_task_of_a_member_who_has_left(events: tuple[Event, ...], expected: Found) -> None:
    """An open task whose assignee has left at the moment of the check warns, at the task; a
    member who leaves after the moment, an active member, a closed task and a task delegated again
    draw nothing."""
    plan = Plan(tasks={"t": Task(key="t", events=events)}, members=TEAM)
    assert found(plan) == expected


def test_message_of_a_member_who_has_left_names_the_member_and_the_moment() -> None:
    """The message names the member, the moment at which it left, and the two remedies."""
    plan = Plan(tasks={"t": Task(key="t", events=_delegated("reviewer"))}, members=TEAM)
    assert messages(plan) == [
        "the task t is open, but its assignee, the member reviewer, left the team at "
        "2026-12-15T18:00:00+01:00; delegate the task again or drop it"
    ]


# --- Item 15: life of a task --------------------------------------------------------------------


SESSION = clocked(
    ("2026-12-29T10:00+01:00", ClockEvent.START, "t"),
    ("2026-12-29T11:00+01:00", ClockEvent.STOP, None),
)


@pytest.mark.parametrize(
    ("started", "expected"),
    [
        (Event(event=EventName.STARTED, on=date(2026, 12, 30)), [("task/started", "t", W)]),
        (
            Event(event=EventName.STARTED, at=datetime(2026, 12, 30, 0, 30, tzinfo=PARIS)),
            [("task/started", "t", W)],
        ),
        (Event(event=EventName.STARTED, on=date(2026, 12, 29)), []),
        (Event(event=EventName.STARTED, on=date(2026, 12, 28)), []),
        (Event(event=EventName.STARTED), []),
    ],
    ids=["later", "later-moment", "same-day", "earlier", "undated"],
)
def test_event_started_later_than_the_first_session(started: Event, expected: Found) -> None:
    """An event `started` dated after the first session warns; the same day or earlier does not."""
    plan = Plan(tasks={"t": Task(key="t", events=(started,))}, clock_logs=SESSION)
    assert found(plan) == expected


@pytest.mark.parametrize(
    ("days", "expected"),
    [
        ((date(2026, 12, 10), date(2026, 12, 5)), [("events/order", "t", W)]),
        ((date(2026, 12, 10), None, date(2026, 12, 5)), [("events/order", "t", W)]),
        ((date(2026, 12, 10), date(2026, 12, 5), date(2026, 12, 7)), [("events/order", "t", W)]),
        ((date(2026, 12, 5), date(2026, 12, 5), date(2026, 12, 10)), []),
    ],
    ids=["reversed", "past-an-undated-event", "once-per-event", "ordered"],
)
def test_days_of_the_events_follow_the_order_of_the_list(
    days: tuple[date | None, ...], expected: Found
) -> None:
    """Each event dated before the last dated event above it draws one warning."""
    events = tuple(Event(event=EventName.COMMITTED, on=day) for day in days)
    assert found(Plan(tasks={"t": Task(key="t", events=events)})) == expected
