"""Tests of the checks of `tracking`: each rule fires on a planted instance, with the severity of
its rule, and stays silent on the nearest valid neighbour."""

from __future__ import annotations

from dataclasses import replace
from datetime import date, datetime, timedelta, timezone

import pytest
from anagraphe_read import Target

from horai.issues import Severity
from horai.tracking.checks import check_tracking
from horai.tracking.loader import Family, LoadedPlan, Origin
from horai.tracking.placement import plan_tasks, task_family
from horai.tracking.records.actors import Member, Party, PartyRef
from horai.tracking.records.clock import ClockEntry, ClockEvent, ClockLog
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
    Review,
    Strictness,
    Task,
    Wait,
    WorkPackage,
)

PARIS = timezone(timedelta(hours=1))
DAY = date(2026, 12, 31)
MOMENT = datetime(2026, 12, 31, 12, tzinfo=PARIS)
STORE = "plan/TODO.yml"
W, E = Severity.WARNING, Severity.ERROR

Found = list[tuple[str, str, Severity]]


def _loaded(plan: Plan, excluded: frozenset[tuple[Family, str]] = frozenset()) -> LoadedPlan:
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


def _found(plan: Plan, excluded: frozenset[tuple[Family, str]] = frozenset()) -> Found:
    """Return the rule, the record and the severity of each issue of the checks on the plan."""
    issues = check_tracking(_loaded(plan, excluded), [], DAY, MOMENT)
    return [(issue.rule, issue.record, issue.severity) for issue in issues]


def _messages(plan: Plan) -> list[str]:
    return [issue.message for issue in check_tracking(_loaded(plan), [], DAY, MOMENT)]


def _on(*keys: str) -> tuple[Dependency, ...]:
    return tuple(Dependency(on=Target(id=key)) for key in keys)


def _events(*names: tuple[EventName, date | None]) -> tuple[Event, ...]:
    return tuple(Event(event=name, on=on) for name, on in names)


def _done(on: date = date(2026, 12, 20)) -> tuple[Event, ...]:
    return _events((EventName.COMPLETED, on))


REPLY = Wait(key="reply", expects="A reply")
ASSET = Asset(id="notebook", title="Notebook", type="tool")
ONE_SHOT = Deliverable(id="article", title="Article", type="article")
STANDING = Deliverable(id="library", title="Library", type="software", completes=False)


# --- Item 4: unresolved dependencies ------------------------------------------------------------


@pytest.mark.parametrize(
    ("plan", "excluded", "expected"),
    [
        (Plan(tasks={"t": Task(key="t", depends_on=_on("absent"))}), (), "reference/unresolved"),
        (Plan(tasks={"t": Task(key="t", depends_on=_on("gone"))}), {"gone"}, "reference/excluded"),
        (Plan(tasks={"t": Task(key="t", depends_on=_on("reply"))}, waits={"reply": REPLY}), (), ""),
    ],
    ids=["missing", "excluded", "found"],
)
def test_unresolved_dependency_of_a_task_is_a_warning(
    plan: Plan, excluded: tuple[str, ...], expected: str
) -> None:
    """A missing target draws `reference/unresolved`, an excluded key `reference/excluded`, both
    warnings; a target found draws nothing."""
    keys = frozenset((Family.TASK, key) for key in excluded)
    assert _found(plan, keys) == ([(expected, "t", W)] if expected else [])


def test_unresolved_dependency_of_a_work_package_is_located_at_the_work_package() -> None:
    """An entry of a work package is reported on the work package."""
    package = WorkPackage(key="p", depends_on=_on("absent"), tasks={"t": Task(key="t")})
    assert _found(Plan(work_packages={"p": package})) == [("reference/unresolved", "p", W)]


def test_dependency_resolves_from_the_repository_of_its_file() -> None:
    """A target that names another repository than that of the wait finds no record."""
    entry = Dependency(on=Target(repository="lab-notes", id="reply"))
    plan = Plan(tasks={"t": Task(key="t", depends_on=(entry,))}, waits={"reply": REPLY})
    assert _found(plan) == [("reference/unresolved", "t", W)]


