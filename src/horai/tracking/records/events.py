"""
Events of a record: the history of its life and the decisions taken on it.

A task, a work package and a record of output each hold a list `events`, in their order. The status,
the author, the assignee and the acknowledgement of a record are computed from that list elsewhere;
an event holds only what its entry states. The performer `to` names the map of its key, `member` or
`party`, or is the user; the record `link` is a logical target.
"""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from datetime import date, datetime
from enum import StrEnum
from typing import Any

from anagraphe_read import Target

from ._convert import date_or_none, target_or_none, timestamp_or_none


class EventName(StrEnum):
    """The closed set of the names of an event, each the past participle of its verb."""

    CREATED = "created"
    ACKNOWLEDGED = "acknowledged"
    COMMITTED = "committed"
    STARTED = "started"
    DEFERRED = "deferred"
    DELEGATED = "delegated"
    PAUSED = "paused"
    REDUCED = "reduced"
    DROPPED = "dropped"
    COMPLETED = "completed"
    REOPENED = "reopened"
    RESUMED = "resumed"
    RELEASED = "released"
    RETIRED = "retired"


class Acknowledgement(StrEnum):
    """The value with which the user acknowledges a task authored by another than the user."""

    UNDERSTOOD = "understood"
    NEEDS_CLARIFICATION = "needs_clarification"


@dataclass(frozen=True, kw_only=True)
class Performer:
    """The performer who receives a record by an event `delegated`: the user, a member of the team
    or a party.

    The fields take the keys of the written mapping, `{member: <key>}` or `{party: <key>}`, so at
    most one of them is set; the written value `user` sets neither.
    """

    member: str | None = None
    """The key of the member in the team file, as written."""
    party: str | None = None
    """The key of the party in the file of the parties, as written."""

    @classmethod
    def from_data(cls, data: str | Mapping[str, Any]) -> Performer:
        """Build a performer from the value `user` or from a mapping `{member}` or `{party}`.

        Examples
        --------
        >>> Performer.from_data({"member": "coder"})
        Performer(member='coder', party=None)
        >>> Performer.from_data("user").is_user
        True
        """
        if isinstance(data, str):
            return cls()
        return cls(member=data.get("member"), party=data.get("party"))

    @property
    def is_user(self) -> bool:
        """Whether the performer is the user, who names no member and no party."""
        return self.member is None and self.party is None


@dataclass(frozen=True, kw_only=True)
class Event:
    """One event of a record, as its entry of the list `events` states it.

    The keys `in` and `as` of the entry are Python keywords, so their fields are `in_` and `as_`.
    """

    # The fields mirror the keys of an event, which the schema fixes.
    # pylint: disable=too-many-instance-attributes

    event: EventName
    """The name of the event."""
    on: date | None = None
    """The day of the event; for `reopened`, the day on which the rule opened the task."""
    at: datetime | None = None
    """The moment of the event, with the offset of its time zone."""
    by: str | None = None
    """The actor of the event, a member of the team or `user`, as written."""
    to: Performer | None = None
    """On `delegated`, the performer who receives the record."""
    as_: Acknowledgement | None = None
    """On `acknowledged`, the acknowledgement, from the key `as`."""
    in_: str | None = None
    """For a decision of a planning, the entry `<date>/<cycle>` of the log of plannings, from the
    key `in`, stored as written."""
    reason: str | None = None
    """The justification of the event."""
    link: Target | None = None
    """The logical target of a record that the event concerns."""

    @classmethod
    def from_data(cls, data: Mapping[str, Any]) -> Event:
        """Build an event from one validated entry of a list `events`.

        Examples
        --------
        >>> Event.from_data({"event": "delegated", "to": {"member": "coder"}}).to
        Performer(member='coder', party=None)
        """
        acknowledgement = data.get("as")
        performer = data.get("to")
        return cls(
            event=EventName(data["event"]),
            on=date_or_none(data.get("on")),
            at=timestamp_or_none(data.get("at")),
            by=data.get("by"),
            to=None if performer is None else Performer.from_data(performer),
            as_=None if acknowledgement is None else Acknowledgement(acknowledgement),
            in_=data.get("in"),
            reason=data.get("reason"),
            link=target_or_none(data.get("link")),
        )


def events_from(entries: Iterable[Mapping[str, Any]] | None) -> tuple[Event, ...]:
    """Build the events of a validated list `events`, in their order; empty when absent.

    Examples
    --------
    >>> [str(event.event) for event in events_from([{"event": "created"}, {"event": "started"}])]
    ['created', 'started']
    """
    return tuple(Event.from_data(entry) for entry in entries or ())
