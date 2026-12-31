"""
Recurrence: the day on which the rule of a recurring task opens the task again.

A rule of recurrence is a period `P<n>D`, `P<n>W` or `P<n>M`, or a key: a default rule `day`,
`week` or `round`, or a named rule. The point of extension of recurrence is an input of data,
`PeriodStarts`, which gives for each key the sorted dates on which a period begins. The keys are the
units `D`, `W` and `M` of a period, the default rules and the named rules. The algorithm below is
the only reader of that input, and it reads no rule of `planning`:

- a period `P<n>X` opens the task once `n` starts of the series `X` follow its last completion;
- a key opens the task once one start of its series follows its last completion.

A start `s` is counted when `last completion < s <= day`, so that a period that begins on the day of
the completion does not open the task again. The task opens on the day of the counted start, which
the event `reopened` records. A rule whose key has no series is unresolved, and the task stays open.
The last completion is the day of the last event `completed` in the order of the list `events`, and
only a last event `dropped` ends the task, as the status of a record reads its last event alone.

The default, `calendar_period_starts`, gives the days under `D` and `day`, the calendar weeks, which
begin on Monday as in ISO 8601, under `W` and `week`, and the months, which begin on the first,
under `M`. It gives no series for `round` nor for a named rule. `planning` supplies fuller data: the
starts of the cycles, of their iterations and of the named rules, and the weeks of commitment in
place of the calendar weeks.
"""

from __future__ import annotations

import re
from bisect import bisect_right
from collections.abc import Iterable, Mapping
from dataclasses import dataclass, field
from datetime import date, timedelta
from enum import StrEnum
from types import MappingProxyType

from .records.events import Event, EventName
from .records.work import Task

DAY_UNIT = "D"
"""The unit of a period of days, and the key of the series of the days."""
WEEK_UNIT = "W"
"""The unit of a period of weeks, and the key of the series of the weeks."""
MONTH_UNIT = "M"
"""The unit of a period of months, and the key of the series of the months."""
DEFAULT_RULES = ("day", "week", "round")
"""The default rules, each the key of a declared cycle."""

_PERIOD = re.compile(r"P([1-9][0-9]*)([DWM])")


@dataclass(frozen=True)
class PeriodStarts:
    """The input of recurrence: for each key, the dates on which a period begins.

    The constructor sorts each series and removes its repeated dates, and keeps the series in a
    read-only mapping.

    Examples
    --------
    >>> starts = PeriodStarts({"round": [date(2027, 1, 4), date(2026, 12, 7), date(2026, 12, 7)]})
    >>> starts.of("round")
    (datetime.date(2026, 12, 7), datetime.date(2027, 1, 4))
    >>> starts.of("seminar") is None
    True
    """

    series: Mapping[str, Iterable[date]] = field(default_factory=dict)
    """The dates on which a period begins, for each unit of a period and each key of a rule."""

    def __post_init__(self) -> None:
        normalized = {key: tuple(sorted(set(dates))) for key, dates in self.series.items()}
        object.__setattr__(self, "series", MappingProxyType(normalized))

    def of(self, key: str) -> tuple[date, ...] | None:
        """Return the sorted series of `key`, or None when the input gives no series for it."""
        found = self.series.get(key)
        return None if found is None else tuple(found)

    def resolves(self, rule: str) -> bool:
        """Whether the input gives the series that the rule `rule` counts.

        Examples
        --------
        >>> calendar = calendar_period_starts(date(2026, 12, 1), date(2026, 12, 31))
        >>> calendar.resolves("P2W"), calendar.resolves("week"), calendar.resolves("round")
        (True, True, False)
        """
        return self.of(rule_parts(rule)[1]) is not None


def rule_parts(rule: str) -> tuple[int, str]:
    """Return the number of starts that a rule counts and the key of the series that it reads.

    A period `P<n>X` counts `n` starts of the series `X`; any other rule counts one start of the
    series of its own key.

    Examples
    --------
    >>> rule_parts("P2W"), rule_parts("week"), rule_parts("seminar")
    ((2, 'W'), (1, 'week'), (1, 'seminar'))
    """
    match = _PERIOD.fullmatch(rule)
    if match is None:
        return 1, rule
    return int(match.group(1)), match.group(2)


