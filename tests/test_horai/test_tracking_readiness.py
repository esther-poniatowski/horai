"""Tests of the completion of a named record for its dependents, of the readiness of a task, and
of its waiting."""

from __future__ import annotations

from datetime import date

import pytest
from anagraphe_read import Target

from horai.tracking.formats import Family
from horai.tracking.loader import LoadedPlan, Origin
from horai.tracking.readiness import (
    PauseMark,
    WaitMark,
    Waiting,
    awaits_response,
    completed_for_dependents,
    readiness,
    waiting,
    work_package_waiting,
)
from horai.tracking.records.events import Event, EventName
from horai.tracking.records.outputs import Asset, Deliverable, EndeavorRecord
from horai.tracking.records.plan import Plan
from horai.tracking.records.work import (
    Coordination,
    Dependency,
    OutputToCreate,
    Request,
    Task,
    Wait,
    WorkPackage,
)
from horai.tracking.recurrence import calendar_period_starts
from horai.tracking.resolution import KnownRecord, NameIndex, Status

DAY = date(2026, 12, 22)
STARTS = calendar_period_starts(date(2026, 11, 1), DAY)


def _events(*names: EventName) -> tuple[Event, ...]:
    return tuple(Event(event=name) for name in names)


def _task(key: str, *names: EventName, creates: OutputToCreate | None = None) -> Task:
    return Task(key=key, action="Act", creates=creates, events=_events(*names))


def _deliverable(key: str, *names: EventName, completes: bool | None = None) -> Deliverable:
    return Deliverable(
        id=key, title=key, type="article", completes=completes, events=_events(*names)
    )


PLAN = Plan(
    tasks={
        "task-completed": _task("task-completed", EventName.COMPLETED),
        "task-dropped": _task("task-dropped", EventName.DROPPED),
        "task-started": _task("task-started", EventName.STARTED),
        "weekly-reopened": Task(
            key="weekly-reopened",
            action="Act weekly",
            recurs="week",
            events=(Event(event=EventName.COMPLETED, on=date(2026, 12, 14)),),
        ),
        "producer-completed": _task(
            "producer-completed",
            EventName.COMPLETED,
            creates=OutputToCreate(type="figure", name="Figure", id="figure"),
        ),
        "producer-dropped": _task(
            "producer-dropped",
            EventName.DROPPED,
            creates=OutputToCreate(type="figure", name="Table", id="table"),
        ),
    },
    archive={"archived-completed": _task("archived-completed", EventName.COMPLETED)},
    work_packages={
        "package-completed": WorkPackage(
            key="package-completed", events=_events(EventName.COMPLETED)
        ),
        "package-dropped": WorkPackage(key="package-dropped", events=_events(EventName.DROPPED)),
        "package-reduced": WorkPackage(
            key="package-reduced", events=_events(EventName.COMMITTED, EventName.REDUCED)
        ),
        "package-paused": WorkPackage(key="package-paused", events=_events(EventName.PAUSED)),
        "package-blocked": WorkPackage(
            key="package-blocked",
            depends_on=(
                Dependency(on=Target(id="task-completed"), because="needs task-completed"),
                Dependency(on=Target(id="package-reduced"), because="needs package-reduced"),
            ),
            tasks={
                "inner": Task(
                    key="inner",
                    action="Act inside",
                    depends_on=(Dependency(on=Target(id="wait-open"), because="needs wait-open"),),
                )
            },
        ),
    },
    waits={
        "wait-received": Wait(key="wait-received", expects="A reply", received_on=DAY),
        "wait-later": Wait(key="wait-later", expects="A reply", received_on=date(2026, 12, 23)),
        "wait-open": Wait(key="wait-open", expects="A reply"),
    },
    deliverables={
        "article-completed": _deliverable("article-completed", EventName.COMPLETED),
        "article-dropped": _deliverable("article-dropped", EventName.DROPPED),
        "article-completed-then-committed": _deliverable(
            "article-completed-then-committed", EventName.COMPLETED, EventName.COMMITTED
        ),
        "library-released-retired": _deliverable(
            "library-released-retired", EventName.RELEASED, EventName.RETIRED, completes=False
        ),
        "library-unreleased": _deliverable(
            "library-unreleased", EventName.CREATED, EventName.PAUSED, completes=False
        ),
    },
    assets={
        "tool-released-paused": Asset(
            id="tool-released-paused",
            title="Tool",
            type="tool",
            events=_events(EventName.RELEASED, EventName.PAUSED),
        ),
        "tool-unreleased": Asset(
            id="tool-unreleased", title="Tool", type="tool", events=_events(EventName.CREATED)
        ),
    },
    endeavors={
        "endeavor-completed": EndeavorRecord(
            id="endeavor-completed",
            title="Release",
            serves=Target(id="tool-unreleased"),
            events=_events(EventName.COMPLETED),
        ),
        "endeavor-committed": EndeavorRecord(
            id="endeavor-committed",
            title="Release",
            serves=Target(id="tool-unreleased"),
            events=_events(EventName.COMMITTED),
        ),
        "endeavor-dropped": EndeavorRecord(
            id="endeavor-dropped",
            title="Release",
            serves=Target(id="tool-unreleased"),
            events=_events(EventName.COMMITTED, EventName.DROPPED),
        ),
    },
)
LOADED = LoadedPlan(
    PLAN,
    {
        (Family.INTERMEDIATE_OUTPUT, "figure"): Origin("plan/TODO.yml", None),
        (Family.INTERMEDIATE_OUTPUT, "table"): Origin("plan/TODO.yml", None),
    },
    frozenset({(Family.TASK, "invalid-task")}),
)
KNOWN = [
    KnownRecord("appointment", "meeting-held", None, date(2026, 12, 20)),
    KnownRecord("appointment", "meeting-on-the-day", None, DAY),
    KnownRecord("appointment", "meeting-later", None, date(2026, 12, 23)),
    KnownRecord("appointment", "meeting-open", None),
]
INDEX = NameIndex(LOADED, KNOWN)


