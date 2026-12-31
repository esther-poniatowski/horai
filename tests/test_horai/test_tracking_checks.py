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
from horai.tracking.records.outputs import Asset, Deliverable, EndeavorRecord, Milestone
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


def test_excluded_serves_keeps_the_rule_of_an_unresolved_serves() -> None:
    """An excluded `serves` draws `reference/unresolved`, whose message names the excluded key."""
    plan = Plan(tasks={"t": Task(key="t", serves=Target(id="gone"))})
    found = check_tracking(_loaded(plan, frozenset({(Family.TASK, "gone")})), [], DAY, MOMENT)
    assert [(issue.rule, issue.record) for issue in found] == [("reference/unresolved", "t")]
    assert "excluded identifier gone" in found[0].message


def test_task_of_a_work_package_takes_the_parent_of_its_work_package() -> None:
    """The own `serves` of a task of a work package is not read."""
    task = Task(key="t", serves=Target(id="absent"))
    package = WorkPackage(key="p", serves=Target(id="article"), tasks={"t": task})
    plan = Plan(work_packages={"p": package}, deliverables={"article": ONE_SHOT})
    assert _found(plan) == []


@pytest.mark.parametrize(
    ("served", "expected"),
    [
        (Target(id="absent"), [("reference/unresolved", "p", W)]),
        (Target(id="notebook"), []),
        (Target(id="library"), []),
        (Target(id="article"), [("output/serves", "plan", W)]),
        (Target(id="reply"), [("output/serves", "plan", W)]),
    ],
    ids=["missing", "asset", "standing", "one-shot", "wait"],
)
def test_serves_of_an_endeavor_record(served: Target, expected: Found) -> None:
    """An unresolved `serves` of the endeavor is reported on the work package that names it; a
    `serves` that names no standing output is reported once, on the endeavor record."""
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


def test_excluded_source_of_a_derived_deliverable() -> None:
    """An excluded source draws `reference/excluded`."""
    plan = Plan(deliverables=_derived(talk="gone"))
    assert _found(plan, frozenset({(Family.DELIVERABLE, "gone")})) == [
        ("reference/excluded", "talk", W)
    ]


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
    """Return one plan per field that names a party, with the record that states the field; the
    last two fields take a key alone."""
    deadline = Deadline(due_by=date(2027, 1, 15), strictness=Strictness.HARD, party=party)
    milestone = Milestone(
        id="m", acceptance_criteria=("Done",), reached_by="agent", deadline=deadline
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
    return [(replace(plan, parties=PARTIES), record) for plan, record in plans]


@pytest.mark.parametrize("case", range(7))
def test_undeclared_party_is_an_error(case: int) -> None:
    """Each field that names a party by an undeclared key draws `reference/party`."""
    plan, record = _naming(PartyRef(key="absent"))[case]
    assert _found(plan) == [("reference/party", record, E)]


@pytest.mark.parametrize("case", range(7))
def test_declared_party_is_accepted(case: int) -> None:
    """Each field that names a declared party draws nothing."""
    plan, _ = _naming(PartyRef(key="consortium"))[case]
    assert _found(plan) == []


@pytest.mark.parametrize("case", range(5))
def test_occasional_party_is_exempt(case: int) -> None:
    """A party written `{name: ...}` is not looked up."""
    plan, _ = _naming(PartyRef(name="Grant agency"))[case]
    assert _found(plan) == []


def test_party_whose_entry_is_excluded_is_named_so() -> None:
    """A key whose entry the loader excluded is an error that says so."""
    plan, _ = _naming(PartyRef(key="gone"))[0]
    issues = check_tracking(_loaded(plan, frozenset({(Family.PARTY, "gone")})), [], DAY, MOMENT)
    assert [(issue.rule, issue.severity) for issue in issues] == [("reference/party", E)]
    assert "excluded as invalid" in issues[0].message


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


def test_member_named_on_a_record_of_output() -> None:
    """The events of a record of output are checked as those of a task."""
    asset = Asset(
        id="notebook",
        title="Notebook",
        type="tool",
        events=(Event(event=EventName.CREATED, by="ghost"),),
    )
    assert _found(Plan(assets={"notebook": asset})) == [("reference/member", "notebook", E)]


# --- Item 14: milestone of a work package -------------------------------------------------------


ROADMAP = (Milestone(id="draft", acceptance_criteria=("Drafted",), reached_by="agent"),)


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
