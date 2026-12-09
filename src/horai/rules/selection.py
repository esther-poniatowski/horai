"""
The selection rule: which task comes next.

The rule is stated in the kernel note on the selection of the next task (anchors
``^non-negotiable-key`` and ``^selection-rule``). The candidates are the open tasks in the state
``week`` of the stream of the current block, which do not wait, whose milestone has no open
dependency and no consumed budget, and whose dependencies are done. The loose tasks of the stream,
which serve no milestone, are candidates as well. While an open item or an open task is marked
non-negotiable, the candidates are its own open tasks, whatever their stream; a mark left on a
closed item or task is ignored, and the check reports it. A task that answers a question is excluded
once the time spent on it reaches its budget, its time box, until the agent renews the budget or
closes the task. A task waits while its request is sent and
its response not received. In a request window, a block of a stream triggered by arrival, the tasks
of other streams whose request is not sent yet are candidates as well,
after the tasks of the stream of the window. Outside the hours of high energy, the tasks of high
complexity, by their own value or by that of their stream, follow all the others.

A loose task that is important and urgent precedes the milestones of its stream, and the other loose
tasks follow them. Among the milestones, the keys apply lexicographically, a question counting as a
milestone:

1. deadline, under the option of imposed deadlines;
2. hand-off to a party, under the option of external parties;
3. unblocking, under the option of the milestone graph;
4. worth: the rank set at the cycle planning.

Within a milestone, and among loose tasks, the quadrant, the importance and the level of risk order
the tasks. The result is a list of tiers: the candidates
that the keys do not separate share a tier, and the choice among them is left to the agent.

Classes
-------
Candidate, Selection

Functions
---------
marked(plan) -> tuple[Item | None, Task | None]
dependency_done(plan, target, day) -> bool
select(plan, day, stream, work) -> Selection
"""

from __future__ import annotations

import math
from collections.abc import Sequence
from dataclasses import dataclass, field
from datetime import date
from itertools import groupby

from ..domain.records import Item, Plan, Task
from .budgets import budget_status
from .state import is_open_on, task_state
from .time_spent import Span, time_on

IMPORTANT = {"highest", "high"}
IMPORTANT_AND_URGENT = 0
IMPORTANCE_ORDER: dict[str | None, int] = {
    "highest": 0,
    "high": 1,
    "medium": 2,
    None: 3,
    "low": 4,
    "lowest": 5,
}

_UNIMPLEMENTED_KEYS = {
    "imposed_deadlines": "the deadline key is not computed yet",
    "milestone_graph": "the unblocking key is not computed yet",
}


@dataclass(frozen=True)
class Candidate:
    """A task that may be taken next, with its item, or None for a loose task."""

    item: Item | None
    task: Task


@dataclass
class Selection:
    """The result of the selection rule.

    Attributes
    ----------
    tiers : list[list[Candidate]]
        The candidates, from the first tier to the last; the candidates of one tier are tied.
    marked : Item | None
        The item marked non-negotiable, whose tasks are the only candidates, or None.
    notes : list[str]
        Statements of what the rule excluded or could not compute.
    """

    tiers: list[list[Candidate]] = field(default_factory=list)
    marked: Item | None = None
    marked_task: Task | None = None
    notes: list[str] = field(default_factory=list)


def marked(plan: Plan) -> tuple[Item | None, Task | None]:
    """Return the open item marked non-negotiable, or the open marked task with its item.

    The item of a loose task is None. A mark on a closed item, or on a completed task or a task of
    a closed item, is ignored.

    Examples
    --------
    >>> marked(Plan())
    (None, None)
    """
    for item in plan.items.values():
        if item.non_negotiable is not None and item.is_open:
            return item, None
    for parent, task in plan.tasks():
        if task.non_negotiable is not None and task.is_open and (parent is None or parent.is_open):
            return parent, task
    return None, None


def dependency_done(plan: Plan, target: str, day: date) -> bool:
    """Whether the milestone, question or task `target` no longer holds back what depends on it.

    An item counts as done once closed. A task counts as done once closed, or, when its request
    delegates no review, once the response to its request is received. An unknown target is not
    done, and the check reports it.

    Examples
    --------
    >>> dependency_done(Plan(), "unknown", date(2026, 11, 16))
    False
    """
    item = plan.items.get(target)
    if item is not None:
        return not item.is_open
    found = plan.find_task(target)
    if found is None:
        return False
    task = found[1]
    request = task.request
    if request is not None and request.received is not None and request.review_test is None:
        return True
    return not is_open_on(plan, task, day)


def _blocked_by_dependency(plan: Plan, item: Item, day: date) -> str | None:
    """Return the first record on which `item` depends that is not done, or None."""
    for dependency in item.depends_on:
        if not dependency_done(plan, dependency, day):
            return dependency
    return None


def _pool(
    plan: Plan, day: date, stream: str | None, selection: Selection
) -> list[tuple[Item | None, Task]]:
    """Return the tasks among which the candidates are chosen, and record the marked item."""
    marked_item, marked_task = marked(plan)
    if marked_task is not None:
        selection.marked = marked_item
        selection.marked_task = marked_task
        return [(marked_item, marked_task)]
    if marked_item is not None:
        selection.marked = marked_item
        return [(marked_item, task) for task in marked_item.tasks]
    declared = plan.profile.streams.get(stream) if plan.profile and stream else None
    window = declared is not None and declared.triggered_by == "arrival"
    return [
        (item, task)
        for item, task in plan.tasks()
        if task_state(plan, item, task, day) == "week"
        and (plan.stream_of(item, task) == stream or (window and task.hands_off))
    ]


