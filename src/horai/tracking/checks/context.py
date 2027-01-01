"""
The inputs shared by the checks of `tracking`, and the location of the issues that they report.

Every check reads one `CheckContext`: the loaded plan, the index of the named records, the input of
recurrence, the day and the moment, and the time spent computed from them. No check reads the
system clock, a file or the environment, so two runs on one context give the same issues.

An issue is located at the file that holds its record, read from the origins of the loaded plan,
and at the key of that record.

A field that names an excluded identifier draws the warning `reference/excluded` in every position,
a logical target, a party, a member or the target of a clock entry, since the loader excluded the
record that held the identifier, or every holder of a duplicate; `excluded` states that warning
once.
"""

from __future__ import annotations

from collections.abc import Iterator
from dataclasses import dataclass
from datetime import date, datetime

from anagraphe_read import Target

from ..issues import Issue, Severity
from ..formats import Family
from ..loader import LoadedPlan
from ..placement import plan_tasks, task_family
from ..records.events import Event
from ..recurrence import PeriodStarts
from ..resolution import NameIndex, Resolution, Status
from ..time_spent import TimeSpent


@dataclass(frozen=True)
class CheckContext:
    """The values that the checks of `tracking` read."""

    loaded: LoadedPlan
    """The loaded plan, with the origin of each record."""
    index: NameIndex
    """The index of the named records, which resolves every logical target."""
    starts: PeriodStarts
    """The input of recurrence, read by the status of the recurring tasks."""
    day: date
    """The day of the check."""
    moment: datetime
    """The moment of the check: the end of a span still open, and the moment at which the status of
    a member is read."""
    time: TimeSpent
    """The spans of the plan up to `moment`, each charged to its task, parent and output."""

    def issue(
        self,
        rule: str,
        message: str,
        family: Family,
        key: str,
        severity: Severity = Severity.ERROR,
    ) -> Issue:
        """Return an issue located at the file that holds the record `key` of `family`, and at
        that key; the path is empty when the plan records no origin for the record."""
        origin = self.loaded.origins.get((family, key))
        return Issue(rule, message, "" if origin is None else origin.path, key, severity)


def records_with_events(context: CheckContext) -> Iterator[tuple[Family, str, tuple[Event, ...]]]:
    """Yield the family, the key and the events of every record that holds a list `events`: the
    tasks, the work packages, the deliverables, the assets and the endeavor records."""
    plan = context.loaded.plan
    for task in plan_tasks(plan):
        yield task_family(plan, task.key), task.key, task.events
    for package in plan.work_packages.values():
        yield Family.WORK_PACKAGE, package.key, package.events
    for deliverable in plan.deliverables.values():
        yield Family.DELIVERABLE, deliverable.id, deliverable.events
    for asset in plan.assets.values():
        yield Family.ASSET, asset.id, asset.events
    for endeavor in plan.endeavors.values():
        yield Family.ENDEAVOR, endeavor.id, endeavor.events


def excluded(
    context: CheckContext,
    subject: tuple[Family, str],
    field: str,
    identifier: str,
    consequence: str,
) -> Issue:
    """Return the warning `reference/excluded` on a field that names an excluded identifier.

    The `subject` is the family and the key of the record whose `field` names the identifier, and
    the issue is located at that record.
    """
    family, key = subject
    message = (
        f"the {field} of the {family} {key} names the excluded identifier {identifier}, held by an "
        f"invalid record or by several records; {consequence}"
    )
    return context.issue("reference/excluded", message, family, key, Severity.WARNING)


def unresolved(
    context: CheckContext,
    resolution: Resolution,
    subject: tuple[Family, str],
    field: str,
    consequence: str,
) -> Issue | None:
    """Return the warning on a target that resolves to no record, or None for a target found.

    The `subject` is the family and the key of the record whose `field` names the target. A
    missing record draws `reference/unresolved`, an excluded key `reference/excluded`.
    """
    family, key = subject
    if resolution.status is Status.FOUND:
        return None
    target = written(resolution.target)
    if resolution.status is Status.EXCLUDED:
        return excluded(
            context, subject, f"{field} {target}", str(resolution.target.id), consequence
        )
    message = (
        f"the {field} {target} of the {family} {key} names no record in the repository "
        f"{resolution.repository}; {consequence}"
    )
    return context.issue("reference/unresolved", message, family, key, Severity.WARNING)


def written(target: Target) -> str:
    """Return a logical target as the records write it.

    Examples
    --------
    >>> written(Target(repository="repo1", id="kernel-survey"))
    '{repository: repo1, id: kernel-survey}'
    """
    return str(target)
