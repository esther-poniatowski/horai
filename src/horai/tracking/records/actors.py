"""
Actors named by the records: the parties that work outside the plan, and the members of its team.

A party is an entry of the file of the parties, a member an entry of the team file, each keyed by
the identifier that the records write. A reference to a party names a declared party by its
identifier, or an occasional party by its name.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field
from datetime import datetime
from enum import StrEnum
from typing import Any

from horai.domain.time import parse_timestamp

from ._convert import readonly, timestamp_or_none


@dataclass(frozen=True, kw_only=True)
class PartyRef:
    """A party named by a record: a declared party by its identifier, or an occasional one by its
    name; exactly one of the two fields is set."""

    key: str | None = None
    """The identifier of a declared party, as written."""
    name: str | None = None
    """The name of an occasional party, which the file of the parties does not declare."""

    @classmethod
    def from_data(cls, data: str | Mapping[str, Any]) -> PartyRef:
        """Build a reference from an identifier or from a mapping `{name}`.

        Examples
        --------
        >>> PartyRef.from_data("consortium").key
        'consortium'
        >>> PartyRef.from_data({"name": "Grant agency"}).name
        'Grant agency'
        """
        if isinstance(data, str):
            return cls(key=data)
        return cls(name=data["name"])


def party_ref_or_none(data: str | Mapping[str, Any] | None) -> PartyRef | None:
    """Build an optional reference to a party."""
    return None if data is None else PartyRef.from_data(data)


class Relation(StrEnum):
    """What a party does for the agent or with its results."""

    SUPPLIES = "supplies"
    DELEGATES = "delegates"
    CONSUMES = "consumes"
    REVIEWS = "reviews"
    IMPOSES = "imposes"
    REQUESTS = "requests"


@dataclass(frozen=True, kw_only=True)
class Party:
    """A declared party, one entry of the mapping `parties`."""

    key: str
    """The identifier of the party, by which records name it."""
    name: str
    """The name of the party."""
    kind: str | None = None
    """The kind of the party, stored as written; `planning` checks it."""
    relations: tuple[Relation, ...] = ()
    """The relations of the party, empty when the file states none."""
    planning: Mapping[str, Any] = field(default_factory=lambda: readonly(None))
    """The group `planning` of the party, carried untouched."""

    @classmethod
    def from_data(cls, key: str, data: Mapping[str, Any]) -> Party:
        """Build a party from its key and its validated entry.

        Examples
        --------
        >>> Party.from_data("journal-x", {"name": "Journal X", "relations": ["reviews"]}).relations
        (<Relation.REVIEWS: 'reviews'>,)
        """
        return cls(
            key=key,
            name=data["name"],
            kind=data.get("kind"),
            relations=tuple(Relation(value) for value in data.get("relations", ())),
            planning=readonly(data.get("planning")),
        )


@dataclass(frozen=True, kw_only=True)
class Member:
    """A member of the team, one entry of the mapping `members`."""

    key: str
    """The short name of the member, which the fields `by` and `to` of an event write."""
    name: str
    """The name of the member."""
    description: str | None = None
    """A statement of the work that the member serves."""
    joined_at: datetime
    """The moment at which the member joined the team."""
    left_at: datetime | None = None
    """The moment at which the member left the team; absent while the member is active."""

    @classmethod
    def from_data(cls, key: str, data: Mapping[str, Any]) -> Member:
        """Build a member from its key and its validated entry."""
        return cls(
            key=key,
            name=data["name"],
            description=data.get("description"),
            joined_at=parse_timestamp(data["joined_at"]),
            left_at=timestamp_or_none(data.get("left_at")),
        )