@dataclass(frozen=True)
class _Context:
    """What the admission of a candidate reads: the plan, the work, the done tasks, the notes."""

    plan: Plan
    day: date
    work: Sequence[Span]
    notes: list[str]

    def free(self, task: Task) -> bool:
        """Whether every record on which `task` depends is done."""
        return all(dependency_done(self.plan, target, self.day) for target in task.depends_on)


def _admit(item: Item | None, task: Task, context: _Context) -> bool:
    """Whether a task of the pool is a candidate; record in `notes` why an item is excluded."""
    if (
        not is_open_on(context.plan, task, context.day)
        or task.is_waiting
        or _time_box_spent(task, context)
    ):
        return False
    if item is None:
        return context.free(task)
    if not item.is_open:
        return False
    plan, notes = context.plan, context.notes
    dependency = _blocked_by_dependency(plan, item, context.day)
    if dependency is not None:
        notes.append(f"{item.id}: waits for {dependency}")
        return False
    status = budget_status(plan, item, context.work)
    if status.carried:
        notes.append(
            f"{item.id}: carried into its cycle without a decision entry; "
            f"its budget counts from {status.since}"
        )
    if status.undefined:
        notes.append(f"{item.id}: the remaining work is undefined: {status.undefined}")
    elif status.exhausted:
        notes.append(f"{item.id}: the budget is consumed and awaits a checkpoint decision")
        return False
    return context.free(task)


def _time_box_spent(task: Task, context: _Context) -> bool:
    """Whether `task` answers a question and the time spent on it has reached its budget; record
    the exclusion in the notes."""
    if task.produces != "answer" or task.budget is None:
        return False
    if time_on(context.work, {task.id}) < task.budget:
        return False
    context.notes.append(
        f"{task.id}: the time box of the question is spent; renew its budget or close the task"
    )
    return True


def quadrant(task: Task, day: date) -> int:
    """Return the quadrant of a task within its parent: 0 important and urgent, 1 important,
    2 urgent, 3 neither. A task is important at the levels highest and high, and urgent once its
    scheduled date is reached.

    Examples
    --------
    >>> task = Task("a", "A", None, importance="high", scheduled=date(2026, 11, 1))
    >>> quadrant(task, date(2026, 11, 2))
    0
    """
    important = task.importance in IMPORTANT
    urgent = task.scheduled is not None and task.scheduled <= day
    return (0 if urgent else 1) if important else (2 if urgent else 3)


def complexity_of(plan: Plan, item: Item | None, task: Task) -> str | None:
    """Return the complexity of a task: its own, or else that of its stream."""
    if task.complexity is not None:
        return task.complexity
    declared = plan.profile.streams.get(plan.stream_of(item, task) or "") if plan.profile else None
    return declared.complexity if declared else None


def _tiers(
    candidates: list[Candidate],
    release_key: bool,
    day: date,
    stream: str | None,
    demanding: set[str] | None = None,
) -> list[list[Candidate]]:
    """Order the candidates by the keys, and group the tied ones into tiers.

    In a request window, the tasks of other streams that hand off to a party follow the tasks of
    the stream of the window.
    """
    releasing = (
        {c.item.id for c in candidates if c.item is not None and c.task.hands_off}
        if release_key
        else set()
    )

    def key(candidate: Candidate) -> tuple[int, int, int, float, int, int, int, int]:
        item, task = candidate.item, candidate.task
        deferred = 1 if demanding is not None and task.id in demanding else 0
        if stream is not None and Plan.stream_of(item, task) != stream:
            group, rank = 3, math.inf
        elif item is None:
            group = 0 if quadrant(task, day) == IMPORTANT_AND_URGENT else 2
            rank = math.inf
        else:
            group, rank = 1, item.rank if item.rank is not None else math.inf
        return (
            deferred,
            group,
            0 if item is not None and item.id in releasing else 1,
            rank,
            0 if release_key and task.hands_off else 1,
            quadrant(task, day),
            IMPORTANCE_ORDER.get(task.importance, IMPORTANCE_ORDER[None]),
            task.risk_order,
        )

    return [list(group) for _, group in groupby(sorted(candidates, key=key), key=key)]


def select(
    plan: Plan,
    day: date,
    stream: str | None,
    work: Sequence[Span],
    low_energy: bool = False,
) -> Selection:
    """Apply the selection rule on `day`, for the stream of the current block.

    Parameters
    ----------
    plan : Plan
        The records of the plan.
    day : date
        The day of the selection, which fixes the current week and cycle.
    stream : str | None
        The stream of the current block; ignored while an item is marked non-negotiable.
    work : Sequence[Span]
        The spans of work, from which the consumed budgets are computed.
    low_energy : bool
        Whether the selection takes place outside the hours of high energy, which defers the tasks
        of high complexity.

    Returns
    -------
    Selection
        The candidates, in tiers.
    """
    selection = Selection()
    options = plan.profile.enabled_mechanisms if plan.profile else {}
    selection.notes += [note for name, note in _UNIMPLEMENTED_KEYS.items() if name in options]
    context = _Context(plan, day, work, [])
    candidates = [
        Candidate(item, task)
        for item, task in _pool(plan, day, stream, selection)
        if _admit(item, task, context)
    ]
    selection.notes += list(dict.fromkeys(context.notes))
    demanding = (
        {c.task.id for c in candidates if complexity_of(plan, c.item, c.task) == "high"}
        if low_energy
        else None
    )
    selection.tiers = _tiers(candidates, "external_parties" in options, day, stream, demanding)
    return selection