# --- Item 5: dependency cycles ------------------------------------------------------------------


def test_cycle_of_two_tasks_is_an_error_naming_its_records_in_order() -> None:
    """Two tasks that depend on each other form a cycle, an error on the first task."""
    plan = Plan(
        tasks={"a": Task(key="a", depends_on=_on("b")), "b": Task(key="b", depends_on=_on("a"))}
    )
    assert _found(plan) == [("reference/cycle", "a", E)]
    assert _messages(plan) == ["the dependencies form a cycle: task a -> task b -> task a"]


def test_chain_of_tasks_is_no_cycle() -> None:
    """A task that depends on another task draws nothing."""
    plan = Plan(tasks={"a": Task(key="a", depends_on=_on("b")), "b": Task(key="b")})
    assert _found(plan) == []


def test_cycle_through_a_work_package() -> None:
    """A work package that depends on a loose task, which depends on the work package."""
    package = WorkPackage(key="p", depends_on=_on("t"))
    plan = Plan(work_packages={"p": package}, tasks={"t": Task(key="t", depends_on=_on("p"))})
    assert _found(plan) == [("reference/cycle", "t", E)]


def test_cycle_through_an_intermediate_output_reaches_its_producing_task() -> None:
    """An intermediate output adds an edge to the task that creates it."""
    creates = OutputToCreate(type="figure", name="Figure", id="figure")
    plan = Plan(
        tasks={
            "a": Task(key="a", creates=creates, depends_on=_on("b")),
            "b": Task(key="b", depends_on=_on("figure")),
        }
    )
    assert _found(plan) == [("reference/cycle", "a", E)]
    assert _messages(plan) == [
        "the dependencies form a cycle: task a -> task b -> intermediate-output figure -> task a"
    ]


def test_task_that_depends_on_itself_forms_a_cycle() -> None:
    """An entry that names its own task is a cycle of one record."""
    assert _found(Plan(tasks={"a": Task(key="a", depends_on=_on("a"))})) == [
        ("reference/cycle", "a", E)
    ]


def test_task_does_not_inherit_the_entries_of_its_work_package_for_the_cycle() -> None:
    """The task `t` of `p` and the work package `p` itself depend on `q`, whose task depends on
    `t`: the explicit entries form no cycle."""
    plan = Plan(
        work_packages={
            "p": WorkPackage(key="p", depends_on=_on("q"), tasks={"t": Task(key="t")}),
            "q": WorkPackage(key="q", tasks={"u": Task(key="u", depends_on=_on("t"))}),
        }
    )
    assert _found(plan) == []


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
    assert _found(plan) == expected


def test_task_of_a_work_package_takes_the_parent_of_its_work_package() -> None:
    """The own `serves` of a task of a work package is not read."""
    task = Task(key="t", serves=Target(id="absent"))
    package = WorkPackage(key="p", serves=Target(id="article"), tasks={"t": task})
    plan = Plan(work_packages={"p": package}, deliverables={"article": ONE_SHOT})
    assert _found(plan) == []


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
    assert _found(plan) == expected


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
    issues = check_tracking(_loaded(plan, excluded), [], DAY, MOMENT)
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
    assert _found(plan) == [("reference/unresolved", "plan", W)]


# --- Item 7: status marks -----------------------------------------------------------------------


@pytest.mark.parametrize(
    ("rule", "events", "expected"),
    [
        ("round", _done(), [("status/unresolved-rule", "t", W)]),
        ("round", (), [("status/unresolved-rule", "t", W)]),
        ("round", _events((EventName.DROPPED, date(2026, 12, 20))), []),
        ("week", _done(), []),
        ("P2W", _done(), []),
        ("week", (Event(event=EventName.COMPLETED),), [("status/undated-completion", "t", W)]),
    ],
    ids=["unresolved", "never-completed", "dropped", "week", "period", "undated"],
)
def test_rule_of_recurrence(rule: str, events: tuple[Event, ...], expected: Found) -> None:
    """An unresolved rule and an undated completion draw their warnings, unless the task is
    dropped."""
    assert _found(Plan(tasks={"t": Task(key="t", recurs=rule, events=events)})) == expected


