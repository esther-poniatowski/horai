"""
Checks of the clock entries of every clock log of the plan.

- **Stops.** The entries of every clock log are merged and sorted by their moment, as the time spent
  pairs them. A `stop` that follows no `start` closes no running span, and draws a warning.
- **Targets.** A `start` whose target does not resolve to a task or to a work package opens a span
  whose time is unresolved, and draws a warning that names its target and its time.
"""

from __future__ import annotations

from collections.abc import Iterator
from datetime import datetime

from anagraphe_read import Target

from horai.issues import Issue, Severity

from ..loader import Family
from ..records.clock import ClockEntry, ClockEvent
from ..resolution import Status
from .context import CheckContext, written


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


def check_clock_targets(context: CheckContext) -> Iterator[Issue]:
    """Each span whose target does not resolve to a task or to a work package draws the warning
    `clock/unresolved`, located at the log of its `start`, one per entry, so that the time of the
    unresolved spans is named.

    A target that names an appointment falls here, since `planning` supplies the appointments.
    """
    months: dict[tuple[datetime, Target | None, str | None], str] = {}
    for entry, month in _entries(context):
        repository = context.loaded.repository(Family.CLOCK_LOG, month)
        months.setdefault((entry.at, entry.task, repository), month)
    for charge in context.time.charges:
        if charge.record is not None:
            continue
        span = charge.span
        resolution = charge.resolution
        if resolution.status is Status.FOUND and resolution.named is not None:
            reason = f"names the {resolution.named.family} {resolution.named.key}"
        elif resolution.status is Status.EXCLUDED:
            reason = "names an excluded identifier"
        else:
            reason = f"names no record in the repository {resolution.repository}"
        message = (
            f"the start of {span.start.isoformat()} on {written(span.target)} {reason}, neither a "
            f"task nor a work package; its {span.duration} are unresolved time"
        )
        month = months.get((span.start, span.target, span.repository), "")
        yield context.issue("clock/unresolved", message, Family.CLOCK_LOG, month, Severity.WARNING)
