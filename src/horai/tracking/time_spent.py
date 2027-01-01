"""
Time spent, computed from the clock entries of every clock log and stored nowhere.

The entries of every clock log are merged and sorted by their moment. A `start` opens a span on its
target, which the next clock entry closes, whether a `stop` or the `start` of another target. A
span still open runs until the moment given, when one is given, and is left out otherwise. A span
is split at each midnight, in the time zone of its start, to be summed per day.

The target of a span is a logical target, resolved through the index of the named records from the
repository of its clock log. It names a task, or a work package for work without a task. Each span
is charged:

- to its task, when it names a task;
- to its parent: the work package of the task, the work package that the entry names, or, for a
  loose task, the record that its `serves` names, or the overhead;
- to the target output of its task or of its work package.

A span whose target is excluded, missing, or names a record of another family enters the unresolved
time, under its target, so that no time is lost. The `consumed` of a work package sums the spans on
the work package and on its tasks over their whole life. On a task whose request holds a `review`
and whose wait records `received_on`, the time of verification sums the spans on the task whose
start, read as a date in its own time zone, is not earlier than `received_on`; a span counts whole
or not at all.

A period of days, both included, restricts every sum to the parts of the spans that fall on its
days, each span split at midnight in the time zone of its start, so that a report over a week
counts the time of that week alone. Whether a span counts as time of verification still reads the
day of its start, so that a span cut by the start of the period keeps its answer.
"""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Hashable, Iterable, Iterator, Mapping
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from typing import TypeAlias, TypeVar

from anagraphe_read import Target

from .formats import Family
from .loader import LoadedPlan
from .placement import plan_tasks, task_repository, work_package_of
from .records.clock import ClockEvent
from .records.work import Overhead, Task, Wait, WorkPackage
from .resolution import NameIndex, Resolution, Status
from .target_output import ManagementOutput, TargetOutput, task_output, work_package_output

TASK_FAMILIES = frozenset({Family.TASK, Family.ARCHIVED_TASK})
"""The families of a task, which a clock entry names for work on that task."""


@dataclass(frozen=True)
class RecordRef:
    """A record named by its family and its key, which identify it in a plan."""

    family: str
    """The family of the record, as the index of the named records states it."""
    key: str
    """The identifier of the record."""


Parent: TypeAlias = RecordRef | Overhead
"""The parent of a span: a work package, the record named by the `serves` of a loose task, or the
overhead."""
OutputRef: TypeAlias = RecordRef | ManagementOutput
"""The target output of a span: a deliverable, an asset, or a management output."""


@dataclass(frozen=True)
class Span:
    """A period of work on one target, between a `start` and the next clock entry."""

    target: Target
    """The logical target of the `start`, as written."""
    repository: str | None
    """The repository of the clock log that holds the `start`, from which the target resolves."""
    start: datetime
    """The moment of the `start`."""
    end: datetime
    """The moment of the next clock entry, or the moment given for a running span."""
    running: bool = False
    """Whether no clock entry closes the span yet."""
    recalled: bool = False
    """Whether the `start` is marked `recalled`."""

    @property
    def duration(self) -> timedelta:
        """The length of the span."""
        return self.end - self.start


def spans(loaded: LoadedPlan, moment: datetime | None = None) -> tuple[Span, ...]:
    """Pair the clock entries of every clock log of the plan into spans, in the order of start.

    Parameters
    ----------
    loaded : ~horai.tracking.loader.LoadedPlan
        The loaded plan, whose clock logs hold the entries.
    moment : datetime | None
        The end of a span still open, with the offset of its time zone; without it, an open span is
        left out.
    """
    entries = sorted(
        (
            (entry, loaded.repository(Family.CLOCK_LOG, log.month))
            for log in loaded.plan.clock_logs
            for entry in log.entries
        ),
        key=lambda item: item[0].at,
    )
    result: list[Span] = []
    for position, (entry, repository) in enumerate(entries):
        if entry.event is not ClockEvent.START or entry.task is None:
            continue
        recalled = entry.recalled is True
        if position + 1 < len(entries):
            end = entries[position + 1][0].at
            result.append(Span(entry.task, repository, entry.at, end, recalled=recalled))
        elif moment is not None and moment > entry.at:
            result.append(Span(entry.task, repository, entry.at, moment, True, recalled))
    return tuple(result)


