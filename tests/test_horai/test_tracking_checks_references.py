"""Tests of the checks of the references between the records of `tracking`: each rule fires on a
planted instance, with the severity of its rule, and stays silent on the nearest valid neighbour."""

from __future__ import annotations

from dataclasses import replace
from datetime import date

import pytest
from anagraphe_read import Target

from horai.tracking.checks import check_tracking
from horai.tracking.formats import Family
from horai.tracking.records.actors import Party, PartyRef
from horai.tracking.records.events import Event, EventName, Performer
from horai.tracking.records.outputs import AGENT, Asset, Deliverable, EndeavorRecord, Milestone
from horai.tracking.records.plan import Plan
from horai.tracking.records.work import (
    Coordination,
    Deadline,
    Dependency,
    OutputToCreate,
    Overhead,
    Request,
    Strictness,
    Task,
    Wait,
    WorkPackage,
)

from .tracking_checks_support import (
    DAY,
    E,
    MEMBERS,
    MOMENT,
    REPLY,
    W,
    Found,
    derived,
    dependencies_on,
    found,
    loaded_plan,
    messages,
)

ASSET = Asset(id="notebook", title="Notebook", type="tool")
ONE_SHOT = Deliverable(id="article", title="Article", type="article")
STANDING = Deliverable(id="library", title="Library", type="software", completes=False)


# --- Item 4: unresolved dependencies ------------------------------------------------------------


@pytest.mark.parametrize(
    ("plan", "excluded", "expected"),
    [
        (
            Plan(tasks={"t": Task(key="t", depends_on=dependencies_on("absent"))}),
            (),
            "reference/unresolved",
        ),
        (
            Plan(tasks={"t": Task(key="t", depends_on=dependencies_on("gone"))}),
            {"gone"},
            "reference/excluded",
        ),
        (
            Plan(
                tasks={"t": Task(key="t", depends_on=dependencies_on("reply"))},
                waits={"reply": REPLY},
            ),
            (),
            "",
        ),
    ],
    ids=["missing", "excluded", "found"],
)
def test_unresolved_dependency_of_a_task_is_a_warning(
    plan: Plan, excluded: tuple[str, ...], expected: str
) -> None:
    """A missing target draws `reference/unresolved`, an excluded key `reference/excluded`, both
    warnings; a target found draws nothing."""
    keys = frozenset((Family.TASK, key) for key in excluded)
    assert found(plan, keys) == ([(expected, "t", W)] if expected else [])


def test_unresolved_dependency_of_a_work_package_is_located_at_the_work_package() -> None:
    """An entry of a work package is reported on the work package."""
    package = WorkPackage(key="p", depends_on=dependencies_on("absent"), tasks={"t": Task(key="t")})
    assert found(Plan(work_packages={"p": package})) == [("reference/unresolved", "p", W)]


def test_dependency_resolves_from_the_repository_of_its_file() -> None:
    """A target that names another repository than that of the wait finds no record."""
    entry = Dependency(on=Target(repository="lab-notes", id="reply"))
    plan = Plan(tasks={"t": Task(key="t", depends_on=(entry,))}, waits={"reply": REPLY})
    assert found(plan) == [("reference/unresolved", "t", W)]


# --- Item 5: dependency cycles ------------------------------------------------------------------


def test_cycle_of_two_tasks_is_an_error_naming_its_records_in_order() -> None:
    """Two tasks that depend on each other form a cycle, an error on the first task."""
    plan = Plan(
        tasks={
            "a": Task(key="a", depends_on=dependencies_on("b")),
            "b": Task(key="b", depends_on=dependencies_on("a")),
        }
    )
    assert found(plan) == [("reference/cycle", "a", E)]
    assert messages(plan) == ["the dependencies form a cycle: task a -> task b -> task a"]


def test_chain_of_tasks_is_no_cycle() -> None:
    """A task that depends on another task draws nothing."""
    plan = Plan(tasks={"a": Task(key="a", depends_on=dependencies_on("b")), "b": Task(key="b")})
    assert found(plan) == []


def test_cycle_through_a_work_package() -> None:
    """A work package that depends on a loose task, which depends on the work package."""
    package = WorkPackage(key="p", depends_on=dependencies_on("t"))
    plan = Plan(
        work_packages={"p": package}, tasks={"t": Task(key="t", depends_on=dependencies_on("p"))}
    )
    assert found(plan) == [("reference/cycle", "t", E)]


