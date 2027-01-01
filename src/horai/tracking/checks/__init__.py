"""
The checks of `tracking`: every defect that `horai check` finds in the records of `tracking`.

`check_tracking` returns the issues of the loader, followed by the issues of each check below, in
the order of the list `CHECKS`. Each check reads only values of `tracking`, the day and the moment;
none reads the system clock, a file, the environment, or a value of `planning`. The moment is an
argument, which the command computes from its options. A warning never fails the check; an error
does.

The rules that the schema of a record states, such as the events that each kind of output admits,
are not checked again here, and neither are the defects that the loader reports: the duplicate
identifiers, the suffixes, the name of the stores and the files of `planning`.
"""

from __future__ import annotations

from collections.abc import Callable, Iterable, Iterator
from datetime import date, datetime

from ..issues import Issue
from ..loader import LoadedPlan
from ..placement import plan_tasks
from ..resolution import NameIndex
from ..status import default_period_starts
from ..time_spent import TimeSpent
from .clock import check_clock_targets, check_stops
from .context import CheckContext
from .life import (
    check_assignees,
    check_completion_due,
    check_event_order,
    check_recurrence,
    check_request_dates,
    check_request_wait,
    check_task_start,
)
from .references import (
    check_dependency_cycles,
    check_derived_deliverables,
    check_endeavor_serves,
    check_members,
    check_milestones,
    check_parties,
    check_unresolved_dependencies,
    check_unresolved_serves,
)

Check = Callable[[CheckContext], Iterator[Issue]]
"""A check of `tracking`: the issues that it finds in one context."""

CHECKS: tuple[Check, ...] = (
    check_unresolved_dependencies,
    check_dependency_cycles,
    check_unresolved_serves,
    check_endeavor_serves,
    check_recurrence,
    check_completion_due,
    check_request_dates,
    check_request_wait,
    check_derived_deliverables,
    check_parties,
    check_members,
    check_assignees,
    check_milestones,
    check_task_start,
    check_event_order,
    check_stops,
    check_clock_targets,
)
"""The checks of `tracking`, in the order in which their issues are reported."""


def check_tracking(
    loaded: LoadedPlan, issues: Iterable[Issue], day: date, moment: datetime
) -> list[Issue]:
    """Return the issues of the loader, followed by the issues of every check of `tracking`.

    Parameters
    ----------
    loaded : ~horai.tracking.loader.LoadedPlan
        The loaded plan.
    issues : Iterable[~horai.tracking.issues.Issue]
        The issues that the loader reported on that plan, kept first and in their order.
    day : datetime.date
        The day of the check, which the status, the waiting and the reviews read.
    moment : datetime.datetime
        The moment of the check, with the offset of its time zone: the end of a span still open,
        and the moment at which the status of a member is read.

    Examples
    --------
    >>> from datetime import timedelta, timezone
    >>> from horai.tracking.records.plan import Plan
    >>> moment = datetime(2026, 12, 31, 12, tzinfo=timezone(timedelta(hours=1)))
    >>> check_tracking(LoadedPlan(Plan(), {}), [], moment.date(), moment)
    []
    """
    index = NameIndex(loaded)
    starts = default_period_starts(plan_tasks(loaded.plan), day)
    context = CheckContext(loaded, index, starts, day, moment, TimeSpent(loaded, index, moment))
    return [*issues, *(issue for check in CHECKS for issue in check(context))]