# --- Item 8: completion allowed and not recorded ------------------------------------------------


@pytest.mark.parametrize(
    ("tasks", "criteria", "events", "expected"),
    [
        (
            {"a": _done(), "b": _events((EventName.DROPPED, DAY))},
            (),
            (),
            [("status/completion-due", "p", W)],
        ),
        ({"a": _done(), "b": ()}, (), (), []),
        ({"a": _done()}, ("Published",), (), []),
        ({"a": _done()}, (), _done(), []),
        ({}, (), (), []),
    ],
    ids=["closed", "open-task", "criteria", "completed", "no-task"],
)
def test_work_package_whose_tasks_are_closed(
    tasks: dict[str, tuple[Event, ...]],
    criteria: tuple[str, ...],
    events: tuple[Event, ...],
    expected: Found,
) -> None:
    """A work package without criteria whose tasks are all closed awaits its event `completed`."""
    package = WorkPackage(
        key="p",
        acceptance_criteria=criteria,
        events=events,
        tasks={key: Task(key=key, events=evs) for key, evs in tasks.items()},
    )
    assert _found(Plan(work_packages={"p": package})) == expected


def _reviewed(accepted_on: date | None, events: tuple[Event, ...] = ()) -> Task:
    review = Review(test="The tests pass", accepted_on=accepted_on)
    coordination = Coordination(request=Request(review=review))
    return Task(key="t", coordination=coordination, events=events)


@pytest.mark.parametrize(
    ("task", "expected"),
    [
        (_reviewed(date(2026, 12, 30)), [("status/completion-due", "t", W)]),
        (_reviewed(DAY), [("status/completion-due", "t", W)]),
        (_reviewed(date(2027, 1, 2)), []),
        (_reviewed(date(2026, 12, 30), _done(DAY)), []),
    ],
    ids=["accepted", "accepted-on-the-day", "accepted-later", "completed"],
)
def test_task_whose_review_accepted_its_output(task: Task, expected: Found) -> None:
    """A review accepted up to the day awaits the event `completed` of its task."""
    assert _found(Plan(tasks={"t": task})) == expected


# --- Item 9: dates of a request -----------------------------------------------------------------


def _request_plan(
    sent_on: date | None, received_on: date | None, accepted_on: date | None, completed: bool
) -> Plan:
    request = Request(
        sent_on=sent_on,
        wait=Target(id="reply"),
        review=Review(test="The tests pass", accepted_on=accepted_on),
    )
    task = Task(
        key="t", coordination=Coordination(request=request), events=_done(DAY) if completed else ()
    )
    wait = Wait(key="reply", expects="A reply", received_on=received_on)
    return Plan(tasks={"t": task}, waits={"reply": wait})


@pytest.mark.parametrize(
    ("dates", "expected"),
    [
        ((date(2026, 12, 10), date(2026, 12, 5), date(2026, 12, 20)), [("request/dates", "t", E)]),
        ((date(2026, 12, 10), date(2026, 12, 12), date(2026, 12, 11)), [("request/dates", "t", E)]),
        ((date(2026, 12, 10), None, date(2026, 12, 20)), [("request/dates", "t", E)]),
        ((date(2026, 12, 10), date(2026, 12, 12), date(2026, 12, 20)), []),
        ((date(2026, 12, 10), date(2026, 12, 10), date(2026, 12, 10)), []),
    ],
    ids=[
        "received-before-sent",
        "accepted-before-received",
        "accepted-unreceived",
        "ordered",
        "one-day",
    ],
)
def test_dates_of_a_request_follow_its_exchange(
    dates: tuple[date, date | None, date], expected: Found
) -> None:
    """Each break of the order sent, received, accepted is an error; equal days are admitted."""
    assert _found(_request_plan(*dates, completed=True)) == expected


