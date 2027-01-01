"""Plans, records and helpers shared by the tests of the checks of `tracking`: a plan loaded
with an origin for each record, and the findings of the checks on it."""

from __future__ import annotations

from datetime import date, datetime, timedelta, timezone

from anagraphe_read import Target

from horai.tracking.checks import check_tracking
from horai.tracking.issues import Severity
from horai.tracking.formats import Family
from horai.tracking.loader import LoadedPlan, Origin
from horai.tracking.placement import plan_tasks, task_family
from horai.tracking.records.actors import Member
from horai.tracking.records.clock import ClockEntry, ClockEvent, ClockLog
from horai.tracking.records.outputs import Deliverable
from horai.tracking.records.plan import Plan
from horai.tracking.records.work import Dependency, Wait

PARIS = timezone(timedelta(hours=1))
DAY = date(2026, 12, 31)
MOMENT = datetime(2026, 12, 31, 12, tzinfo=PARIS)
STORE = "plan/TODO.yml"
W, E = Severity.WARNING, Severity.ERROR

Found = list[tuple[str, str, Severity]]


def loaded_plan(plan: Plan, excluded: frozenset[tuple[Family, str]] = frozenset()) -> LoadedPlan:
    """Return the plan with an origin in the repository `vault` for each record, at the place of
    its format in the file layout."""
    origins: dict[tuple[Family, str], Origin] = {}
    for key, package in plan.work_packages.items():
        origins[(Family.WORK_PACKAGE, key)] = Origin(STORE, "vault")
        for name in package.tasks:
            origins[(Family.TASK, name)] = Origin(STORE, "vault")
    origins.update({(Family.TASK, key): Origin(STORE, "vault") for key in plan.tasks})
    origins.update({(Family.WAIT, key): Origin(STORE, "vault") for key in plan.waits})
    archive = Origin("capture/archive.yml", "vault")
    origins.update({(Family.ARCHIVED_TASK, key): archive for key in plan.archive})
    for family, folder, records in (
        (Family.DELIVERABLE, "deliverables", plan.deliverables),
        (Family.ASSET, "assets", plan.assets),
        (Family.ENDEAVOR, "endeavors", plan.endeavors),
    ):
        origins.update({(family, k): Origin(f"plan/{folder}/{k}.yml", "vault") for k in records})
    parties = Origin("settings/parties.yml", "vault")
    origins.update({(Family.PARTY, key): parties for key in plan.parties})
    origins.update(
        {(Family.MEMBER, key): Origin("settings/team.yml", "vault") for key in plan.members}
    )
    for log in plan.clock_logs:
        origins[(Family.CLOCK_LOG, log.month)] = Origin(f"log/clock/{log.month}.yml", "vault")
    for task in plan_tasks(plan):
        if task.creates is not None and task.creates.id is not None:
            origin = origins[(task_family(plan, task.key), task.key)]
            origins[(Family.INTERMEDIATE_OUTPUT, task.creates.id)] = origin
    return LoadedPlan(plan, origins, excluded)


def found(plan: Plan, excluded: frozenset[tuple[Family, str]] = frozenset()) -> Found:
    """Return the rule, the record and the severity of each issue of the checks on the plan."""
    issues = check_tracking(loaded_plan(plan, excluded), [], DAY, MOMENT)
    return [(issue.rule, issue.record, issue.severity) for issue in issues]


def messages(plan: Plan) -> list[str]:
    """Return the message of each issue of the checks on the plan."""
    return [issue.message for issue in check_tracking(loaded_plan(plan), [], DAY, MOMENT)]


def dependencies_on(*keys: str) -> tuple[Dependency, ...]:
    """Return one entry of `depends_on` per key, each a target in the repository of its file."""
    return tuple(Dependency(on=Target(id=key)) for key in keys)


def derived(**sources: str) -> dict[str, Deliverable]:
    """Return one talk per key, derived from the deliverable that its value names, or from none
    when the value is empty."""
    return {
        key: Deliverable(
            id=key, title=key, type="talk", derived_from=Target(id=source) if source else None
        )
        for key, source in sources.items()
    }


def clocked(*entries: tuple[str, ClockEvent, str | None]) -> tuple[ClockLog, ...]:
    """Return the clock log of December 2026 that holds the entries, each a moment, an event
    and the key of its target."""
    return (
        ClockLog(
            month="2026-12",
            entries=tuple(
                ClockEntry(
                    at=datetime.fromisoformat(at),
                    event=event,
                    task=None if task is None else Target(id=task),
                )
                for at, event, task in entries
            ),
        ),
    )


REPLY = Wait(key="reply", expects="A reply")

MEMBERS = {
    "coder": Member(key="coder", name="Coder", joined_at=datetime(2026, 12, 1, tzinfo=PARIS))
}
