"""Tests of the point of extension of recurrence and of the algorithm that reads it."""

from __future__ import annotations

from datetime import date

import pytest

from horai.tracking.records.events import Event, EventName
from horai.tracking.records.work import Task
from horai.tracking.recurrence import (
    Opening,
    PeriodStarts,
    Reopening,
    calendar_period_starts,
    last_completion,
    reopening,
    rule_parts,
)
from horai.tracking.time import parse_timestamp


def _task(rule: str, *events: Event) -> Task:
    return Task(key="recurring", action="Act again", recurs=rule, events=events)


def _completed(day: date) -> Event:
    return Event(event=EventName.COMPLETED, on=day)


def _answer(rule: str, completed: date, day: date) -> Reopening:
    """Ask the default series, built from the completion to the day asked, as a caller does."""
    task = _task(rule, Event(event=EventName.CREATED, on=completed), _completed(completed))
    return reopening(task, calendar_period_starts(completed, day), day)


# --- The default series ------------------------------------------------------------------------


def test_weekly_task_completed_on_a_sunday_opens_on_the_monday() -> None:
    """A task of the rule `week` completed on Sunday 2026-12-27 opens on Monday 2026-12-28."""
    answer = _answer("week", date(2026, 12, 27), date(2026, 12, 30))
    assert answer == Reopening("week", Opening.REOPENED, date(2026, 12, 27), date(2026, 12, 28))


def test_weekly_task_completed_on_a_monday_opens_on_the_next_monday() -> None:
    """The Monday of the completion is not counted, since a start must follow the completion."""
    completed = date(2026, 12, 21)
    assert _answer("week", completed, date(2026, 12, 27)).opening is Opening.PENDING
    answer = _answer("week", completed, date(2026, 12, 28))
    assert (answer.opening, answer.opens_on) == (Opening.REOPENED, date(2026, 12, 28))


@pytest.mark.parametrize(
    ("rule", "completed", "pending_on", "opens_on"),
    [
        ("P2W", date(2026, 12, 20), date(2026, 12, 27), date(2026, 12, 28)),
        ("P1M", date(2026, 12, 15), date(2026, 12, 31), date(2027, 1, 1)),
        ("P12M", date(2026, 1, 1), date(2026, 12, 31), date(2027, 1, 1)),
        ("P3D", date(2026, 12, 1), date(2026, 12, 3), date(2026, 12, 4)),
        ("P1W", date(2026, 12, 31), date(2027, 1, 3), date(2027, 1, 4)),
        ("day", date(2026, 12, 31), date(2026, 12, 31), date(2027, 1, 1)),
    ],
    ids=["P2W", "P1M-across-a-year", "P12M", "P3D", "P1W-across-a-year", "day"],
)
def test_period_opens_on_the_start_that_completes_its_count(
    rule: str, completed: date, pending_on: date, opens_on: date
) -> None:
    """The task stays closed until the day before the counted start, and opens on that start."""
    assert _answer(rule, completed, pending_on).opening is Opening.PENDING
    answer = _answer(rule, completed, opens_on + (opens_on - pending_on))
    assert (answer.opening, answer.opens_on) == (Opening.REOPENED, opens_on)


def test_task_never_completed_is_open() -> None:
    """Without an event `completed`, the task is open, and no opening is computed."""
    task = _task("week", Event(event=EventName.CREATED, on=date(2026, 12, 1)))
    starts = calendar_period_starts(date(2026, 12, 1), date(2026, 12, 30))
    assert reopening(task, starts, date(2026, 12, 30)) == Reopening("week", Opening.NOT_COMPLETED)


def test_dropped_task_is_closed_for_good() -> None:
    """A last event `dropped` ends the recurring task: no opening is computed after it."""
    task = _task(
        "P1D", _completed(date(2026, 12, 1)), Event(event=EventName.DROPPED, on=date(2026, 12, 2))
    )
    starts = calendar_period_starts(date(2026, 12, 1), date(2026, 12, 30))
    answer = reopening(task, starts, date(2026, 12, 30))
    assert (answer.opening, answer.opens_on) == (Opening.DROPPED, None)