def _done(key: str) -> bool:
    return completed_for_dependents(INDEX.resolve(Target(id=key), None), STARTS, DAY)


@pytest.mark.parametrize(
    ("key", "done"),
    [
        ("task-completed", True),
        ("task-dropped", True),
        ("task-started", False),
        ("archived-completed", True),
        ("weekly-reopened", False),
        ("package-completed", True),
        ("package-dropped", True),
        ("package-reduced", False),
        ("package-paused", False),
        ("wait-received", True),
        ("wait-later", False),
        ("wait-open", False),
        ("figure", True),
        ("table", False),
        ("article-completed", True),
        ("article-dropped", True),
        ("article-completed-then-committed", False),
        ("library-released-retired", True),
        ("library-unreleased", False),
        ("tool-released-paused", True),
        ("tool-unreleased", False),
        ("endeavor-completed", True),
        ("endeavor-committed", False),
        ("endeavor-dropped", True),
        ("meeting-held", True),
        ("meeting-on-the-day", True),
        ("meeting-later", False),
        ("meeting-open", False),
        ("invalid-task", False),
        ("absent-record", False),
    ],
)
def test_each_family_counts_as_completed_by_its_own_row(key: str, done: bool) -> None:
    """Each family follows its own rule of completion for the dependents."""
    assert _done(key) is done


def test_excluded_and_missing_targets_resolve_apart() -> None:
    """An excluded key and an absent key are not completed, and their statuses stay distinct."""
    assert INDEX.resolve(Target(id="invalid-task"), None).status is Status.EXCLUDED
    assert INDEX.resolve(Target(id="absent-record"), None).status is Status.MISSING


# --- Readiness ----------------------------------------------------------------------------------