def test_cycle_through_an_intermediate_output_reaches_its_producing_task() -> None:
    """An intermediate output adds an edge to the task that creates it."""
    creates = OutputToCreate(type="figure", name="Figure", id="figure")
    plan = Plan(
        tasks={
            "a": Task(key="a", creates=creates, depends_on=dependencies_on("b")),
            "b": Task(key="b", depends_on=dependencies_on("figure")),
        }
    )
    assert found(plan) == [("reference/cycle", "a", E)]
    assert messages(plan) == [
        "the dependencies form a cycle: task a -> task b -> intermediate-output figure -> task a"
    ]


def test_task_that_depends_on_itself_forms_a_cycle() -> None:
    """An entry that names its own task is a cycle of one record."""
    assert found(Plan(tasks={"a": Task(key="a", depends_on=dependencies_on("a"))})) == [
        ("reference/cycle", "a", E)
    ]


def test_task_does_not_inherit_the_entries_of_its_work_package_for_the_cycle() -> None:
    """The task `t` of `p` and the work package `p` itself depend on `q`, whose task depends on
    `t`: the explicit entries form no cycle."""
    plan = Plan(
        work_packages={
            "p": WorkPackage(key="p", depends_on=dependencies_on("q"), tasks={"t": Task(key="t")}),
            "q": WorkPackage(key="q", tasks={"u": Task(key="u", depends_on=dependencies_on("t"))}),
        }
    )
    assert found(plan) == []


# --- Item 6: parents ----------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("serves", "expected"),
    [
        (Target(id="absent"), [("reference/unresolved", "t", W)]),
        (Target(id="reply"), [("output/serves", "t", W)]),
        (Target(id="article"), []),
        (Overhead.OVERHEAD, []),
    ],
    ids=["missing", "wait", "deliverable", "overhead"],
)
def test_serves_of_a_loose_task(serves: Target | Overhead, expected: Found) -> None:
    """A missing `serves` draws `reference/unresolved`, a wait `output/serves`; a deliverable and
    the overhead draw nothing."""
    plan = Plan(
        tasks={"t": Task(key="t", serves=serves)},
        waits={"reply": REPLY},
        deliverables={"article": ONE_SHOT},
    )
    assert found(plan) == expected


def test_task_of_a_work_package_takes_the_parent_of_its_work_package() -> None:
    """The own `serves` of a task of a work package is not read."""
    task = Task(key="t", serves=Target(id="absent"))
    package = WorkPackage(key="p", serves=Target(id="article"), tasks={"t": task})
    plan = Plan(work_packages={"p": package}, deliverables={"article": ONE_SHOT})
    assert found(plan) == []


@pytest.mark.parametrize(
    ("served", "expected"),
    [
        (Target(id="absent"), [("reference/unresolved", "plan", W)]),
        (Target(id="notebook"), []),
        (Target(id="library"), []),
        (Target(id="article"), [("output/serves", "plan", W)]),
        (Target(id="reply"), [("output/serves", "plan", W)]),
    ],
    ids=["missing", "asset", "standing", "one-shot", "wait"],
)
def test_serves_of_an_endeavor_record(served: Target, expected: Found) -> None:
    """An unresolved `serves` of the endeavor and a `serves` that names no standing output are each
    reported once, on the endeavor record, and never on the work package that serves it."""
    endeavor = EndeavorRecord(id="plan", title="Plan", serves=served)
    package = WorkPackage(key="p", serves=Target(id="plan"), tasks={"t": Task(key="t")})
    plan = Plan(
        work_packages={"p": package},
        waits={"reply": REPLY},
        deliverables={"article": ONE_SHOT, "library": STANDING},
        assets={"notebook": ASSET},
        endeavors={"plan": endeavor},
    )
    assert found(plan) == expected


@pytest.mark.parametrize(
    ("served", "excluded", "expected"),
    [
        (Target(id="absent"), frozenset(), "reference/unresolved"),
        (Target(id="gone"), frozenset({(Family.ASSET, "gone")}), "reference/excluded"),
        (Target(id="notebook"), frozenset(), ""),
    ],
    ids=["missing", "excluded", "resolved"],
)
def test_serves_of_an_endeavor_record_is_checked_without_any_task(
    served: Target, excluded: frozenset[tuple[Family, str]], expected: str
) -> None:
    """An endeavor record that no task and no work package names is still checked, at the record,
    and the message states that the work that serves it has no target output."""
    plan = Plan(
        assets={"notebook": ASSET},
        endeavors={"plan": EndeavorRecord(id="plan", title="Plan", serves=served)},
    )
    issues = check_tracking(loaded_plan(plan, excluded), [], DAY, MOMENT)
    assert [(issue.rule, issue.record, issue.path) for issue in issues] == (
        [(expected, "plan", "plan/endeavors/plan.yml")] if expected else []
    )
    assert all(
        "the tasks and the work packages that serve the endeavor record have no target output"
        in issue.message
        for issue in issues
    )