@pytest.mark.parametrize(
    ("accepted_on", "expected"),
    [(None, [("request/review", "t", W)]), (date(2026, 12, 20), [])],
    ids=["unaccepted", "accepted"],
)
def test_completed_task_whose_review_accepted_no_output(
    accepted_on: date | None, expected: Found
) -> None:
    """A completed task whose review states a test and no `accepted_on` draws a warning."""
    plan = _request_plan(date(2026, 12, 10), date(2026, 12, 12), accepted_on, completed=True)
    assert _found(plan) == expected


# --- Item 10: wait of a request -----------------------------------------------------------------


@pytest.mark.parametrize(
    ("wait", "expected"),
    [
        (None, [("request/wait", "t", W)]),
        (Target(id="absent"), [("request/wait", "t", W)]),
        (Target(id="other"), [("request/wait", "t", W)]),
        (Target(id="reply"), []),
    ],
    ids=["no-wait", "missing", "a-task", "wait"],
)
def test_sent_request_whose_wait_cannot_be_read(wait: Target | None, expected: Found) -> None:
    """A sent request without a readable wait draws `request/wait`."""
    request = Request(sent_on=date(2026, 12, 10), wait=wait)
    plan = Plan(
        tasks={
            "t": Task(key="t", coordination=Coordination(request=request)),
            "other": Task(key="other"),
        },
        waits={"reply": REPLY},
    )
    assert _found(plan) == expected


# --- Item 11: derived deliverables --------------------------------------------------------------


def _derived(**sources: str) -> dict[str, Deliverable]:
    return {
        key: Deliverable(
            id=key, title=key, type="talk", derived_from=Target(id=source) if source else None
        )
        for key, source in sources.items()
    }


@pytest.mark.parametrize(
    ("deliverables", "expected"),
    [
        (_derived(talk="absent"), [("reference/unresolved", "talk", W)]),
        (_derived(talk="notebook"), [("reference/family", "talk", E)]),
        (_derived(talk="paper", paper="talk"), [("reference/cycle", "talk", E)]),
        (_derived(talk="talk"), [("reference/cycle", "talk", E)]),
        (_derived(video="talk", talk="paper", paper=""), []),
    ],
    ids=["missing", "asset", "cycle", "itself", "chain"],
)
def test_source_of_a_derived_deliverable(
    deliverables: dict[str, Deliverable], expected: Found
) -> None:
    """A missing source warns; a source of another family and a cycle are errors; a chain is
    admitted."""
    assert _found(Plan(deliverables=deliverables, assets={"notebook": ASSET})) == expected


