"""
Records of output: the deliverable, the asset, the endeavor record, and the milestone of a roadmap.

A deliverable, an asset and an endeavor record are each kept in one file, and state their
identifier in the field `id`; the name of the file plays no part in it. A milestone is keyed by its
`id` within its roadmap. A field that names another record, such as `derived_from` and the `serves`
of an endeavor record, holds a logical target.
"""

# The fields mirror the keys of the records, which the schemas fix.
# pylint: disable=too-many-instance-attributes

from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass, field
from datetime import date
from typing import Any

from anagraphe_read import Target

from ._convert import date_or_none, readonly, target_or_none
from .events import Event, events_from
from .work import AcceptanceCriterion, Deadline, criteria_from, deadline_or_none

AGENT = "agent"
"""The value of `reached_by` that names the work of the agent; every other value is a party key."""


@dataclass(frozen=True, kw_only=True)
class Milestone:
    """A checkable state of an endeavor, one step of its roadmap."""

    id: str  # pylint: disable=disallowed-name
    """The key of the milestone within its roadmap; the schema names it `id`."""
    acceptance_criteria: tuple[AcceptanceCriterion, ...]
    """The state to check."""
    reached_by: str
    """`AGENT`, or the key of a party, as written."""
    deadline: Deadline | None = None
    """The deadline of the milestone."""
    intended_by: date | None = None
    """A date set by the user."""
    reached_on: date | None = None
    """The date at which the acceptance criteria hold; absent until then."""
    planning: Mapping[str, Any] = field(default_factory=lambda: readonly(None))
    """The group `planning` of the milestone, carried untouched."""

    @classmethod
    def from_data(cls, data: Mapping[str, Any]) -> Milestone:
        """Build a milestone from one validated entry of a list `milestones`, which holds its key
        in `id`."""
        return cls(
            id=data["id"],
            acceptance_criteria=criteria_from(data["acceptance_criteria"]),
            reached_by=data["reached_by"],
            deadline=deadline_or_none(data.get("deadline")),
            intended_by=date_or_none(data.get("intended_by")),
            reached_on=date_or_none(data.get("reached_on")),
            planning=readonly(data.get("planning")),
        )


def milestones_from(entries: Iterable[Mapping[str, Any]] | None) -> tuple[Milestone, ...]:
    """Build the roadmap of a validated list `milestones`, in its order; empty when absent."""
    return tuple(Milestone.from_data(entry) for entry in entries or ())


@dataclass(frozen=True, kw_only=True)
class Deliverable:
    """An output yielded to a party under a role, keyed by its field `id`.

    The field `completes` keeps what the file states, and is None when the file omits it. The
    property `is_one_shot` reads an absent value as true.
    """

    id: str  # pylint: disable=disallowed-name
    """The identifier of the deliverable, from its field `id`; the name of its file plays no
    part."""
    title: str
    """The title of the deliverable."""
    type: str
    """A deliverable type of the domain profile, stored as written."""
    role: str | None = None
    """The role charged with the hours of the deliverable, as written."""
    aim: str | None = None
    """An aim of the agent settings, as written."""
    completes: bool | None = None
    """True for a one-shot deliverable, false for a standing one, as stated; None when absent."""
    accountable_to: str | None = None
    """The identifier of the party to whom the agent answers for the deliverable, as written."""
    derived_from: Target | None = None
    """The logical target of the deliverable that this one presents or revises."""
    acceptance_criteria: tuple[AcceptanceCriterion, ...] = ()
    """For a one-shot deliverable, the acceptance criteria of its endeavor."""
    milestones: tuple[Milestone, ...] = ()
    """For a one-shot deliverable, the roadmap of its endeavor; empty when absent."""
    events: tuple[Event, ...] = ()
    """The events of the deliverable, in their order."""
    planning: Mapping[str, Any] = field(default_factory=lambda: readonly(None))
    """The group `planning` of the deliverable, carried untouched."""

    @classmethod
    def from_data(cls, data: Mapping[str, Any]) -> Deliverable:
        """Build a deliverable from the validated content of its file.

        Examples
        --------
        >>> data = {"id": "t", "title": "T", "type": "talk", "acceptance_criteria": ["Given"],
        ...         "events": []}
        >>> Deliverable.from_data(data).completes is None
        True
        """
        return cls(
            id=data["id"],
            title=data["title"],
            type=data["type"],
            role=data.get("role"),
            aim=data.get("aim"),
            completes=data.get("completes"),
            accountable_to=data.get("accountable_to"),
            derived_from=target_or_none(data.get("derived_from")),
            acceptance_criteria=criteria_from(data.get("acceptance_criteria")),
            milestones=milestones_from(data.get("milestones")),
            events=events_from(data.get("events")),
            planning=readonly(data.get("planning")),
        )

    @property
    def is_one_shot(self) -> bool:
        """Whether the deliverable completes: true unless it states `completes: false`, since an
        absent value means true.

        Examples
        --------
        >>> Deliverable(id="t", title="T", type="talk").is_one_shot
        True
        >>> Deliverable(id="h", title="H", type="software", completes=False).is_one_shot
        False
        """
        return self.completes is not False


@dataclass(frozen=True, kw_only=True)
class Asset:
    """An output kept by the agent to serve its future work, keyed by its field `id`."""

    id: str  # pylint: disable=disallowed-name
    """The identifier of the asset, from its field `id`; the name of its file plays no part."""
    title: str
    """The name of the asset."""
    type: str
    """A type of asset of the domain profile, stored as written."""
    aim: str | None = None
    """An aim on the type of the asset, as written."""
    events: tuple[Event, ...] = ()
    """The events of the asset, in their order."""
    planning: Mapping[str, Any] = field(default_factory=lambda: readonly(None))
    """The group `planning` of the asset, carried untouched."""

    @classmethod
    def from_data(cls, data: Mapping[str, Any]) -> Asset:
        """Build an asset from the validated content of its file."""
        return cls(
            id=data["id"],
            title=data["title"],
            type=data["type"],
            aim=data.get("aim"),
            events=events_from(data.get("events")),
            planning=readonly(data.get("planning")),
        )


@dataclass(frozen=True, kw_only=True)
class EndeavorRecord:
    """A bounded effort on one standing output, keyed by its field `id`."""

    id: str  # pylint: disable=disallowed-name
    """The identifier of the endeavor record, from its field `id`; the name of its file plays
    no part."""
    title: str
    """The title of the endeavor."""
    serves: Target
    """The logical target of the standing deliverable or of the asset on which the endeavor
    bears."""
    type: str | None = None
    """A type of endeavor of the type of the output served, stored as written."""
    acceptance_criteria: tuple[AcceptanceCriterion, ...] = ()
    """The acceptance criteria of the endeavor."""
    milestones: tuple[Milestone, ...] = ()
    """The roadmap of the endeavor; empty when absent."""
    events: tuple[Event, ...] = ()
    """The events of the endeavor, in their order."""
    planning: Mapping[str, Any] = field(default_factory=lambda: readonly(None))
    """The group `planning` of the endeavor record, carried untouched."""

    @classmethod
    def from_data(cls, data: Mapping[str, Any]) -> EndeavorRecord:
        """Build an endeavor record from the validated content of its file."""
        return cls(
            id=data["id"],
            title=data["title"],
            serves=Target.parse(data["serves"]),
            type=data.get("type"),
            acceptance_criteria=criteria_from(data["acceptance_criteria"]),
            milestones=milestones_from(data.get("milestones")),
            events=events_from(data.get("events")),
            planning=readonly(data.get("planning")),
        )
