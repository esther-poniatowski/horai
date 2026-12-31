"""
Clock entries: the marks of the start and of the stop of work, one file per month.

The time spent is computed from these entries elsewhere, and stored nowhere.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum
from typing import Any

from anagraphe_read import Target

from horai.domain.time import parse_timestamp

from ._convert import target_or_none


class ClockEvent(StrEnum):
    """The mark of a clock entry."""

    START = "start"
    STOP = "stop"


@dataclass(frozen=True, kw_only=True)
class ClockEntry:
    """One mark of the start or of the stop of work."""

    at: datetime
    """The date and the hour of the mark, with the offset of its time zone."""
    event: ClockEvent
    """Start when the work begins, stop when it ends."""
    task: Target | None = None
    """For a start, the logical target of a task, or of a work package for work without a task."""
    recalled: bool | None = None
    """The mark `recalled` as stated; None when the entry omits it."""

    @classmethod
    def from_data(cls, data: Mapping[str, Any]) -> ClockEntry:
        """Build a clock entry from one validated entry of a clock log.

        Examples
        --------
        >>> ClockEntry.from_data({"at": "2026-12-29T10:00+01:00", "event": "stop"}).event
        <ClockEvent.STOP: 'stop'>
        """
        return cls(
            at=parse_timestamp(data["at"]),
            event=ClockEvent(data["event"]),
            task=target_or_none(data.get("task")),
            recalled=data.get("recalled"),
        )


@dataclass(frozen=True, kw_only=True)
class ClockLog:
    """The clock entries of one month, the content of one file of the clock log."""

    month: str
    """The month of the entries, `YYYY-MM`, as written."""
    entries: tuple[ClockEntry, ...] = ()
    """The clock entries of the month, in their order."""

    @classmethod
    def from_data(cls, data: Mapping[str, Any]) -> ClockLog:
        """Build the clock log of a month from the validated content of its file."""
        return cls(
            month=data["month"],
            entries=tuple(ClockEntry.from_data(entry) for entry in data["entries"]),
        )
