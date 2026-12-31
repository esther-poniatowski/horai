"""Tests of the status of a record, read from its last event, and of the status of a member."""

from __future__ import annotations

from collections.abc import Callable
from datetime import date, datetime, timedelta, timezone

import pytest
from anagraphe_read import Target

from horai.tracking.records.actors import Member
from horai.tracking.records.events import Event, EventName
from horai.tracking.records.outputs import Asset, Deliverable, EndeavorRecord
from horai.tracking.records.work import Task, WorkPackage
from horai.tracking.recurrence import Opening, PeriodStarts, calendar_period_starts
from horai.tracking.status import (
    MemberStatus,
    RecordStatus,
    StatusMark,
    default_period_starts,
    last_event,
    member_status,
    record_status,
    task_status,
)

DAY = date(2026, 12, 31)
PARIS = timezone(timedelta(hours=1))
STARTS = calendar_period_starts(date(2026, 11, 1), DAY)


def _event(name: EventName, day: date | None = None) -> Event:
    return Event(event=name, on=day)


def _task(*events: Event, recurs: str | None = None) -> Task:
    return Task(key="task", action="Act", recurs=recurs, events=events)


# --- Status of a task ---------------------------------------------------------------------------


def test_empty_list_gives_created() -> None:
    """A task, a work package and an output without events are `created`."""
    assert task_status(_task(), STARTS, DAY) == RecordStatus(EventName.CREATED)
    assert record_status(WorkPackage(key="package")).value is EventName.CREATED
    assert record_status(Asset(id="tool", title="Tool", type="tool")).value is EventName.CREATED


def test_last_event_dropped_after_completed_gives_dropped() -> None:
    """The last event decides: a task completed, then dropped, is `dropped`."""
    task = _task(_event(EventName.COMPLETED, date(2026, 12, 1)), _event(EventName.DROPPED))
    assert task_status(task, STARTS, DAY).value is EventName.DROPPED


def test_last_event_completed_after_dropped_gives_completed() -> None:
    """A task dropped, then completed, is `completed`."""
    task = _task(_event(EventName.DROPPED, date(2026, 12, 1)), _event(EventName.COMPLETED))
    assert task_status(task, STARTS, DAY).value is EventName.COMPLETED


def test_dates_against_the_order_of_the_list_do_not_count() -> None:
    """The last entry of the list gives the status, even when its day is the earliest."""
    events = (
        _event(EventName.STARTED, date(2026, 12, 20)),
        _event(EventName.COMPLETED, date(2026, 12, 25)),
        _event(EventName.DELEGATED, date(2026, 12, 1)),
    )
    assert last_event(events) is EventName.DELEGATED
    assert task_status(_task(*events), STARTS, DAY).value is EventName.DELEGATED


# --- Recurring task -----------------------------------------------------------------------------


def test_recurring_task_opened_by_its_rule_is_reopened() -> None:
    """A weekly task completed on Monday 2026-12-21 opens again on Monday 2026-12-28."""
    task = _task(_event(EventName.COMPLETED, date(2026, 12, 21)), recurs="week")
    status = task_status(task, STARTS, DAY)
    assert (status.value, status.mark) == (EventName.REOPENED, None)
    assert status.reopening is not None
    assert (status.reopening.opening, status.reopening.opens_on) == (
        Opening.REOPENED,
        date(2026, 12, 28),
    )


def test_recurring_task_whose_rule_is_pending_is_completed() -> None:
    """Before the next start of its rule, the recurring task stays `completed`."""
    task = _task(_event(EventName.COMPLETED, date(2026, 12, 29)), recurs="week")
    status = task_status(task, STARTS, DAY)
    assert (status.value, status.mark) == (EventName.COMPLETED, None)


def test_recurring_task_with_undated_last_completion_is_reopened_and_marked() -> None:
    """A last completion without `on` and `at` gives `reopened`, marked, despite an earlier day."""
    task = _task(
        _event(EventName.COMPLETED, date(2026, 12, 30)), _event(EventName.COMPLETED), recurs="week"
    )
    status = task_status(task, STARTS, DAY)
    assert (status.value, status.mark) == (EventName.REOPENED, StatusMark.UNDATED_COMPLETION)