def split_by_day(span: Span) -> tuple[tuple[date, timedelta], ...]:
    """Split a span at each midnight, in the time zone of its start.

    Examples
    --------
    >>> from datetime import timezone
    >>> paris = timezone(timedelta(hours=1))
    >>> span = Span(Target(id="t"), None, datetime(2026, 12, 29, 23, tzinfo=paris),
    ...             datetime(2026, 12, 30, 1, 30, tzinfo=paris))
    >>> [(str(day), str(length)) for day, length in split_by_day(span)]
    [('2026-12-29', '1:00:00'), ('2026-12-30', '1:30:00')]
    """
    parts: list[tuple[date, timedelta]] = []
    cursor = span.start
    while cursor < span.end:
        midnight = datetime.combine(
            cursor.date() + timedelta(days=1), datetime.min.time(), cursor.tzinfo
        )
        end = min(midnight, span.end)
        parts.append((cursor.date(), end - cursor))
        cursor = end
    return tuple(parts)


@dataclass(frozen=True)
class Period:
    """A span of days, both included, over which the time spent is summed.

    Examples
    --------
    >>> from datetime import timezone
    >>> paris = timezone(timedelta(hours=1))
    >>> span = Span(Target(id="t"), None, datetime(2026, 12, 27, 23, tzinfo=paris),
    ...             datetime(2026, 12, 28, 1, 30, tzinfo=paris))
    >>> str(Period(date(2026, 12, 28), date(2027, 1, 3)).length(span))
    '1:30:00'
    """

    first: date
    """The first day of the period."""
    last: date
    """The last day of the period, included."""

    def __post_init__(self) -> None:
        if self.last < self.first:
            raise ValueError(f"the period ends on {self.last}, before its first day {self.first}")

    def holds(self, day: date) -> bool:
        """Whether `day` falls within the period."""
        return self.first <= day <= self.last

    def length(self, span: Span) -> timedelta:
        """Return the part of `span` that falls on the days of the period, the span split at
        each midnight in the time zone of its start."""
        return sum((length for day, length in split_by_day(span) if self.holds(day)), timedelta(0))


@dataclass(frozen=True)
class Charge:
    """Where the time of one span is charged."""

    span: Span
    """The span."""
    resolution: Resolution
    """The resolution of the target of the span."""
    record: RecordRef | None = None
    """The task or the work package that the span names; None for unresolved time."""
    parent: Parent | None = None
    """The parent of the span; None for unresolved time and for a loose task without a parent."""
    output: OutputRef | None = None
    """The target output of the span; None when its task or its work package has none."""


Key = TypeVar("Key", bound=Hashable)


def _sum(pairs: Iterable[tuple[Key, timedelta]]) -> dict[Key, timedelta]:
    """Sum the durations of the pairs under their keys."""
    totals: dict[Key, timedelta] = defaultdict(timedelta)
    for key, length in pairs:
        totals[key] += length
    return dict(totals)


