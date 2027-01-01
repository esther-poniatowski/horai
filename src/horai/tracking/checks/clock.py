"""
Checks of the clock entries of every clock log of the plan.

- **Stops.** The entries of every clock log are merged and sorted by their moment, as the time spent
  pairs them. A `stop` that follows no `start` closes no running span, and draws a warning.
- **Targets.** Each `start` whose target does not resolve to a task or to a work package draws a
  warning that names its target, whatever the moment of the check; when the time spent counts a
  span for that entry, the warning names its time, which is unresolved time. A target that names an
  excluded identifier draws `reference/excluded`, as in every other position.
"""

from __future__ import annotations

from collections.abc import Iterator
from datetime import datetime, timedelta

from anagraphe_read import Target

from horai.issues import Issue, Severity

from ..loader import Family
from ..records.clock import ClockEntry, ClockEvent
from ..resolution import Status
from ..time_spent import TASK_FAMILIES
from .context import CheckContext, excluded, written

TARGET_FAMILIES = TASK_FAMILIES | {Family.WORK_PACKAGE}
"""The families that the target of a `start` names: a task, or a work package for work without a
task."""


def _entries(context: CheckContext) -> list[tuple[ClockEntry, str]]:
    """Return every clock entry with the month of its log, sorted by moment, the entries of one
    moment in the order of the logs as loaded."""
    return sorted(
        ((entry, log.month) for log in context.loaded.plan.clock_logs for entry in log.entries),
        key=lambda item: item[0].at,
    )


def check_stops(context: CheckContext) -> Iterator[Issue]:
    """A `stop` that closes no running span draws the warning `clock/stop`, located at its log."""
    running = False
    for entry, month in _entries(context):
        if entry.event is ClockEvent.STOP and not running:
            message = f"the stop of {entry.at.isoformat()} closes no running span"
            yield context.issue("clock/stop", message, Family.CLOCK_LOG, month, Severity.WARNING)
        running = entry.event is ClockEvent.START


def _durations(context: CheckContext) -> dict[tuple[datetime, Target, str | None], timedelta]:
    """Return the time of each span that the time spent counts, keyed by the moment, the target
    and the repository of its `start`."""
    durations: dict[tuple[datetime, Target, str | None], timedelta] = {}
    for charge in context.time.charges:
        span = charge.span
        durations.setdefault((span.start, span.target, span.repository), span.duration)
    return durations


def check_clock_targets(context: CheckContext) -> Iterator[Issue]:
    """Each `start` whose target does not resolve to a task or to a work package draws a warning
    located at its log, one per entry, whatever the moment of the check: `reference/excluded` for
    an excluded identifier, `clock/unresolved` otherwise. When the time spent counts a span for the
    entry, the message names its time.

    A target that names an appointment falls here, since `planning` supplies the appointments.
    """
    durations = _durations(context)
    for entry, month in _entries(context):
        if entry.event is not ClockEvent.START or entry.task is None:
            continue
        repository = context.loaded.repository(Family.CLOCK_LOG, month)
        resolution = context.index.resolve(entry.task, repository)
        named = resolution.named
        if (
            resolution.status is Status.FOUND
            and named is not None
            and named.family in TARGET_FAMILIES
        ):
            continue
        duration = durations.get((entry.at, entry.task, repository))
        counted = (
            "; the time spent counts no span for it"
            if duration is None
            else f"; its {duration} are unresolved time"
        )
        field = f"target {written(entry.task)} of the start of {entry.at.isoformat()}"
        if resolution.status is Status.EXCLUDED:
            consequence = "the entry names no task and no work package" + counted
            yield excluded(
                context, (Family.CLOCK_LOG, month), field, str(entry.task.id), consequence
            )
            continue
        if named is not None:
            reason = f"names the {named.family} {named.key}"
        else:
            reason = f"names no record in the repository {resolution.repository}"
        message = f"the {field} {reason}, neither a task nor a work package{counted}"
        yield context.issue("clock/unresolved", message, Family.CLOCK_LOG, month, Severity.WARNING)