def test_recurring_task_with_unresolved_rule_stays_open_and_marked() -> None:
    """The default gives no series for `round`: the task stays open, as `reopened`, marked."""
    task = _task(_event(EventName.COMPLETED, date(2026, 12, 30)), recurs="round")
    status = task_status(task, STARTS, DAY)
    assert (status.value, status.mark) == (EventName.REOPENED, StatusMark.UNRESOLVED_RULE)


def test_recorded_event_reopened_gives_reopened_without_the_rule() -> None:
    """A recorded event `reopened` is the last event, so the rule is not read."""
    task = _task(
        _event(EventName.COMPLETED, date(2026, 12, 21)),
        _event(EventName.REOPENED, date(2026, 12, 28)),
        recurs="round",
    )
    assert task_status(task, PeriodStarts(), DAY) == RecordStatus(EventName.REOPENED)


def test_default_period_starts_cover_the_earliest_last_completion() -> None:
    """The default series run from the earliest last completion of the recurring tasks."""
    tasks = [
        _task(_event(EventName.COMPLETED, date(2026, 12, 7)), recurs="week"),
        _task(_event(EventName.COMPLETED, date(2026, 11, 2))),
    ]
    starts = default_period_starts(tasks, DAY)
    days = starts.of("D")
    assert days is not None and (days[0], days[-1]) == (date(2026, 12, 7), DAY)
    assert starts.of("week") == (
        date(2026, 12, 7),
        date(2026, 12, 14),
        date(2026, 12, 21),
        date(2026, 12, 28),
    )


# --- Other records ------------------------------------------------------------------------------


def test_work_package_reduced_is_reduced() -> None:
    """A work package takes the name of its last event, `reduced` included."""
    package = WorkPackage(
        key="package",
        events=(_event(EventName.COMMITTED), _event(EventName.REDUCED)),
    )
    assert record_status(package) == RecordStatus(EventName.REDUCED)


def _asset(events: tuple[Event, ...]) -> Asset:
    return Asset(id="tool", title="Tool", type="tool", events=events)


def _standing_deliverable(events: tuple[Event, ...]) -> Deliverable:
    return Deliverable(id="horai", title="Horai", type="software", completes=False, events=events)


@pytest.mark.parametrize(
    "build", [_asset, _standing_deliverable], ids=["asset", "standing-deliverable"]
)
def test_standing_output_released_then_paused_is_paused(
    build: Callable[[tuple[Event, ...]], Asset | Deliverable],
) -> None:
    """A standing output released, then paused, is `paused`."""
    events = (_event(EventName.CREATED), _event(EventName.RELEASED), _event(EventName.PAUSED))
    assert record_status(build(events)).value is EventName.PAUSED


def test_endeavor_record_takes_its_last_event() -> None:
    """An endeavor record committed is `committed`."""
    endeavor = EndeavorRecord(
        id="release",
        title="Release",
        serves=Target(id="horai"),
        events=(_event(EventName.CREATED), _event(EventName.COMMITTED)),
    )
    assert record_status(endeavor).value is EventName.COMMITTED


# --- Status of a member -------------------------------------------------------------------------

MEMBER = Member(
    key="reviewer",
    name="Review agent",
    joined_at=datetime(2026, 11, 1, 9, tzinfo=PARIS),
    left_at=datetime(2026, 12, 15, 18, tzinfo=PARIS),
)


def test_member_is_active_before_left_at_and_left_from_it() -> None:
    """A member is active until its `left_at`, and has left at that very moment."""
    assert member_status(MEMBER, datetime(2026, 12, 15, 17, 59, tzinfo=PARIS)) is (
        MemberStatus.ACTIVE
    )
    assert member_status(MEMBER, datetime(2026, 12, 15, 18, tzinfo=PARIS)) is MemberStatus.LEFT
    assert member_status(MEMBER, datetime(2026, 12, 15, 17, tzinfo=timezone.utc)) is (
        MemberStatus.LEFT
    )


def test_member_without_left_at_is_active() -> None:
    """A member that states no `left_at` is active, even before its `joined_at`."""
    member = Member(key="coder", name="Coder", joined_at=datetime(2026, 12, 1, tzinfo=PARIS))
    assert member_status(member, datetime(2027, 6, 1, tzinfo=PARIS)) is MemberStatus.ACTIVE
    assert member_status(member, datetime(2026, 11, 1, tzinfo=PARIS)) is MemberStatus.ACTIVE