def test_loose_task_of_an_unresolved_endeavor_draws_no_warning_of_its_own() -> None:
    """The mark of the target output of a loose task that serves an unresolved endeavor draws no
    warning on the task; the endeavor record alone is reported."""
    plan = Plan(
        tasks={"t": Task(key="t", serves=Target(id="plan"))},
        endeavors={"plan": EndeavorRecord(id="plan", title="Plan", serves=Target(id="absent"))},
    )
    assert found(plan) == [("reference/unresolved", "plan", W)]


# --- Item 11: derived deliverables --------------------------------------------------------------


@pytest.mark.parametrize(
    ("deliverables", "expected"),
    [
        (derived(talk="absent"), [("reference/unresolved", "talk", W)]),
        (derived(talk="notebook"), [("reference/family", "talk", E)]),
        (derived(talk="paper", paper="talk"), [("reference/cycle", "talk", E)]),
        (derived(talk="talk"), [("reference/cycle", "talk", E)]),
        (derived(video="talk", talk="paper", paper=""), []),
    ],
    ids=["missing", "asset", "cycle", "itself", "chain"],
)
def test_source_of_a_derived_deliverable(
    deliverables: dict[str, Deliverable], expected: Found
) -> None:
    """A missing source warns; a source of another family and a cycle are errors; a chain is
    admitted."""
    assert found(Plan(deliverables=deliverables, assets={"notebook": ASSET})) == expected


def test_cycle_of_sources_is_reported_once_from_its_first_deliverable() -> None:
    """A deliverable that leads into a cycle is not a member of it, and the cycle is reported
    once."""
    plan = Plan(deliverables=derived(video="talk", talk="paper", paper="talk"))
    assert found(plan) == [("reference/cycle", "talk", E)]
    assert messages(plan) == [
        "the deliverables derive from one another in a cycle: talk -> paper -> talk"
    ]


# --- Item 12: parties ---------------------------------------------------------------------------


PARTIES = {"consortium": Party(key="consortium", name="Consortium")}


def _naming(party: PartyRef) -> list[tuple[Plan, str]]:
    """Return one plan per field naming a party, and its record; the last three take a key alone."""
    deadline = Deadline(due_by=date(2027, 1, 15), strictness=Strictness.HARD, party=party)
    milestone = Milestone(
        id="m", acceptance_criteria=("Done",), reached_by=AGENT, deadline=deadline
    )
    request = Coordination(request=Request(party=party))
    plans = [
        (Plan(work_packages={"p": WorkPackage(key="p", supplied_by=party)}), "p"),
        (Plan(tasks={"t": Task(key="t", coordination=request)}), "t"),
        (Plan(tasks={"t": Task(key="t", deadline=deadline)}), "t"),
        (Plan(waits={"w": Wait(key="w", expects="A reply", party=party)}), "w"),
        (
            Plan(
                deliverables={
                    "d": Deliverable(id="d", title="D", type="t", milestones=(milestone,))
                }
            ),
            "d",
        ),
    ]
    if party.key is not None:
        delegated = Event(event=EventName.DELEGATED, to=Performer(party=party.key))
        accountable = Deliverable(id="d", title="D", type="t", accountable_to=party.key)
        plans.append((Plan(tasks={"t": Task(key="t", events=(delegated,))}), "t"))
        plans.append((Plan(deliverables={"d": accountable}), "d"))
        reached = Milestone(id="r", acceptance_criteria=("Accepted",), reached_by=party.key)
        reaching = Deliverable(id="d", title="D", type="t", milestones=(reached,))
        plans.append((Plan(deliverables={"d": reaching}), "d"))
    return [(replace(plan, parties=PARTIES), record) for plan, record in plans]


@pytest.mark.parametrize("case", range(8))
def test_undeclared_party_is_an_error(case: int) -> None:
    """Each field that names a party by an undeclared key draws `reference/party`."""
    plan, record = _naming(PartyRef(key="absent"))[case]
    assert found(plan) == [("reference/party", record, E)]


@pytest.mark.parametrize("case", range(8))
def test_declared_party_is_accepted(case: int) -> None:
    """Each field that names a declared party draws nothing."""
    plan, _ = _naming(PartyRef(key="consortium"))[case]
    assert found(plan) == []


@pytest.mark.parametrize("case", range(5))
def test_occasional_party_is_exempt(case: int) -> None:
    """A party written `{name: ...}` is not looked up."""
    plan, _ = _naming(PartyRef(name="Grant agency"))[case]
    assert found(plan) == []


PARTY_FIELDS = (
    "supplied_by",
    "party of the request",
    "party of the deadline",
    "party",
    "deadline of the milestone m",
    "to of the event delegated",
    "accountable_to",
    "reached_by of the milestone r",
)
"""The field of each plan of `_naming`, as the messages write it."""