def _dependent(*keys: str, ready_from: date | None = None) -> Task:
    return Task(
        key="dependent",
        action="Act after",
        ready_from=ready_from,
        depends_on=tuple(Dependency(on=Target(id=key), because=f"needs {key}") for key in keys),
    )


@pytest.mark.parametrize(
    ("ready_from", "ready"),
    [(date(2026, 12, 21), True), (DAY, True), (date(2026, 12, 23), False)],
    ids=["before", "on", "after"],
)
def test_ready_from_before_on_and_after_the_day(ready_from: date, ready: bool) -> None:
    """A task is ready once its `ready_from` is not later than the day."""
    answer = readiness(_dependent(ready_from=ready_from), LOADED, INDEX, STARTS, DAY)
    assert answer.ready is ready
    assert answer.not_before == (None if ready else ready_from)


def test_blocking_entry_is_named_in_the_result() -> None:
    """Each entry whose record is not completed is stated, in the order of the entries."""
    task = _dependent("task-completed", "package-reduced", "wait-open")
    answer = readiness(task, LOADED, INDEX, STARTS, DAY)
    assert not answer.ready
    assert [entry.dependency.on.id for entry in answer.blocking] == ["package-reduced", "wait-open"]
    assert answer.blocking[0].dependency.because == "needs package-reduced"
    assert answer.blocking[0].resolution.status is Status.FOUND


def test_missing_entry_blocks_the_task() -> None:
    """An entry that resolves to no record counts as not completed, and states its status."""
    answer = readiness(_dependent("task-completed", "absent-record"), LOADED, INDEX, STARTS, DAY)
    (entry,) = answer.blocking
    assert (entry.dependency.on.id, entry.resolution.status) == ("absent-record", Status.MISSING)


def test_task_with_completed_entries_is_ready() -> None:
    """A task whose entries are all completed and which states no `ready_from` is ready."""
    answer = readiness(_dependent("task-dropped", "wait-received"), LOADED, INDEX, STARTS, DAY)
    assert answer.ready and not answer.blocking


# --- Pause --------------------------------------------------------------------------------------


def _paused_plan(task: tuple[EventName, ...], package: tuple[EventName, ...] | None) -> LoadedPlan:
    """Return a plan that holds the task `t`, in the work package `p` when `package` is given."""
    inner = {"t": Task(key="t", action="Act", events=_events(*task))}
    if package is None:
        return LoadedPlan(Plan(tasks=inner), {})
    return LoadedPlan(
        Plan(work_packages={"p": WorkPackage(key="p", events=_events(*package), tasks=inner)}), {}
    )


@pytest.mark.parametrize(
    ("task", "package", "paused"),
    [
        ((EventName.CREATED, EventName.PAUSED), None, PauseMark.TASK),
        ((EventName.PAUSED, EventName.RESUMED), None, None),
        ((EventName.STARTED,), (EventName.COMMITTED, EventName.PAUSED), PauseMark.WORK_PACKAGE),
        ((EventName.STARTED,), (EventName.PAUSED, EventName.RESUMED), None),
        ((EventName.PAUSED,), (EventName.PAUSED,), PauseMark.TASK),
        ((EventName.PAUSED, EventName.RESUMED), (EventName.PAUSED,), PauseMark.WORK_PACKAGE),
    ],
    ids=[
        "paused-task",
        "resumed-task",
        "paused-package",
        "resumed-package",
        "both-paused",
        "resumed-task-of-a-paused-package",
    ],
)
def test_paused_task_or_work_package_holds_the_task_back(
    task: tuple[EventName, ...], package: tuple[EventName, ...] | None, paused: PauseMark | None
) -> None:
    """A task whose status is `paused`, or whose work package has that status, is not ready, with
    the mark of the paused record; the event `resumed` ends the pause."""
    loaded = _paused_plan(task, package)
    found = loaded.plan.tasks.get("t") or loaded.plan.work_packages["p"].tasks["t"]
    answer = readiness(found, loaded, NameIndex(loaded), STARTS, DAY)
    assert (answer.paused, answer.ready) == (paused, paused is None)
    assert not answer.blocking and answer.not_before is None


