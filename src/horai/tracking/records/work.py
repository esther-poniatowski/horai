"""
Recorded work: the task with its request, its review and its deadline, the work package, the wait,
and the structures that they share with the records of output.

A store of actions keys its work packages, its loose tasks and its waits by identifier. A field that
names another record, such as `serves`, `wait` or `on`, holds a logical target, parsed by
`anagraphe-read` and not resolved; a later step resolves it. The parent `serves` of a task or of a
work package is a target or the constant `overhead`.
"""

# The fields mirror the keys of the records, which the schemas fix.
# pylint: disable=too-many-instance-attributes

from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass, field
from datetime import date
from enum import StrEnum
from typing import Any, TypeAlias

from anagraphe_read import Target

from horai.domain.time import parse_date

from ._convert import date_or_none, readonly, target_or_none
from .actors import PartyRef, party_ref_or_none
from .events import Event, events_from


class Complexity(StrEnum):
    """The demand of a task on the agent."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class Importance(StrEnum):
    """The importance of a task within its parent."""

    HIGHEST = "highest"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    LOWEST = "lowest"


class RiskLevel(StrEnum):
    """How likely a task is to fail, or to show that its parent cannot be reached as planned."""

    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


class Trigger(StrEnum):
    """The event that revealed the issue answered by a maintaining task."""

    SCHEDULE = "schedule"
    CONDITION = "condition"
    DEBT = "debt"
    FAULT = "fault"


class Strictness(StrEnum):
    """What missing the date of a deadline costs the party that relies on it."""

    HARD = "hard"
    SOFT = "soft"


class Bound(StrEnum):
    """Whether the value of an indicator must reach a level, equal it or stay below it."""

    AT_LEAST = "at_least"
    EXACT = "exact"
    AT_MOST = "at_most"


class Overhead(StrEnum):
    """The constant of `serves` that marks work for the overhead, which serves no output."""

    OVERHEAD = "overhead"


Serves: TypeAlias = Target | Overhead
"""The parent of a task or of a work package: a logical target, or the overhead."""


def serves_or_none(value: str | Mapping[str, Any] | None) -> Serves | None:
    """Build an optional parent from the constant `overhead` or from a logical target.

    Examples
    --------
    >>> serves_or_none("overhead")
    <Overhead.OVERHEAD: 'overhead'>
    >>> serves_or_none({"id": "ctx-geometry"})
    Target(repository=None, id='ctx-geometry', unit=None)
    """
    if isinstance(value, str):
        return Overhead(value)
    return target_or_none(value)


@dataclass(frozen=True, kw_only=True)
class IndicatorCriterion:
    """An acceptance criterion that reads an indicator at a level from the log of indicators."""

    indicator: str
    """The key of the indicator, as written."""
    bound: Bound
    """Whether the value must reach the level, equal it or stay below it."""
    level: int | float
    """The level that the value of the indicator is compared with, as written."""

    @classmethod
    def from_data(cls, data: Mapping[str, Any]) -> IndicatorCriterion:
        """Build a criterion from a validated mapping `{indicator, bound, level}`."""
        return cls(indicator=data["indicator"], bound=Bound(data["bound"]), level=data["level"])


AcceptanceCriterion: TypeAlias = str | IndicatorCriterion
"""A condition that the agent checks, in one sentence, or an indicator at a level."""


def criteria_from(
    entries: Iterable[str | Mapping[str, Any]] | None,
) -> tuple[AcceptanceCriterion, ...]:
    """Build the acceptance criteria of a validated list, in their order; empty when absent.

    Examples
    --------
    >>> criteria_from(["The talk is given"])
    ('The talk is given',)
    >>> criteria_from([{"indicator": "citations", "bound": "at_least", "level": 1}])[0].level
    1
    """
    return tuple(
        entry if isinstance(entry, str) else IndicatorCriterion.from_data(entry)
        for entry in entries or ()
    )


@dataclass(frozen=True, kw_only=True)
class Deadline:
    """A date on which a party relies, or that the exhaustion of a resource fixes; it names
    `party` or `resource`."""

    due_by: date
    """The latest date of the result."""
    strictness: Strictness
    """Hard when missing the date loses the result, soft when its value only decays."""
    party: PartyRef | None = None
    """The party that relies on the date."""
    resource: str | None = None
    """The resource whose exhaustion fixes the date."""

    @classmethod
    def from_data(cls, data: Mapping[str, Any]) -> Deadline:
        """Build a deadline from a validated mapping.

        Examples
        --------
        >>> Deadline.from_data({"due_by": "2027-01-15", "strictness": "hard", "party": "x"}).due_by
        datetime.date(2027, 1, 15)
        """
        return cls(
            due_by=parse_date(data["due_by"]),
            strictness=Strictness(data["strictness"]),
            party=party_ref_or_none(data.get("party")),
            resource=data.get("resource"),
        )


def deadline_or_none(data: Mapping[str, Any] | None) -> Deadline | None:
    """Build an optional deadline."""
    return None if data is None else Deadline.from_data(data)


@dataclass(frozen=True, kw_only=True)
class Dependency:
    """A record that must be done before the record that names it."""

    on: Target
    """The logical target of a work package, a task, a wait or an output; an intermediate output is
    named by the identifier that its producing task gives it."""
    because: str | None = None
    """Why the dependency holds."""

    @classmethod
    def from_data(cls, data: Mapping[str, Any]) -> Dependency:
        """Build a dependency from a validated entry `{on, because}`."""
        return cls(on=Target.parse(data["on"]), because=data.get("because"))


def dependencies_from(entries: Iterable[Mapping[str, Any]] | None) -> tuple[Dependency, ...]:
    """Build the dependencies of a validated list `depends_on`; empty when absent."""
    return tuple(Dependency.from_data(entry) for entry in entries or ())


@dataclass(frozen=True, kw_only=True)
class Risk:
    """The risk of a task."""

    level: RiskLevel
    """How likely the task is to fail."""
    reason: str | None = None
    """What could fail."""

    @classmethod
    def from_data(cls, data: Mapping[str, Any]) -> Risk:
        """Build a risk from a validated mapping `{level, reason}`."""
        return cls(level=RiskLevel(data["level"]), reason=data.get("reason"))


@dataclass(frozen=True, kw_only=True)
class Step:
    """One check within a task."""

    action: str
    """One brief imperative sentence."""
    done: bool | None = None
    """The mark `done` as stated; None when the step omits it."""
    details: str | None = None
    """The context, the links and the remarks of the step."""

    @classmethod
    def from_data(cls, data: Mapping[str, Any]) -> Step:
        """Build a step from a validated entry of a list `steps`."""
        return cls(action=data["action"], done=data.get("done"), details=data.get("details"))


@dataclass(frozen=True, kw_only=True)
class Review:
    """The check of the output of delegated work."""

    test: str
    """The test by which the output is accepted."""
    accepted_on: date | None = None
    """The date on which the review accepted the output."""

    @classmethod
    def from_data(cls, data: Mapping[str, Any]) -> Review:
        """Build a review from a validated mapping `{test, accepted_on}`."""
        return cls(test=data["test"], accepted_on=date_or_none(data.get("accepted_on")))


@dataclass(frozen=True, kw_only=True)
class Request:
    """The exchange that a task opens with a party, or the work that it delegates to a member."""

    party: PartyRef | None = None
    """The party to which the request is sent; absent for a request to a member."""
    sent_on: date | None = None
    """The date on which the request was sent."""
    fallback_by: date | None = None
    """The date from which a fallback replaces the response."""
    wait: Target | None = None
    """The logical target of the wait that holds the awaited response."""
    review: Review | None = None
    """For delegated work, the check of its output."""

    @classmethod
    def from_data(cls, data: Mapping[str, Any]) -> Request:
        """Build a request from a validated mapping.

        Examples
        --------
        >>> Request.from_data({"party": "consortium", "wait": {"id": "dataset-reply"}}).wait
        Target(repository=None, id='dataset-reply', unit=None)
        """
        review = data.get("review")
        return cls(
            party=party_ref_or_none(data.get("party")),
            sent_on=date_or_none(data.get("sent_on")),
            fallback_by=date_or_none(data.get("fallback_by")),
            wait=target_or_none(data.get("wait")),
            review=None if review is None else Review.from_data(review),
        )


@dataclass(frozen=True, kw_only=True)
class Coordination:
    """The relations of a task with parties and with their appointments."""

    request: Request | None = None
    """The exchange that the task opens, or the work that it delegates."""
    prepares: str | None = None
    """The identifier of the appointment that the task prepares, as written."""

    @classmethod
    def from_data(cls, data: Mapping[str, Any]) -> Coordination:
        """Build the coordination of a task from a validated mapping."""
        request = data.get("request")
        return cls(
            request=None if request is None else Request.from_data(request),
            prepares=data.get("prepares"),
        )


@dataclass(frozen=True, kw_only=True)
class OutputToCreate:
    """The output `{type, name, id}` that a task creates, stated in its field `creates`.

    The optional `id` gives an identifier, unique in the plan, to an intermediate output, which has
    no record of its own; a dependent names that output by the target `{id}`, and a later task that
    works on it states `output: {id}`.
    """

    type: str
    """The type of the output to create, as written."""
    name: str
    """The name of the output to create."""
    id: str | None = None  # pylint: disable=disallowed-name
    """The identifier of an intermediate output, as written; the schema names it `id`."""

    @classmethod
    def from_data(cls, data: Mapping[str, Any] | None) -> OutputToCreate | None:
        """Build an optional output to create from its validated mapping.

        Examples
        --------
        >>> OutputToCreate.from_data({"type": "decision-note", "name": "Form", "id": "form"}).id
        'form'
        >>> OutputToCreate.from_data(None) is None
        True
        """
        if data is None:
            return None
        return cls(type=data["type"], name=data["name"], id=data.get("id"))


@dataclass(frozen=True, kw_only=True)
class Task:
    """A task, keyed by its identifier, in a store, in a work package or in the archive.

    The task holds the fields that its entry states. Its status, readiness, target output, author,
    assignee and acknowledgement are computed from these fields and from its events elsewhere.
    The fields `options`, `chosen` and `rationale` form the group `decision`, bound to deciding.
    """

    key: str
    """The identifier of the task."""
    action: str | None = None
    """One brief imperative sentence; absent when the task states a question."""
    question: str | None = None
    """The question that the task answers, in place of `action`."""
    answer: str | None = None
    """For a task that states a question, the answer found."""
    activity: str | None = None
    """An activity of the domain profile, stored as written."""
    output: Target | None = None
    """The logical target of the existing output that the task works on."""
    creates: OutputToCreate | None = None
    """The output that the task creates; never stated beside `output`."""
    options: tuple[str, ...] = ()
    """Of the group `decision`, the options weighed."""
    chosen: str | None = None
    """Of the group `decision`, the option chosen."""
    rationale: str | None = None
    """Of the group `decision`, why that option was chosen."""
    details: str | None = None
    """The context, the links and the remarks that the action needs."""
    serves: Serves | None = None
    """For a loose task, the logical target of its parent, or the overhead."""
    complexity: Complexity | None = None
    """The demand of the task on the agent."""
    importance: Importance | None = None
    """The importance of the task within its parent."""
    risk: Risk | None = None
    """The risk of the task."""
    deadline: Deadline | None = None
    """The date on which a party relies, or that a resource fixes."""
    intended_by: date | None = None
    """A date set by the user."""
    ready_from: date | None = None
    """The earliest date at which the task can start."""
    recurs: str | None = None
    """For a recurring loose task, its rule of recurrence, stored as written."""
    trigger: Trigger | None = None
    """For a task that maintains, the event that revealed its issue."""
    depends_on: tuple[Dependency, ...] = ()
    """The records that must be done before this task."""
    steps: tuple[Step, ...] = ()
    """The checks within the task."""
    coordination: Coordination | None = None
    """The request that the task opens, and the appointment that it prepares."""
    events: tuple[Event, ...] = ()
    """The events of the task, in their order."""
    planning: Mapping[str, Any] = field(default_factory=lambda: readonly(None))
    """The group `planning` of the task, carried untouched."""

    @classmethod
    def from_data(cls, key: str, data: Mapping[str, Any]) -> Task:
        """Build a task from its key and its validated entry.

        Examples
        --------
        >>> Task.from_data("t", {"action": "Act", "recurs": "week", "events": []}).recurs
        'week'
        """
        risk = data.get("risk")
        complexity = data.get("complexity")
        importance = data.get("importance")
        trigger = data.get("trigger")
        coordination = data.get("coordination")
        return cls(
            key=key,
            action=data.get("action"),
            question=data.get("question"),
            answer=data.get("answer"),
            activity=data.get("activity"),
            output=target_or_none(data.get("output")),
            creates=OutputToCreate.from_data(data.get("creates")),
            options=tuple(data.get("options", ())),
            chosen=data.get("chosen"),
            rationale=data.get("rationale"),
            details=data.get("details"),
            serves=serves_or_none(data.get("serves")),
            complexity=None if complexity is None else Complexity(complexity),
            importance=None if importance is None else Importance(importance),
            risk=None if risk is None else Risk.from_data(risk),
            deadline=deadline_or_none(data.get("deadline")),
            intended_by=date_or_none(data.get("intended_by")),
            ready_from=date_or_none(data.get("ready_from")),
            recurs=data.get("recurs"),
            trigger=None if trigger is None else Trigger(trigger),
            depends_on=dependencies_from(data.get("depends_on")),
            steps=tuple(Step.from_data(step) for step in data.get("steps", ())),
            coordination=None if coordination is None else Coordination.from_data(coordination),
            events=events_from(data.get("events")),
            planning=readonly(data.get("planning")),
        )


def tasks_from(entries: Mapping[str, Mapping[str, Any]] | None) -> Mapping[str, Task]:
    """Build the tasks of a validated mapping of tasks, keyed by identifier; empty when absent."""
    return readonly({key: Task.from_data(key, data) for key, data in (entries or {}).items()})


@dataclass(frozen=True, kw_only=True)
class Wait:
    """An awaited response or event, keyed by its identifier in the mapping `waits` of a store."""

    key: str
    """The identifier of the wait."""
    expects: str
    """The response or the event expected in return."""
    follow_up_on: date | None = None
    """The date at which the party is reminded, or the expected delivery of a member."""
    received_on: date | None = None
    """The date at which the response was received."""
    party: PartyRef | None = None
    """For a wait that no request opens, the party from which the event is awaited."""

    @classmethod
    def from_data(cls, key: str, data: Mapping[str, Any]) -> Wait:
        """Build a wait from its key and its validated entry."""
        return cls(
            key=key,
            expects=data["expects"],
            follow_up_on=date_or_none(data.get("follow_up_on")),
            received_on=date_or_none(data.get("received_on")),
            party=party_ref_or_none(data.get("party")),
        )


@dataclass(frozen=True, kw_only=True)
class WorkPackage:
    """A set of tasks with one budget, keyed by its identifier in the mapping `work_packages`."""

    key: str
    """The identifier of the work package."""
    output: str | None = None
    """The result that the work package delivers; absent when it states a question."""
    question: str | None = None
    """The question that the work package answers, in place of `output`."""
    serves: Serves | None = None
    """The logical target of the deliverable, the endeavor record or the asset served, or the
    overhead."""
    milestone: str | None = None
    """The `id` of the milestone at which the work package aims, a key within the roadmap of the
    record named in `serves`, as written."""
    acceptance_criteria: tuple[AcceptanceCriterion, ...] = ()
    """The observable states that judge the work package completed; empty when absent."""
    depends_on: tuple[Dependency, ...] = ()
    """The records that must be done before this work package."""
    supplied_by: PartyRef | None = None
    """The party on which the work package depends."""
    events: tuple[Event, ...] = ()
    """The events of the work package, in their order."""
    planning: Mapping[str, Any] = field(default_factory=lambda: readonly(None))
    """The group `planning` of the work package, carried untouched."""
    tasks: Mapping[str, Task] = field(default_factory=lambda: readonly(None))
    """The tasks of the work package, keyed by identifier."""

    @classmethod
    def from_data(cls, key: str, data: Mapping[str, Any]) -> WorkPackage:
        """Build a work package and its tasks from its key and its validated entry."""
        return cls(
            key=key,
            output=data.get("output"),
            question=data.get("question"),
            serves=serves_or_none(data.get("serves")),
            milestone=data.get("milestone"),
            acceptance_criteria=criteria_from(data.get("acceptance_criteria")),
            depends_on=dependencies_from(data.get("depends_on")),
            supplied_by=party_ref_or_none(data.get("supplied_by")),
            events=events_from(data.get("events")),
            planning=readonly(data.get("planning")),
            tasks=tasks_from(data.get("tasks")),
        )