def test_task_completed_after_a_drop_reads_its_rule() -> None:
    """Only a last event `dropped` ends the task: a completion after a drop reads the rule."""
    task = _task(
        "P1D", Event(event=EventName.DROPPED, on=date(2026, 12, 1)), _completed(date(2026, 12, 2))
    )
    starts = calendar_period_starts(date(2026, 12, 1), date(2026, 12, 30))
    answer = reopening(task, starts, date(2026, 12, 30))
    assert (answer.opening, answer.opens_on) == (Opening.REOPENED, date(2026, 12, 3))


def test_last_completion_is_the_last_event_completed_in_list_order() -> None:
    """The day of a completion is `on`, else the day of `at`; the last event `completed` of the
    list counts, even when an earlier one bears a later day."""
    events = (
        _completed(date(2026, 12, 21)),
        Event(event=EventName.REOPENED, on=date(2026, 12, 28)),
        Event(event=EventName.COMPLETED, at=parse_timestamp("2026-12-29T09:00+01:00")),
    )
    assert last_completion(events) == date(2026, 12, 29)
    assert last_completion((*events, _completed(date(2026, 12, 10)))) == date(2026, 12, 10)


def test_undated_last_completion_is_undated_despite_an_earlier_day() -> None:
    """A last event `completed` without `on` and `at` gives no day, even after a dated one."""
    events = (_completed(date(2026, 12, 21)), Event(event=EventName.COMPLETED))
    assert last_completion(events) is None
    task = _task("week", *events)
    assert reopening(task, PeriodStarts(), date(2026, 12, 30)).opening is Opening.UNDATED


# --- Series that the input supplies ------------------------------------------------------------

ROUNDS = (date(2026, 11, 30), date(2027, 1, 11), date(2027, 2, 22))


@pytest.mark.parametrize("rule", ["round", "seminar"])
def test_rule_without_series_is_unresolved_by_default(rule: str) -> None:
    """The default gives no series for `round` nor for a named rule: the task stays open."""
    completed = date(2026, 12, 1)
    answer = _answer(rule, completed, date(2027, 3, 1))
    assert answer == Reopening(rule, Opening.UNRESOLVED, completed)
    assert not calendar_period_starts(completed, date(2027, 3, 1)).resolves(rule)


@pytest.mark.parametrize("rule", ["round", "seminar"])
def test_supplied_series_resolves_a_rule_key(rule: str) -> None:
    """A series supplied for the key alone resolves the rule, with no rule of `planning` read."""
    starts = PeriodStarts({rule: ROUNDS})
    task = _task(rule, _completed(date(2026, 12, 1)))
    assert reopening(task, starts, date(2027, 1, 10)).opening is Opening.PENDING
    answer = reopening(task, starts, date(2027, 3, 1))
    assert (answer.opening, answer.opens_on) == (Opening.REOPENED, date(2027, 1, 11))


def test_supplied_weeks_replace_the_calendar_weeks() -> None:
    """Weeks of commitment that begin on a Tuesday replace the Mondays under `W` and `week`."""
    calendar = calendar_period_starts(date(2026, 12, 1), date(2027, 1, 31))
    commitment = (date(2026, 12, 8), date(2026, 12, 15), date(2026, 12, 22), date(2026, 12, 29))
    starts = PeriodStarts({**calendar.series, "W": commitment, "week": commitment})
    completed = _completed(date(2026, 12, 14))
    assert reopening(_task("week", completed), starts, date(2026, 12, 21)).opens_on == date(
        2026, 12, 15
    )
    answer = reopening(_task("P2W", completed), starts, date(2026, 12, 28))
    assert (answer.opening, answer.opens_on) == (Opening.REOPENED, date(2026, 12, 22))
    assert reopening(_task("P1M", completed), starts, date(2027, 1, 2)).opens_on == date(2027, 1, 1)


def test_rule_parts_read_a_period_or_a_key() -> None:
    """A period counts its number of starts of its unit; a key counts one start of its series."""
    assert [rule_parts(rule) for rule in ("P3D", "P10M", "week", "P0W")] == [
        (3, "D"),
        (10, "M"),
        (1, "week"),
        (1, "P0W"),
    ]


def test_task_without_rule_is_refused() -> None:
    """The algorithm answers for a recurring task only."""
    with pytest.raises(ValueError, match="states no rule of recurrence"):
        reopening(Task(key="once", action="Act once"), PeriodStarts(), date(2026, 12, 30))