def test_paused_task_stays_open_for_its_dependents() -> None:
    """A paused task, as a paused work package, does not release the records that depend on it."""
    loaded = _paused_plan((EventName.PAUSED,), None)
    index = NameIndex(loaded)
    assert not completed_for_dependents(index.resolve(Target(id="t"), None), STARTS, DAY)
    assert not _done("package-paused")


# --- Waiting ------------------------------------------------------------------------------------


def _sender(wait: Target | None) -> Task:
    request = Request(party=None, sent_on=date(2026, 12, 10), wait=wait)
    return Task(key="sender", action="Ask", coordination=Coordination(request=request))


@pytest.mark.parametrize(
    ("day", "is_waiting"),
    [
        (date(2026, 12, 9), False),
        (date(2026, 12, 10), True),
        (date(2026, 12, 21), True),
        (DAY, False),
    ],
    ids=["before-sent-on", "on-sent-on", "between", "on-received-on"],
)
def test_waiting_runs_from_sent_on_until_received_on(day: date, is_waiting: bool) -> None:
    """The task waits from `sent_on`, inclusive, until the day on which its wait records
    `received_on`."""
    answer = waiting(_sender(Target(id="wait-received")), LOADED, INDEX, day)
    assert answer.waiting is is_waiting
    assert answer.mark is None


def test_sent_request_without_a_wait_is_waiting_with_a_mark() -> None:
    """A sent request that names no wait keeps the task waiting, marked for `horai check`."""
    assert waiting(_sender(None), LOADED, INDEX, DAY) == Waiting(
        True, date(2026, 12, 10), None, WaitMark.NO_WAIT
    )


@pytest.mark.parametrize(
    ("key", "mark"),
    [("absent-record", WaitMark.UNRESOLVED_WAIT), ("task-completed", WaitMark.NOT_A_WAIT)],
)
def test_wait_that_cannot_be_read_keeps_the_task_waiting(key: str, mark: WaitMark) -> None:
    """A missing wait, or a target of another family, keeps the task waiting, with a mark."""
    answer = waiting(_sender(Target(id=key)), LOADED, INDEX, DAY)
    assert (answer.waiting, answer.mark) == (True, mark)


def test_waiting_does_not_enter_the_readiness() -> None:
    """A waiting task with no blocking entry is ready."""
    task = _sender(Target(id="wait-open"))
    assert waiting(task, LOADED, INDEX, DAY).waiting
    assert readiness(task, LOADED, INDEX, STARTS, DAY).ready


def test_task_without_request_is_not_waiting() -> None:
    """A task that opens no request is not waiting."""
    assert waiting(_dependent(), LOADED, INDEX, DAY) == Waiting(False)


# --- Entries of the work package ----------------------------------------------------------------


def test_entries_of_the_work_package_block_its_task() -> None:
    """A task of a work package is blocked by its own entries, then by those of its work package."""
    task = PLAN.work_packages["package-blocked"].tasks["inner"]
    answer = readiness(task, LOADED, INDEX, STARTS, DAY)
    assert [(entry.dependency.on.id, entry.work_package) for entry in answer.blocking] == [
        ("wait-open", None),
        ("package-reduced", "package-blocked"),
    ]


def test_loose_task_reads_no_work_package() -> None:
    """A loose task reads its own entries alone."""
    answer = readiness(_dependent("package-reduced"), LOADED, INDEX, STARTS, DAY)
    assert [entry.work_package for entry in answer.blocking] == [None]


# --- Waiting of a work package ------------------------------------------------------------------


