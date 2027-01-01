"""Tests of the time spent: the spans, their sums, `consumed` and the time of verification."""

from __future__ import annotations

from datetime import date, datetime, timedelta, timezone

from anagraphe_read import Target

from horai.tracking.formats import Family
from horai.tracking.loader import LoadedPlan
from horai.tracking.records.clock import ClockEntry, ClockEvent, ClockLog
from horai.tracking.records.outputs import Deliverable
from horai.tracking.records.plan import Plan
from horai.tracking.records.work import (
    Coordination,
    Overhead,
    Request,
    Review,
    Task,
    Wait,
    WorkPackage,
)
from horai.tracking.resolution import NameIndex
from horai.tracking.target_output import ManagementOutput
from horai.tracking.time_spent import RecordRef, TimeSpent, spans, split_by_day

PARIS = timezone(timedelta(hours=1))
H = timedelta(hours=1)


def _at(day: int, hour: int, minute: int = 0, month: int = 12) -> datetime:
    year = 2026 if month == 12 else 2027
    return datetime(year, month, day, hour, minute, tzinfo=PARIS)


def _start(moment: datetime, key: str) -> ClockEntry:
    return ClockEntry(at=moment, event=ClockEvent.START, task=Target(id=key))


def _stop(moment: datetime) -> ClockEntry:
    return ClockEntry(at=moment, event=ClockEvent.STOP)


REVIEWED = Task(
    key="review-delivery",
    action="Review the delivery",
    coordination=Coordination(
        request=Request(
            sent_on=date(2026, 12, 18),
            wait=Target(id="delivery"),
            review=Review(test="The tests pass"),
        )
    ),
)
PLAN = Plan(
    deliverables={"article": Deliverable(id="article", title="Article", type="article")},
    work_packages={
        "draft": WorkPackage(
            key="draft",
            output="Draft",
            serves=Target(id="article"),
            tasks={"write": Task(key="write", action="Write")},
        )
    },
    tasks={
        "plan-week": Task(key="plan-week", action="Plan the week", serves=Overhead.OVERHEAD),
        "read-paper": Task(key="read-paper", action="Read", serves=Target(id="article")),
        "browse": Task(key="browse", action="Browse"),
        "review-delivery": REVIEWED,
    },
    waits={"delivery": Wait(key="delivery", expects="The code", received_on=date(2026, 12, 22))},
    clock_logs=(
        ClockLog(
            month="2026-12",
            entries=(
                _start(_at(21, 9), "write"),
                _stop(_at(21, 11)),
                _start(_at(21, 14), "draft"),
                _start(_at(21, 15), "plan-week"),
                _stop(_at(21, 15, 30)),
                _start(_at(21, 23), "read-paper"),
                _stop(_at(22, 1, 30)),
                _start(_at(22, 9), "browse"),
                _start(_at(22, 10), "absent-task"),
                _stop(_at(22, 10, 15)),
                _start(_at(21, 16), "review-delivery"),
                _stop(_at(21, 17)),
                _start(_at(22, 14), "review-delivery"),
                _stop(_at(22, 16)),
                _start(_at(31, 23), "write"),
            ),
        ),
        ClockLog(month="2027-01", entries=(_stop(_at(1, 0, 30, month=1)),)),
    ),
)
LOADED = LoadedPlan(PLAN, {})
TIME = TimeSpent(LOADED, NameIndex(LOADED))


def test_entries_of_every_clock_log_are_merged_before_pairing() -> None:
    """A `start` of December is closed by a `stop` of the clock log of January."""
    last = spans(LOADED)[-1]
    assert (last.target.id, last.start, last.end) == ("write", _at(31, 23), _at(1, 0, 30, 1))


def test_span_across_midnight_is_split_by_day() -> None:
    """A span from 23:00 to 01:30 counts one hour on its first day and the rest on the next."""
    (span,) = [span for span in spans(LOADED) if span.target.id == "read-paper"]
    assert split_by_day(span) == ((date(2026, 12, 21), H), (date(2026, 12, 22), 1.5 * H))


def test_running_span_runs_until_the_moment_given() -> None:
    """A span still open runs until the moment given, and is left out without one."""
    plan = Plan(clock_logs=(ClockLog(month="2026-12", entries=(_start(_at(30, 9), "write"),)),))
    loaded = LoadedPlan(plan, {})
    assert not spans(loaded)
    running = spans(loaded, _at(30, 10, 30))
    assert [(span.running, span.duration) for span in running] == [(True, 1.5 * H)]
    assert not spans(loaded, _at(30, 9))


def test_sums_per_task_per_parent_per_output_and_per_day() -> None:
    """Each span counts under its task, its parent, its target output and its days."""
    assert TIME.by_task() == {
        "write": 3.5 * H,
        "plan-week": 0.5 * H,
        "read-paper": 2.5 * H,
        "browse": H,
        "review-delivery": 3 * H,
    }
    assert TIME.by_parent() == {
        RecordRef(Family.WORK_PACKAGE, "draft"): 4.5 * H,
        Overhead.OVERHEAD: 0.5 * H,
        RecordRef(Family.DELIVERABLE, "article"): 2.5 * H,
    }
    assert TIME.by_output() == {
        RecordRef(Family.DELIVERABLE, "article"): 7 * H,
        ManagementOutput(Family.TASK, "plan-week"): 0.5 * H,
    }
    assert TIME.by_day() == {
        date(2026, 12, 21): 5.5 * H,
        date(2026, 12, 22): 4.75 * H,
        date(2026, 12, 31): H,
        date(2027, 1, 1): 0.5 * H,
    }


def test_consumed_sums_the_work_package_and_its_tasks() -> None:
    """`consumed` counts the time on the work package itself and on its tasks."""
    assert TIME.consumed(PLAN.work_packages["draft"]) == 4.5 * H
    assert TIME.consumed(WorkPackage(key="unworked")) == timedelta(0)


def test_time_of_verification_counts_the_sessions_from_the_day_of_received_on() -> None:
    """The span of the day before `received_on` is left out, the span on that day counts."""
    assert TIME.verification(REVIEWED) == 2 * H
    assert TIME.verifications() == {"review-delivery": 2 * H}
    assert TIME.verification(PLAN.tasks["browse"]) is None


def test_span_that_starts_the_day_before_received_on_counts_not_at_all() -> None:
    """A span that starts before midnight of `received_on` and ends after it counts not at all."""
    plan = Plan(
        tasks={"review-delivery": REVIEWED},
        waits=PLAN.waits,
        clock_logs=(
            ClockLog(
                month="2026-12",
                entries=(_start(_at(21, 23), "review-delivery"), _stop(_at(22, 1))),
            ),
        ),
    )
    loaded = LoadedPlan(plan, {})
    assert TimeSpent(loaded, NameIndex(loaded)).verification(REVIEWED) == timedelta(0)


def test_unresolved_target_is_summed_apart_with_its_target() -> None:
    """The time of a missing target counts under the unresolved time, and under its day."""
    assert TIME.unresolved() == {Target(id="absent-task"): 0.25 * H}
