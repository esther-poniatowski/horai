"""Tests of the checks of `tracking` as a whole: the warning on an excluded identifier in every
position, the location of an issue, and the order of the issues."""

from __future__ import annotations

from datetime import date

import pytest
from anagraphe_read import Target

from horai.tracking.checks import check_tracking
from horai.tracking.formats import Family
from horai.tracking.records.actors import PartyRef
from horai.tracking.records.clock import ClockEvent
from horai.tracking.records.events import Event, EventName
from horai.tracking.records.outputs import EndeavorRecord
from horai.tracking.records.plan import Plan
from horai.tracking.records.work import Coordination, Request, Task, WorkPackage

from .tracking_checks_support import (
    DAY,
    MOMENT,
    W,
    clocked,
    derived,
    dependencies_on,
    found,
    loaded_plan,
)

# --- Excluded identifiers -------------------------------------------------------------------------


GONE = Target(id="gone")
EXCLUDED_TASK = frozenset({(Family.TASK, "gone")})
SENT_TO_GONE = Request(sent_on=date(2026, 12, 10), wait=GONE)
"""A request sent on 2026-12-10 whose wait names the identifier `gone`."""

EXCLUDING: dict[str, tuple[Plan, frozenset[tuple[Family, str]], str, str]] = {
    "depends_on of a task": (
        Plan(tasks={"t": Task(key="t", depends_on=dependencies_on("gone"))}),
        EXCLUDED_TASK,
        "t",
        "entry of depends_on {id: gone} of the task t",
    ),
    "depends_on of a work package": (
        Plan(work_packages={"p": WorkPackage(key="p", depends_on=dependencies_on("gone"))}),
        EXCLUDED_TASK,
        "p",
        "entry of depends_on {id: gone} of the work-package p",
    ),
    "derived_from": (
        Plan(deliverables=derived(talk="gone")),
        EXCLUDED_TASK,
        "talk",
        "derived_from {id: gone} of the deliverable talk",
    ),
    "serves of a task": (
        Plan(tasks={"t": Task(key="t", serves=GONE)}),
        EXCLUDED_TASK,
        "t",
        "serves {id: gone} of the task t",
    ),
    "serves of a work package": (
        Plan(work_packages={"p": WorkPackage(key="p", serves=GONE)}),
        EXCLUDED_TASK,
        "p",
        "serves {id: gone} of the work-package p",
    ),
    "serves of an endeavor record": (
        Plan(endeavors={"e": EndeavorRecord(id="e", title="E", serves=GONE)}),
        EXCLUDED_TASK,
        "e",
        "serves {id: gone} of the endeavor e",
    ),
    "wait of a request": (
        Plan(tasks={"t": Task(key="t", coordination=Coordination(request=SENT_TO_GONE))}),
        EXCLUDED_TASK,
        "t",
        "wait of the request {id: gone} of the task t",
    ),
    "party": (
        Plan(work_packages={"p": WorkPackage(key="p", supplied_by=PartyRef(key="gone"))}),
        frozenset({(Family.PARTY, "gone")}),
        "p",
        "supplied_by of the work-package p",
    ),
    "member": (
        Plan(tasks={"t": Task(key="t", events=(Event(event=EventName.CREATED, by="gone"),))}),
        frozenset({(Family.MEMBER, "gone")}),
        "t",
        "by of the event created of the task t",
    ),
    "target of a clock entry": (
        Plan(
            clock_logs=clocked(
                ("2026-12-29T10:00+01:00", ClockEvent.START, "gone"),
                ("2026-12-29T11:30+01:00", ClockEvent.STOP, None),
            )
        ),
        EXCLUDED_TASK,
        "2026-12",
        "target {id: gone} of the start of 2026-12-29T10:00:00+01:00 of the clock-log 2026-12",
    ),
}
"""For each position of a reference, a plan whose field there names the excluded identifier
`gone`, the excluded key, the record that holds the field, and the field as the message writes
it."""


@pytest.mark.parametrize("position", EXCLUDING)
def test_excluded_identifier_draws_one_rule_in_every_position(position: str) -> None:
    """A field that names an excluded identifier draws the warning `reference/excluded`, located at
    the record that holds the field, whose message names the field and that record."""
    plan, excluded, record, field = EXCLUDING[position]
    issues = check_tracking(loaded_plan(plan, excluded), [], DAY, MOMENT)
    assert [(i.rule, i.record, i.severity) for i in issues] == [("reference/excluded", record, W)]
    assert issues[0].message.startswith(f"the {field} names the excluded identifier gone, ")


def test_excluded_target_of_a_clock_entry_names_its_time() -> None:
    """The time spent counts the span of the entry, so the message names its time."""
    plan, excluded, _, _ = EXCLUDING["target of a clock entry"]
    issues = check_tracking(loaded_plan(plan, excluded), [], DAY, MOMENT)
    assert issues[0].message.endswith(
        "the entry names no task and no work package; its 1:30:00 are unresolved time"
    )


# --- Location and composition -------------------------------------------------------------------


def test_issue_is_located_at_the_file_and_the_key_of_its_record() -> None:
    """An issue names the file of its record and its key."""
    plan = Plan(archive={"old": Task(key="old", depends_on=dependencies_on("absent"))})
    issues = check_tracking(loaded_plan(plan), [], DAY, MOMENT)
    assert [(issue.path, issue.record) for issue in issues] == [("capture/archive.yml", "old")]


def test_issues_follow_the_order_of_the_items() -> None:
    """A dependency, a party and a stop: the issues come in the order of the list of checks."""
    request = Request(party=PartyRef(key="absent"))
    plan = Plan(
        tasks={
            "t": Task(
                key="t",
                depends_on=dependencies_on("gone"),
                coordination=Coordination(request=request),
            )
        },
        clock_logs=clocked(("2026-12-29T10:00+01:00", ClockEvent.STOP, None)),
    )
    assert [rule for rule, _, _ in found(plan)] == [
        "reference/unresolved",
        "reference/party",
        "clock/stop",
    ]