@pytest.mark.parametrize("case", range(8))
def test_party_whose_entry_is_excluded_is_a_warning(case: int) -> None:
    """Each field that names a party whose entry the loader excluded draws `reference/excluded`,
    a warning whose message names the field and the record."""
    plan, record = _naming(PartyRef(key="gone"))[case]
    issues = check_tracking(loaded_plan(plan, frozenset({(Family.PARTY, "gone")})), [], DAY, MOMENT)
    assert [(i.rule, i.record, i.severity) for i in issues] == [("reference/excluded", record, W)]
    assert issues[0].message.startswith(f"the {PARTY_FIELDS[case]} of the ")
    assert f" {record} names the excluded identifier gone, " in issues[0].message


# --- Item 13: members ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("event", "expected"),
    [
        (Event(event=EventName.CREATED, by="ghost"), [("reference/member", "t", E)]),
        (
            Event(event=EventName.DELEGATED, to=Performer(member="ghost")),
            [("reference/member", "t", E)],
        ),
        (Event(event=EventName.CREATED, by="coder"), []),
        (Event(event=EventName.CREATED, by="user"), []),
        (Event(event=EventName.DELEGATED, to=Performer(member="coder")), []),
        (Event(event=EventName.DELEGATED, to=Performer()), []),
    ],
    ids=["by-ghost", "to-ghost", "by-member", "by-user", "to-member", "to-user"],
)
def test_member_named_by_an_event(event: Event, expected: Found) -> None:
    """`by` and `to: {member}` name `user` or a declared member."""
    plan = Plan(tasks={"t": Task(key="t", events=(event,))}, members=MEMBERS)
    assert found(plan) == expected


@pytest.mark.parametrize(
    "event",
    [
        Event(event=EventName.CREATED, by="gone"),
        Event(event=EventName.DELEGATED, to=Performer(member="gone")),
    ],
    ids=["by", "to"],
)
def test_member_whose_entry_is_excluded_is_a_warning(event: Event) -> None:
    """A `by` or a `to` that names a member whose entry the loader excluded draws
    `reference/excluded`, a warning whose message names the field and the record."""
    plan = Plan(tasks={"t": Task(key="t", events=(event,))}, members=MEMBERS)
    issues = check_tracking(
        loaded_plan(plan, frozenset({(Family.MEMBER, "gone")})), [], DAY, MOMENT
    )
    assert [(i.rule, i.record, i.severity) for i in issues] == [("reference/excluded", "t", W)]
    field = "by" if event.by else "to"
    assert issues[0].message.startswith(
        f"the {field} of the event {event.event} of the task t names the excluded identifier gone"
    )


def test_member_named_on_a_record_of_output() -> None:
    """The events of a record of output are checked as those of a task."""
    asset = Asset(
        id="notebook",
        title="Notebook",
        type="tool",
        events=(Event(event=EventName.CREATED, by="ghost"),),
    )
    assert found(Plan(assets={"notebook": asset})) == [("reference/member", "notebook", E)]


# --- Item 14: milestone of a work package -------------------------------------------------------


ROADMAP = (Milestone(id="draft", acceptance_criteria=("Drafted",), reached_by=AGENT),)


@pytest.mark.parametrize(
    ("serves", "milestone", "expected"),
    [
        (Target(id="plan"), "draft", []),
        (Target(id="plan"), "accepted", [("reference/milestone", "p", E)]),
        (None, "draft", [("reference/milestone", "p", E)]),
        (Overhead.OVERHEAD, "draft", [("reference/milestone", "p", E)]),
        (Target(id="notebook"), "draft", [("reference/milestone", "p", E)]),
        (Target(id="article"), "draft", [("reference/milestone", "p", E)]),
        (Target(id="absent"), "draft", [("reference/unresolved", "p", W)]),
    ],
    ids=["held", "absent-id", "no-serves", "overhead", "asset", "no-roadmap", "unresolved"],
)
def test_milestone_of_a_work_package(
    serves: Target | Overhead | None, milestone: str, expected: Found
) -> None:
    """The milestone is a key of the roadmap of the record served; an unresolved `serves` is
    reported once, as unresolved."""
    endeavor = EndeavorRecord(
        id="plan", title="Plan", serves=Target(id="notebook"), milestones=ROADMAP
    )
    package = WorkPackage(key="p", serves=serves, milestone=milestone)
    plan = Plan(
        work_packages={"p": package},
        deliverables={"article": ONE_SHOT},
        assets={"notebook": ASSET},
        endeavors={"plan": endeavor},
    )
    assert found(plan) == expected