class TimeSpent:
    """The spans of a plan, each charged to its task, its parent and its target output.

    Parameters
    ----------
    loaded : ~horai.tracking.loader.LoadedPlan
        The loaded plan, whose clock logs hold the entries.
    index : ~horai.tracking.resolution.NameIndex
        The index of the named records, which resolves the target of each span.
    moment : datetime | None
        The end of a span still open; without it, an open span is left out.
    period : Period | None
        The days over which every sum counts the time; without it, the whole life of the plan.
    """

    def __init__(
        self,
        loaded: LoadedPlan,
        index: NameIndex,
        moment: datetime | None = None,
        period: Period | None = None,
    ) -> None:
        self._loaded = loaded
        self._index = index
        self._period = period
        self.charges: tuple[Charge, ...] = tuple(
            self._charge(span) for span in spans(loaded, moment)
        )
        """The spans of the plan, in the order of start, each with its charge."""

    def _charge(self, span: Span) -> Charge:
        """Resolve the target of a span, and charge it to its task, its parent and its output."""
        resolution = self._index.resolve(span.target, span.repository)
        named = resolution.named
        if resolution.status is not Status.FOUND or named is None:
            return Charge(span, resolution)
        record = named.record
        if named.family in TASK_FAMILIES and isinstance(record, Task):
            parent = self._task_parent(record)
            output = task_output(record, self._loaded, self._index)
        elif named.family == Family.WORK_PACKAGE and isinstance(record, WorkPackage):
            parent = RecordRef(Family.WORK_PACKAGE, record.key)
            output = work_package_output(record, self._loaded, self._index)
        else:
            return Charge(span, resolution)
        return Charge(
            span, resolution, RecordRef(named.family, named.key), parent, _output_ref(output)
        )

    def _task_parent(self, task: Task) -> Parent | None:
        """Return the work package of a task, or, for a loose task, the record that its `serves`
        names, or the overhead; None without a parent or for an unresolved `serves`."""
        package = work_package_of(self._loaded.plan, task.key)
        if package is not None:
            return RecordRef(Family.WORK_PACKAGE, package.key)
        resolved = self._index.resolve_serves(task.serves, task_repository(self._loaded, task.key))
        if resolved is None or isinstance(resolved, Overhead):
            return resolved
        if resolved.status is not Status.FOUND or resolved.named is None:
            return None
        return RecordRef(resolved.named.family, resolved.named.key)

    def _counted(self) -> Iterator[tuple[Charge, timedelta]]:
        """Yield each charge with the length of its span that counts: the whole span without a
        period, and its part on the days of the period otherwise, a span outside the period left
        out."""
        for charge in self.charges:
            if self._period is None:
                yield charge, charge.span.duration
                continue
            length = self._period.length(charge.span)
            if length:
                yield charge, length

    def _resolved(self) -> Iterator[tuple[Charge, timedelta]]:
        """Yield the charges of the spans whose target names a task or a work package, each with
        the length that counts."""
        return ((charge, length) for charge, length in self._counted() if charge.record is not None)

    def by_task(self) -> dict[str, timedelta]:
        """Return the time spent on each task, keyed by the identifier of the task."""
        return _sum(
            (charge.record.key, length)
            for charge, length in self._resolved()
            if charge.record is not None and charge.record.family in TASK_FAMILIES
        )

    def by_parent(self) -> dict[Parent, timedelta]:
        """Return the time spent under each parent; the time of a loose task without a parent is
        left out."""
        return _sum(
            (charge.parent, length)
            for charge, length in self._resolved()
            if charge.parent is not None
        )

    def by_output(self) -> dict[OutputRef, timedelta]:
        """Return the time spent for each target output; the time without one is left out."""
        return _sum(
            (charge.output, length)
            for charge, length in self._resolved()
            if charge.output is not None
        )

    def by_day(self) -> dict[date, timedelta]:
        """Return the time spent on each day, in the time zone of the start of each span, the
        unresolved time included."""
        return _sum(
            (day, length)
            for charge in self.charges
            for day, length in split_by_day(charge.span)
            if self._period is None or self._period.holds(day)
        )

    def unresolved(self) -> dict[Target, timedelta]:
        """Return the time of the spans whose target is excluded, missing or names a record of
        another family than a task or a work package, keyed by the target with its repository."""
        return _sum(
            (charge.span.target.normalized(charge.span.repository), length)
            for charge, length in self._counted()
            if charge.record is None
        )

    def consumed(self, package: WorkPackage) -> timedelta:
        """Return the time spent on a work package and on its tasks over their whole life, or
        over the period when one is given."""
        return self.by_parent().get(RecordRef(Family.WORK_PACKAGE, package.key), timedelta(0))

    def verification(self, task: Task) -> timedelta | None:
        """Return the time of verification of a task, or None when it has none.

        A task has a time of verification when its request holds a `review` and the target `wait`
        of that request resolves to a wait that records `received_on`. The time sums the spans on
        the task whose start, read as a date in its own time zone, is not earlier than
        `received_on`, each over the period when one is given.
        """
        request = None if task.coordination is None else task.coordination.request
        if request is None or request.review is None or request.wait is None:
            return None
        resolution = self._index.resolve(request.wait, task_repository(self._loaded, task.key))
        wait = None if resolution.named is None else resolution.named.record
        if resolution.status is not Status.FOUND or not isinstance(wait, Wait):
            return None
        received = wait.received_on
        if received is None:
            return None
        return sum(
            (
                length
                for charge, length in self._resolved()
                if charge.record is not None
                and charge.record.family in TASK_FAMILIES
                and charge.record.key == task.key
                and charge.span.start.date() >= received
            ),
            timedelta(0),
        )

    def verifications(self) -> Mapping[str, timedelta]:
        """Return the time of verification of every task that has one, keyed by its identifier."""
        found = {task.key: self.verification(task) for task in plan_tasks(self._loaded.plan)}
        return {key: value for key, value in found.items() if value is not None}


def _output_ref(output: TargetOutput) -> OutputRef | None:
    """Return the output of a target output as a hashable reference, or None."""
    found = output.output
    if found is None or isinstance(found, ManagementOutput):
        return found
    return RecordRef(found.family, found.key)