def calendar_period_starts(first: date, last: date) -> PeriodStarts:
    """Return the default series of recurrence over the days from `first` to `last`, both included.

    The days form the series `D` and `day`, the Mondays the series `W` and `week`, and the first
    days of the months the series `M`. A computation that reads several tasks builds the series
    from the earliest last completion of these tasks to the day asked, so that every start that the
    algorithm counts lies in the span.

    Examples
    --------
    >>> starts = calendar_period_starts(date(2026, 12, 27), date(2027, 1, 5))
    >>> starts.of("W"), starts.of("M")
    ((datetime.date(2026, 12, 28), datetime.date(2027, 1, 4)), (datetime.date(2027, 1, 1),))
    >>> len(starts.of("day")), sorted(starts.series)
    (10, ['D', 'M', 'W', 'day', 'week'])
    """
    days = tuple(first + timedelta(days=offset) for offset in range((last - first).days + 1))
    weeks = tuple(day for day in days if day.isoweekday() == 1)
    months = tuple(day for day in days if day.day == 1)
    return PeriodStarts(
        {DAY_UNIT: days, "day": days, WEEK_UNIT: weeks, "week": weeks, MONTH_UNIT: months}
    )


def event_day(event: Event) -> date | None:
    """Return the day of an event: its `on`, else the day of its moment `at` in its own offset."""
    if event.on is not None:
        return event.on
    return None if event.at is None else event.at.date()


def last_completion(events: Iterable[Event]) -> date | None:
    """Return the day of the last event `completed` in the order of the list, or None.

    The answer is None when the list holds no event `completed`, and when its last event
    `completed` states neither `on` nor `at`, even if an earlier one states a day.

    Examples
    --------
    >>> events = [Event(event=EventName.COMPLETED, on=date(2026, 12, 21)),
    ...           Event(event=EventName.REOPENED, on=date(2026, 12, 28))]
    >>> last_completion(events)
    datetime.date(2026, 12, 21)
    >>> last_completion([*events, Event(event=EventName.COMPLETED)]) is None
    True
    """
    completions = [event for event in events if event.event is EventName.COMPLETED]
    return event_day(completions[-1]) if completions else None


class Opening(StrEnum):
    """What the rule of a recurring task states on one day."""

    NOT_COMPLETED = "not-completed"
    """The task records no event `completed`, so it is open."""
    UNDATED = "undated"
    """The last event `completed` of the task states neither `on` nor `at`, so no opening is
    computed."""
    DROPPED = "dropped"
    """The last event of the task is `dropped`, which ends it, so no opening is computed."""
    UNRESOLVED = "unresolved"
    """The input gives no series for the key of the rule, so the task stays open."""
    PENDING = "pending"
    """Fewer starts than the rule counts follow the last completion, up to the day asked."""
    REOPENED = "reopened"
    """The rule has opened the task again, on the day `opens_on`."""


@dataclass(frozen=True)
class Reopening:
    """The answer of the rule of a recurring task on one day."""

    rule: str
    """The rule of recurrence, as written."""
    opening: Opening
    """What the rule states."""
    completed_on: date | None = None
    """The day of the last event `completed`; None when the task records none, or when that
    event states no day."""
    opens_on: date | None = None
    """For `REOPENED`, the day of the counted start on which the rule opened the task."""


def reopening(task: Task, starts: PeriodStarts, day: date) -> Reopening:
    """Return what the rule of the recurring task `task` states on `day`.

    Parameters
    ----------
    task : ~horai.tracking.records.work.Task
        A task that states `recurs`.
    starts : PeriodStarts
        The input of recurrence, whose series cover the days from the last completion of the task
        to `day`.
    day : datetime.date
        The day asked.

    Raises
    ------
    ValueError
        If the task states no rule of recurrence.

    Examples
    --------
    >>> task = Task(key="t", recurs="week", events=(
    ...     Event(event=EventName.COMPLETED, on=date(2026, 12, 27)),))
    >>> starts = calendar_period_starts(date(2026, 12, 27), date(2026, 12, 30))
    >>> reopening(task, starts, date(2026, 12, 30)).opens_on
    datetime.date(2026, 12, 28)
    """
    if task.recurs is None:
        raise ValueError(f"the task {task.key} states no rule of recurrence")
    rule = task.recurs
    if task.events and task.events[-1].event is EventName.DROPPED:
        return Reopening(rule, Opening.DROPPED, last_completion(task.events))
    completed = last_completion(task.events)
    if completed is None:
        undated = any(event.event is EventName.COMPLETED for event in task.events)
        return Reopening(rule, Opening.UNDATED if undated else Opening.NOT_COMPLETED)
    count, key = rule_parts(rule)
    series = starts.of(key)
    if series is None:
        return Reopening(rule, Opening.UNRESOLVED, completed)
    position = bisect_right(series, completed) + count - 1
    if position < len(series) and series[position] <= day:
        return Reopening(rule, Opening.REOPENED, completed, series[position])
    return Reopening(rule, Opening.PENDING, completed)