def _member(key: str, *on: str, wait: str | None = None, closed: bool = False) -> Task:
    request = (
        None
        if wait is None
        else Coordination(
            request=Request(party=None, sent_on=date(2026, 12, 10), wait=Target(id=wait))
        )
    )
    return Task(
        key=key,
        action="Act",
        coordination=request,
        depends_on=tuple(Dependency(on=Target(id=name), because=f"needs {name}") for name in on),
        events=_events(EventName.COMPLETED) if closed else (),
    )


def _package_waits(*tasks: Task) -> bool:
    package = WorkPackage(key="package", tasks={task.key: task for task in tasks})
    loaded = LoadedPlan(Plan(work_packages={"package": package}, waits=PLAN.waits), {}, frozenset())
    return work_package_waiting(package, loaded, NameIndex(loaded), STARTS, DAY)


@pytest.mark.parametrize(
    ("tasks", "is_waiting"),
    [
        ((_member("ask", wait="wait-open"),), True),
        ((_member("ask", wait="wait-open"), _member("after", "ask")), True),
        ((_member("ask", wait="wait-open"), _member("after", "wait-open")), True),
        ((_member("ask", wait="wait-open"), _member("free")), False),
        ((_member("ask", wait="wait-open"), _member("free", closed=True)), True),
        ((_member("after", "wait-open"),), False),
        ((_member("ask", wait="wait-received"), _member("after", "ask")), False),
        ((_member("ask", wait="wait-open"), _member("a", "b"), _member("b", "a")), False),
        ((_member("ask", wait="wait-open"), _member("a", "b"), _member("b", "ask")), True),
    ],
    ids=[
        "sender-alone",
        "through-the-sender",
        "through-an-open-wait",
        "free-task",
        "closed-task-ignored",
        "no-sender",
        "response-received",
        "cycle",
        "chain",
    ],
)
def test_work_package_waits_when_each_open_task_awaits(
    tasks: tuple[Task, ...], is_waiting: bool
) -> None:
    """A work package waits when it holds a waiting task and each open task awaits a response,
    directly or through the tasks and waits that it depends on."""
    assert _package_waits(*tasks) is is_waiting


# --- Task that awaits a response -----------------------------------------------------------------


def _awaits(key: str, *tasks: Task, loose: tuple[Task, ...] = ()) -> bool:
    package = WorkPackage(key="package", tasks={task.key: task for task in tasks})
    plan = Plan(
        work_packages={"package": package},
        tasks={task.key: task for task in loose},
        waits=PLAN.waits,
    )
    loaded = LoadedPlan(plan, {}, frozenset())
    task = {**package.tasks, **plan.tasks}[key]
    return awaits_response(task, loaded, NameIndex(loaded), STARTS, DAY)


@pytest.mark.parametrize(
    ("key", "tasks", "loose", "awaits"),
    [
        ("ask", (_member("ask", wait="wait-open"),), (), True),
        ("after", (_member("ask", wait="wait-open"), _member("after", "ask")), (), True),
        ("after", (_member("ask", wait="wait-received"), _member("after", "ask")), (), False),
        ("free", (_member("ask", wait="wait-open"), _member("free")), (), False),
        ("ask", (_member("ask", wait="wait-open", closed=True),), (), False),
        ("a", (_member("a", "b"), _member("b", "a")), (), False),
        ("loose", (), (_member("loose", "wait-open"),), True),
        ("loose", (_member("ask", wait="wait-open"),), (_member("loose", "ask"),), False),
    ],
    ids=[
        "sender",
        "through-the-sender",
        "response-received",
        "free-task",
        "closed-task",
        "cycle",
        "loose-task-on-an-open-wait",
        "loose-task-on-a-sender-of-a-work-package",
    ],
)
def test_task_awaits_a_response_by_the_rule_on_the_waiting(
    key: str, tasks: tuple[Task, ...], loose: tuple[Task, ...], awaits: bool
) -> None:
    """An open task awaits a response when it is waiting, depends on a wait without `received_on`,
    or depends on a task of its own work package that awaits one; a closed task awaits none."""
    assert _awaits(key, *tasks, loose=loose) is awaits
