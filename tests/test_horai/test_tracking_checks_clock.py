"""Tests of the checks of the clock entries: each rule fires on a planted instance, with the
severity of its rule, and stays silent on the nearest valid neighbour."""

from __future__ import annotations

import pytest

from horai.tracking.checks import check_tracking
from horai.tracking.records.clock import ClockEvent
from horai.tracking.records.plan import Plan
from horai.tracking.records.work import Task, WorkPackage

from .tracking_checks_support import DAY, MOMENT, REPLY, W, Found, clocked, found, loaded_plan

# --- Items 16 and 17: clock ---------------------------------------------------------------------


@pytest.mark.parametrize(
    ("entries", "expected"),
    [
        ((("2026-12-29T10:00+01:00", ClockEvent.STOP, None),), [("clock/stop", "2026-12", W)]),
        (
            (
                ("2026-12-29T10:00+01:00", ClockEvent.START, "t"),
                ("2026-12-29T11:00+01:00", ClockEvent.STOP, None),
                ("2026-12-29T12:00+01:00", ClockEvent.STOP, None),
            ),
            [("clock/stop", "2026-12", W)],
        ),
        (
            (
                ("2026-12-29T10:00+01:00", ClockEvent.START, "t"),
                ("2026-12-29T11:00+01:00", ClockEvent.STOP, None),
            ),
            [],
        ),
    ],
    ids=["alone", "second-stop", "paired"],
)
def test_stop_that_closes_no_running_span(
    entries: tuple[tuple[str, ClockEvent, str | None], ...], expected: Found
) -> None:
    """A stop that follows no start warns, at its clock log."""
    assert found(Plan(tasks={"t": Task(key="t")}, clock_logs=clocked(*entries))) == expected


@pytest.mark.parametrize(
    ("target", "expected"),
    [
        ("absent", [("clock/unresolved", "2026-12", W)]),
        ("reply", [("clock/unresolved", "2026-12", W)]),
        ("p", []),
        ("t", []),
    ],
    ids=["missing", "wait", "work-package", "task"],
)
def test_start_whose_target_is_not_a_task_or_a_work_package(target: str, expected: Found) -> None:
    """A start on a missing record or on a wait warns; a task or a work package does not."""
    plan = Plan(
        work_packages={"p": WorkPackage(key="p", tasks={"t": Task(key="t")})},
        waits={"reply": REPLY},
        clock_logs=clocked(
            ("2026-12-29T10:00+01:00", ClockEvent.START, target),
            ("2026-12-29T11:30+01:00", ClockEvent.STOP, None),
        ),
    )
    assert found(plan) == expected


def test_each_unresolved_start_is_named_with_its_time_and_its_log() -> None:
    """Two starts on one missing target draw two warnings; a span still open runs to the moment."""
    plan = Plan(
        clock_logs=clocked(
            ("2026-12-29T10:00+01:00", ClockEvent.START, "absent"),
            ("2026-12-29T11:30+01:00", ClockEvent.STOP, None),
            ("2026-12-31T11:00+01:00", ClockEvent.START, "absent"),
        )
    )
    issues = check_tracking(loaded_plan(plan), [], DAY, MOMENT)
    assert [(issue.rule, issue.path) for issue in issues] == [
        ("clock/unresolved", "log/clock/2026-12.yml"),
        ("clock/unresolved", "log/clock/2026-12.yml"),
    ]
    assert "1:30:00" in issues[0].message and "1:00:00" in issues[1].message


def test_unresolved_start_is_read_from_the_entries_whatever_the_moment() -> None:
    """A start later than the moment of the check, whose span the time spent does not count, still
    warns, and its message states that no span is counted."""
    plan = Plan(clock_logs=clocked(("2026-12-31T13:00+01:00", ClockEvent.START, "absent")))
    issues = check_tracking(loaded_plan(plan), [], DAY, MOMENT)
    assert [(issue.rule, issue.record) for issue in issues] == [("clock/unresolved", "2026-12")]
    assert issues[0].message == (
        "the target {id: absent} of the start of 2026-12-31T13:00:00+01:00 names no record in the "
        "repository vault, neither a task nor a work package; the time spent counts no span for it"
    )
