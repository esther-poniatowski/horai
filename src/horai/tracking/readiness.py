"""
Readiness and waiting of a task, and the completion of a named record for its dependents.

A record named by an entry of `depends_on` counts as completed by its family alone:

- a task, of a store or of the archive, once its status is `completed` or `dropped`, so a recurring
  task that its rule opened again counts as open;
- a work package once its status is `completed` or `dropped`, so `reduced` and `paused` leave it
  open;
- a wait once its `received_on` is set and not later than the day;
- an intermediate output once its producing task has the status `completed`;
- a one-shot deliverable or an endeavor record once its last event is `completed` or `dropped`, as a
  work package;
- a standing deliverable or an asset once its events include `released`, whatever follows;
- a record supplied by `planning` once its `completed_on` is set and not later than the day;
- an excluded or missing target never.

A task is ready once every entry of its own `depends_on`, and of the `depends_on` of its work
package, counts as completed, once its `ready_from`, when stated, is not later than the day, and
while neither the task nor its work package has the status `paused`. The event `resumed` ends the
pause, since the status is read from the last event alone. A paused work package stays open for its
dependents, as the rule of completion above states. A task is waiting from the `sent_on` of its
request, inclusive, until the wait that `request.wait` names records `received_on`. The waiting is
a value apart from the readiness, and does not enter it.

An open task awaits a response when it is waiting, depends on a wait that records no `received_on`
up to the day, or depends on an open task of the same work package that meets one of these
conditions. A work package is waiting when it holds an open waiting task, and when each of its open
tasks awaits a response. An open task is a task whose status is neither `completed` nor `dropped`.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass
from datetime import date
from enum import StrEnum
from types import MappingProxyType

from .formats import Family
from .loader import LoadedPlan
from .placement import task_repository, work_package_of
from .records.events import EventName
from .records.outputs import Asset, Deliverable, EndeavorRecord
from .records.work import Dependency, Task, Wait, WorkPackage
from .recurrence import PeriodStarts
from .resolution import Named, NameIndex, Resolution, Status
from .status import last_event, record_status, task_status

CLOSED = frozenset({EventName.COMPLETED, EventName.DROPPED})
"""The statuses of a task, a work package, a one-shot deliverable or an endeavor record that
release its dependents."""


def _task_done(named: Named, starts: PeriodStarts, day: date) -> bool:
    """A task of a store or of the archive: its status is `completed` or `dropped`."""
    record = named.record
    return isinstance(record, Task) and task_status(record, starts, day).value in CLOSED


def _package_done(named: Named, _starts: PeriodStarts, _day: date) -> bool:
    """A work package: its status is `completed` or `dropped`."""
    record = named.record
    return isinstance(record, WorkPackage) and last_event(record.events) in CLOSED


def _wait_done(named: Named, _starts: PeriodStarts, day: date) -> bool:
    """A wait: its `received_on` is set and not later than the day."""
    record = named.record
    return isinstance(record, Wait) and record.received_on is not None and record.received_on <= day


def _output_done(named: Named, starts: PeriodStarts, day: date) -> bool:
    """An intermediate output: its producing task has the status `completed`."""
    record = named.record
    return (
        isinstance(record, Task) and task_status(record, starts, day).value is EventName.COMPLETED
    )


def _deliverable_done(named: Named, _starts: PeriodStarts, _day: date) -> bool:
    """A one-shot deliverable: its last event is `completed` or `dropped`; a standing
    deliverable: its events include `released`."""
    record = named.record
    if not isinstance(record, Deliverable):
        return False
    if record.is_one_shot:
        return last_event(record.events) in CLOSED
    return any(event.event is EventName.RELEASED for event in record.events)


def _asset_done(named: Named, _starts: PeriodStarts, _day: date) -> bool:
    """An asset: its events include `released`, whatever follows."""
    record = named.record
    return isinstance(record, Asset) and any(
        event.event is EventName.RELEASED for event in record.events
    )


def _endeavor_done(named: Named, _starts: PeriodStarts, _day: date) -> bool:
    """An endeavor record: its last event is `completed` or `dropped`."""
    record = named.record
    return isinstance(record, EndeavorRecord) and last_event(record.events) in CLOSED


_DONE: Mapping[str, Callable[[Named, PeriodStarts, date], bool]] = MappingProxyType(
    {
        Family.TASK: _task_done,
        Family.ARCHIVED_TASK: _task_done,
        Family.WORK_PACKAGE: _package_done,
        Family.WAIT: _wait_done,
        Family.INTERMEDIATE_OUTPUT: _output_done,
        Family.DELIVERABLE: _deliverable_done,
        Family.ASSET: _asset_done,
        Family.ENDEAVOR: _endeavor_done,
    }
)
"""The rule of completion of each family of `tracking` that a target can name."""


def completed_for_dependents(resolution: Resolution, starts: PeriodStarts, day: date) -> bool:
    """Whether the record that a target designates counts as completed for its dependents on `day`.

    Parameters
    ----------
    resolution : ~horai.tracking.resolution.Resolution
        The resolution of the target `on` of an entry of `depends_on`.
    starts : ~horai.tracking.recurrence.PeriodStarts
        The input of recurrence, read for a recurring task whose last event is `completed`.
    day : datetime.date
        The day asked.

    Examples
    --------
    >>> from anagraphe_read import Target
    >>> wait = Wait(key="reply", expects="A reply", received_on=date(2026, 12, 22))
    >>> found = Resolution(Target(id="reply"), None, Status.FOUND,
    ...                    Named(Family.WAIT, "reply", None, wait))
    >>> completed_for_dependents(found, PeriodStarts(), date(2026, 12, 21))
    False
    >>> completed_for_dependents(found, PeriodStarts(), date(2026, 12, 22))
    True
    """
    named = resolution.named
    if resolution.status is not Status.FOUND or named is None:
        return False
    if named.record is None:
        return named.completed_on is not None and named.completed_on <= day
    rule = _DONE.get(named.family)
    return rule is not None and rule(named, starts, day)


@dataclass(frozen=True)
class BlockingEntry:
    """An entry of `depends_on` whose record does not count as completed."""

    dependency: Dependency
    """The entry as written."""
    resolution: Resolution
    """The resolution of its target: an open record, an excluded key or a missing record."""
    work_package: str | None = None
    """The key of the work package that states the entry; None for an entry of the task itself."""


class PauseMark(StrEnum):
    """Which paused record holds a task back, whatever the entries of its `depends_on`."""

    TASK = "task"
    """The task itself has the status `paused`."""
    WORK_PACKAGE = "work-package"
    """The work package of the task has the status `paused`."""


@dataclass(frozen=True)
class Readiness:
    """The readiness of a task on one day."""

    blocking: tuple[BlockingEntry, ...] = ()
    """The entries of `depends_on` that block the task: those of the task, then those of its work
    package, each in the order of the entries."""
    not_before: date | None = None
    """The `ready_from` of the task, when it is later than the day asked."""
    paused: PauseMark | None = None
    """The paused record that holds the task back: the task itself, else its work package; None
    when neither has the status `paused`."""

    @property
    def ready(self) -> bool:
        """Whether no entry blocks the task, its `ready_from` is reached, and neither the task nor
        its work package is paused."""
        return not self.blocking and self.not_before is None and self.paused is None


def _pause(
    task: Task, package: WorkPackage | None, starts: PeriodStarts, day: date
) -> PauseMark | None:
    """Return the paused record that holds a task back on `day`: the task, else its work package,
    each read from its status; None when neither is paused."""
    if task_status(task, starts, day).value is EventName.PAUSED:
        return PauseMark.TASK
    if package is not None and record_status(package).value is EventName.PAUSED:
        return PauseMark.WORK_PACKAGE
    return None


def readiness(
    task: Task, loaded: LoadedPlan, index: NameIndex, starts: PeriodStarts, day: date
) -> Readiness:
    """Return the readiness of a task on `day`, from the entries of its own `depends_on`, from
    those of its work package, from its `ready_from`, and from the status of the task and of its
    work package.

    The entries of the task resolve from the repository of the file of the task, and the entries of
    its work package from the repository of the file of the work package.
    """
    sources: list[tuple[tuple[Dependency, ...], str | None, str | None]] = [
        (task.depends_on, task_repository(loaded, task.key), None)
    ]
    package = work_package_of(loaded.plan, task.key)
    if package is not None:
        repository = loaded.repository(Family.WORK_PACKAGE, package.key)
        sources.append((package.depends_on, repository, package.key))
    blocking = tuple(
        BlockingEntry(dependency, resolution, holder)
        for entries, repository, holder in sources
        for dependency, resolution in zip(
            entries, index.resolve_dependencies(entries, repository), strict=True
        )
        if not completed_for_dependents(resolution, starts, day)
    )
    not_before = task.ready_from if task.ready_from is not None and task.ready_from > day else None
    return Readiness(blocking, not_before, _pause(task, package, starts, day))


class WaitMark(StrEnum):
    """Why the wait of a sent request cannot be read, so that the task is held waiting."""

    NO_WAIT = "no-wait"
    """The request names no wait."""
    UNRESOLVED_WAIT = "unresolved-wait"
    """The target `wait` resolves to an excluded key or to no record."""
    NOT_A_WAIT = "not-a-wait"
    """The target `wait` names a record of another family."""


@dataclass(frozen=True)
class Waiting:
    """Whether a task awaits the response to its request on one day."""

    waiting: bool
    """Whether the request is sent, on or before the day, and its wait records no `received_on`
    up to the day."""
    sent_on: date | None = None
    """The day on which the request was sent; None for a task without a sent request."""
    wait: Resolution | None = None
    """The resolution of the target `wait` of the request; None when the request names none."""
    mark: WaitMark | None = None
    """For a sent request, why its wait cannot be read."""


def waiting(task: Task, loaded: LoadedPlan, index: NameIndex, day: date) -> Waiting:
    """Return whether a task awaits the response to its request on `day`.

    A task without a request, or whose request is not sent by `day`, is not waiting. A sent request
    whose wait cannot be read keeps the task waiting, with a mark.
    """
    request = None if task.coordination is None else task.coordination.request
    if request is None or request.sent_on is None:
        return Waiting(False)
    sent_on = request.sent_on
    if sent_on > day:
        return Waiting(False, sent_on)
    if request.wait is None:
        return Waiting(True, sent_on, None, WaitMark.NO_WAIT)
    resolution = index.resolve(request.wait, task_repository(loaded, task.key))
    named = resolution.named
    if resolution.status is not Status.FOUND or named is None:
        return Waiting(True, sent_on, resolution, WaitMark.UNRESOLVED_WAIT)
    if named.family != Family.WAIT or not isinstance(named.record, Wait):
        return Waiting(True, sent_on, resolution, WaitMark.NOT_A_WAIT)
    received = named.record.received_on
    return Waiting(received is None or received > day, sent_on, resolution)


def _awaits(  # pylint: disable=too-many-arguments,too-many-positional-arguments
    task: Task,
    package: WorkPackage | None,
    loaded: LoadedPlan,
    index: NameIndex,
    starts: PeriodStarts,
    day: date,
    visiting: frozenset[str],
) -> bool:
    """Whether the open task `task` awaits a response on `day`: it is waiting, or depends on a wait
    that records no `received_on` up to the day, or on an open task of its work package `package`
    that awaits a response. The keys of `visiting` end the search, so that a dependency cycle meets
    no condition through itself."""
    if waiting(task, loaded, index, day).waiting:
        return True
    resolutions = index.resolve_dependencies(task.depends_on, task_repository(loaded, task.key))
    for resolution in resolutions:
        named = resolution.named
        if resolution.status is not Status.FOUND or named is None:
            continue
        if isinstance(named.record, Wait) and not _wait_done(named, starts, day):
            return True
        other = None if package is None else package.tasks.get(named.key)
        if (
            named.family == Family.TASK
            and other is not None
            and named.key not in visiting
            and task_status(other, starts, day).value not in CLOSED
            and _awaits(other, package, loaded, index, starts, day, visiting | {named.key})
        ):
            return True
    return False


def awaits_response(
    task: Task, loaded: LoadedPlan, index: NameIndex, starts: PeriodStarts, day: date
) -> bool:
    """Return whether a task awaits a response on `day`, by the rule on the waiting.

    An open task awaits a response when it is waiting, or when it depends on a wait that records no
    `received_on` up to the day, or on an open task of the same work package that awaits a
    response. A task whose status is `completed` or `dropped` awaits none.
    """
    if task_status(task, starts, day).value in CLOSED:
        return False
    package = work_package_of(loaded.plan, task.key)
    return _awaits(task, package, loaded, index, starts, day, frozenset({task.key}))


def work_package_waiting(
    package: WorkPackage, loaded: LoadedPlan, index: NameIndex, starts: PeriodStarts, day: date
) -> bool:
    """Return whether a work package awaits a response on `day`.

    The work package is waiting when it holds an open waiting task, and when each of its open tasks
    is waiting, depends on a wait that records no `received_on` up to the day, or depends on a task
    of the same work package that meets one of these conditions. A dependency cycle among its tasks
    ends the search, so that a task on the cycle meets no condition through it.
    """
    open_tasks = [
        task
        for task in package.tasks.values()
        if task_status(task, starts, day).value not in CLOSED
    ]
    if not any(waiting(task, loaded, index, day).waiting for task in open_tasks):
        return False
    return all(
        _awaits(task, package, loaded, index, starts, day, frozenset({task.key}))
        for task in open_tasks
    )