def test_cycle_of_sources_is_reported_once_from_its_first_deliverable() -> None:
    """A deliverable that leads into a cycle is not a member of it, and the cycle is reported
    once."""
    plan = Plan(deliverables=_derived(video="talk", talk="paper", paper="talk"))
    assert _found(plan) == [("reference/cycle", "talk", E)]
    assert _messages(plan) == [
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
    assert _found(plan) == [("reference/party", record, E)]


@pytest.mark.parametrize("case", range(8))
def test_declared_party_is_accepted(case: int) -> None:
    """Each field that names a declared party draws nothing."""
    plan, _ = _naming(PartyRef(key="consortium"))[case]
    assert _found(plan) == []


@pytest.mark.parametrize("case", range(5))
def test_occasional_party_is_exempt(case: int) -> None:
    """A party written `{name: ...}` is not looked up."""
    plan, _ = _naming(PartyRef(name="Grant agency"))[case]
    assert _found(plan) == []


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
    issues = check_tracking(_loaded(plan, frozenset({(Family.PARTY, "gone")})), [], DAY, MOMENT)
    assert [(i.rule, i.record, i.severity) for i in issues] == [("reference/excluded", record, W)]
    assert issues[0].message.startswith(f"the {PARTY_FIELDS[case]} of the ")
    assert f" {record} names the excluded identifier gone, " in issues[0].message


# --- Item 13: members ---------------------------------------------------------------------------


MEMBERS = {
    "coder": Member(key="coder", name="Coder", joined_at=datetime(2026, 12, 1, tzinfo=PARIS))
}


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
    assert _found(plan) == expected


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
    issues = check_tracking(_loaded(plan, frozenset({(Family.MEMBER, "gone")})), [], DAY, MOMENT)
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
    assert _found(Plan(assets={"notebook": asset})) == [("reference/member", "notebook", E)]


# --- Member who has left -------------------------------------------------------------------------


LEFT = Member(
    key="reviewer",
    name="Reviewer",
    joined_at=datetime(2026, 11, 1, tzinfo=PARIS),
    left_at=datetime(2026, 12, 15, 18, tzinfo=PARIS),
)
LEAVING = replace(LEFT, key="leaving", left_at=datetime(2026, 12, 31, 18, tzinfo=PARIS))
TEAM = {**MEMBERS, "reviewer": LEFT, "leaving": LEAVING}


def _delegated(member: str, *closing: EventName) -> tuple[Event, ...]:
    delegated = Event(event=EventName.DELEGATED, to=Performer(member=member))
    return (delegated, *(Event(event=name, on=date(2026, 12, 20)) for name in closing))


@pytest.mark.parametrize(
    ("events", "expected"),
    [
        (_delegated("reviewer"), [("member/left", "t", W)]),
        (_delegated("reviewer", EventName.PAUSED), [("member/left", "t", W)]),
        ((Event(event=EventName.CREATED, by="reviewer"),), [("member/left", "t", W)]),
        (_delegated("leaving"), []),
        (_delegated("coder"), []),
        (_delegated("reviewer", EventName.COMPLETED), []),
        (_delegated("reviewer", EventName.DROPPED), []),
        ((*_delegated("reviewer"), Event(event=EventName.DELEGATED, to=Performer())), []),
    ],
    ids=[
        "delegated",
        "paused",
        "author-never-delegated",
        "not-yet-left",
        "active",
        "completed",
        "dropped",
        "delegated-again",
    ],
)
def test_open_task_of_a_member_who_has_left(events: tuple[Event, ...], expected: Found) -> None:
    """An open task whose assignee has left at the moment of the check warns, at the task; a
    member who leaves after the moment, an active member, a closed task and a task delegated again
    draw nothing."""
    plan = Plan(tasks={"t": Task(key="t", events=events)}, members=TEAM)
    assert _found(plan) == expected


def test_message_of_a_member_who_has_left_names_the_member_and_the_moment() -> None:
    """The message names the member, the moment at which it left, and the two remedies."""
    plan = Plan(tasks={"t": Task(key="t", events=_delegated("reviewer"))}, members=TEAM)
    assert _messages(plan) == [
        "the task t is open, but its assignee, the member reviewer, left the team at "
        "2026-12-15T18:00:00+01:00; delegate the task again or drop it"
    ]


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
    assert _found(plan) == expected


# --- Item 15: life of a task --------------------------------------------------------------------


def _clocked(*entries: tuple[str, ClockEvent, str | None]) -> tuple[ClockLog, ...]:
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


SESSION = _clocked(
    ("2026-12-29T10:00+01:00", ClockEvent.START, "t"),
    ("2026-12-29T11:00+01:00", ClockEvent.STOP, None),
)


@pytest.mark.parametrize(
    ("started", "expected"),
    [
        (Event(event=EventName.STARTED, on=date(2026, 12, 30)), [("task/started", "t", W)]),
        (
            Event(event=EventName.STARTED, at=datetime(2026, 12, 30, 0, 30, tzinfo=PARIS)),
            [("task/started", "t", W)],
        ),
        (Event(event=EventName.STARTED, on=date(2026, 12, 29)), []),
        (Event(event=EventName.STARTED, on=date(2026, 12, 28)), []),
        (Event(event=EventName.STARTED), []),
    ],
    ids=["later", "later-moment", "same-day", "earlier", "undated"],
)
def test_event_started_later_than_the_first_session(started: Event, expected: Found) -> None:
    """An event `started` dated after the first session warns; the same day or earlier does not."""
    plan = Plan(tasks={"t": Task(key="t", events=(started,))}, clock_logs=SESSION)
    assert _found(plan) == expected


@pytest.mark.parametrize(
    ("days", "expected"),
    [
        ((date(2026, 12, 10), date(2026, 12, 5)), [("events/order", "t", W)]),
        ((date(2026, 12, 10), None, date(2026, 12, 5)), [("events/order", "t", W)]),
        ((date(2026, 12, 10), date(2026, 12, 5), date(2026, 12, 7)), [("events/order", "t", W)]),
        ((date(2026, 12, 5), date(2026, 12, 5), date(2026, 12, 10)), []),
    ],
    ids=["reversed", "past-an-undated-event", "once-per-event", "ordered"],
)
def test_days_of_the_events_follow_the_order_of_the_list(
    days: tuple[date | None, ...], expected: Found
) -> None:
    """Each event dated before the last dated event above it draws one warning."""
    events = tuple(Event(event=EventName.COMMITTED, on=day) for day in days)
    assert _found(Plan(tasks={"t": Task(key="t", events=events)})) == expected


# --- Items 16 and 17: clock ---------------------------------------------------------------------


@pytest.mark.parametrize(
    ("entries", "expected"),
    [
        ((("2026-12-29T10:00+01:00", ClockEvent.STOP, None),), [("clock/stop", "2026-12", W)]),
        (
            (
                ("2026-12-29T10:00+01:00", ClockEvent.START, "t"),
                ("2026-12-29T11:00+01:00", ClockEvent.STOP, None),
                ("2026-12-29T12:00+01:00", ClockEvent.STOP, None),
            ),
            [("clock/stop", "2026-12", W)],
        ),
        (
            (
                ("2026-12-29T10:00+01:00", ClockEvent.START, "t"),
                ("2026-12-29T11:00+01:00", ClockEvent.STOP, None),
            ),
            [],
        ),
    ],
    ids=["alone", "second-stop", "paired"],
)
def test_stop_that_closes_no_running_span(
    entries: tuple[tuple[str, ClockEvent, str | None], ...], expected: Found
) -> None:
    """A stop that follows no start warns, at its clock log."""
    assert _found(Plan(tasks={"t": Task(key="t")}, clock_logs=_clocked(*entries))) == expected


@pytest.mark.parametrize(
    ("target", "expected"),
    [
        ("absent", [("clock/unresolved", "2026-12", W)]),
        ("reply", [("clock/unresolved", "2026-12", W)]),
        ("p", []),
        ("t", []),
    ],
    ids=["missing", "wait", "work-package", "task"],
)
def test_start_whose_target_is_not_a_task_or_a_work_package(target: str, expected: Found) -> None:
    """A start on a missing record or on a wait warns; a task or a work package does not."""
    plan = Plan(
        work_packages={"p": WorkPackage(key="p", tasks={"t": Task(key="t")})},
        waits={"reply": REPLY},
        clock_logs=_clocked(
            ("2026-12-29T10:00+01:00", ClockEvent.START, target),
            ("2026-12-29T11:30+01:00", ClockEvent.STOP, None),
        ),
    )
    assert _found(plan) == expected


def test_each_unresolved_start_is_named_with_its_time_and_its_log() -> None:
    """Two starts on one missing target draw two warnings; a span still open runs to the moment."""
    plan = Plan(
        clock_logs=_clocked(
            ("2026-12-29T10:00+01:00", ClockEvent.START, "absent"),
            ("2026-12-29T11:30+01:00", ClockEvent.STOP, None),
            ("2026-12-31T11:00+01:00", ClockEvent.START, "absent"),
        )
    )
    issues = check_tracking(_loaded(plan), [], DAY, MOMENT)
    assert [(issue.rule, issue.path) for issue in issues] == [
        ("clock/unresolved", "log/clock/2026-12.yml"),
        ("clock/unresolved", "log/clock/2026-12.yml"),
    ]
    assert "1:30:00" in issues[0].message and "1:00:00" in issues[1].message


def test_unresolved_start_is_read_from_the_entries_whatever_the_moment() -> None:
    """A start later than the moment of the check, whose span the time spent does not count, still
    warns, and its message states that no span is counted."""
    plan = Plan(clock_logs=_clocked(("2026-12-31T13:00+01:00", ClockEvent.START, "absent")))
    issues = check_tracking(_loaded(plan), [], DAY, MOMENT)
    assert [(issue.rule, issue.record) for issue in issues] == [("clock/unresolved", "2026-12")]
    assert issues[0].message == (
        "the target {id: absent} of the start of 2026-12-31T13:00:00+01:00 names no record in the "
        "repository vault, neither a task nor a work package; the time spent counts no span for it"
    )


# --- Excluded identifiers -------------------------------------------------------------------------


GONE = Target(id="gone")
EXCLUDED_TASK = frozenset({(Family.TASK, "gone")})
SENT_TO_GONE = Request(sent_on=date(2026, 12, 10), wait=GONE)
"""A request sent on 2026-12-10 whose wait names the identifier `gone`."""

EXCLUDING: dict[str, tuple[Plan, frozenset[tuple[Family, str]], str, str]] = {
    "depends_on of a task": (
        Plan(tasks={"t": Task(key="t", depends_on=_on("gone"))}),
        EXCLUDED_TASK,
        "t",
        "entry of depends_on {id: gone} of the task t",
    ),
    "depends_on of a work package": (
        Plan(work_packages={"p": WorkPackage(key="p", depends_on=_on("gone"))}),
        EXCLUDED_TASK,
        "p",
        "entry of depends_on {id: gone} of the work-package p",
    ),
    "derived_from": (
        Plan(deliverables=_derived(talk="gone")),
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
            clock_logs=_clocked(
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
    issues = check_tracking(_loaded(plan, excluded), [], DAY, MOMENT)
    assert [(i.rule, i.record, i.severity) for i in issues] == [("reference/excluded", record, W)]
    assert issues[0].message.startswith(f"the {field} names the excluded identifier gone, ")


def test_excluded_target_of_a_clock_entry_names_its_time() -> None:
    """The time spent counts the span of the entry, so the message names its time."""
    plan, excluded, _, _ = EXCLUDING["target of a clock entry"]
    issues = check_tracking(_loaded(plan, excluded), [], DAY, MOMENT)
    assert issues[0].message.endswith(
        "the entry names no task and no work package; its 1:30:00 are unresolved time"
    )


# --- Location and composition -------------------------------------------------------------------


def test_issue_is_located_at_the_file_and_the_key_of_its_record() -> None:
    """An issue names the file of its record and its key."""
    plan = Plan(archive={"old": Task(key="old", depends_on=_on("absent"))})
    issues = check_tracking(_loaded(plan), [], DAY, MOMENT)
    assert [(issue.path, issue.record) for issue in issues] == [("capture/archive.yml", "old")]


def test_issues_follow_the_order_of_the_items() -> None:
    """A dependency, a party and a stop: the issues come in the order of the list of checks."""
    request = Request(party=PartyRef(key="absent"))
    plan = Plan(
        tasks={
            "t": Task(key="t", depends_on=_on("gone"), coordination=Coordination(request=request))
        },
        clock_logs=_clocked(("2026-12-29T10:00+01:00", ClockEvent.STOP, None)),
    )
    assert [rule for rule, _, _ in _found(plan)] == [
        "reference/unresolved",
        "reference/party",
        "clock/stop",
    ]
