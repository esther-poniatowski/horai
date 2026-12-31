"""
The plan of `tracking`: every record of `tracking` that the files of a plan hold.

The keyed records sit in read-only mappings keyed by their identifiers: the key of an entry of a
store or of the settings, or the field `id` of a record of output. The tasks of a work package stay
in their work package, the loose tasks of the stores sit in `tasks`, and the tasks of the archive
sit in `archive`. The plan states no path of a file and runs no check: the loader builds it, and
the checks read it.
"""

# The plan holds one mapping per family of records.
# pylint: disable=too-many-instance-attributes

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field, fields
from types import MappingProxyType
from typing import Any

from ._convert import readonly
from .actors import Member, Party
from .captures import Ideas, Inbox
from .clock import ClockLog
from .outputs import Asset, Deliverable, EndeavorRecord
from .work import Task, Wait, WorkPackage


def _empty() -> Mapping[str, Any]:
    return readonly(None)


@dataclass(frozen=True, kw_only=True)
class Plan:
    """The records of `tracking` of one plan.

    Each mapping passed to the constructor is copied into a read-only mapping.

    Examples
    --------
    >>> plan = Plan(waits={"w": Wait(key="w", expects="A reply")})
    >>> plan.waits["w"].expects, len(plan.tasks)
    ('A reply', 0)
    """

    work_packages: Mapping[str, WorkPackage] = field(default_factory=_empty)
    """The work packages of every store, each holding its tasks."""
    tasks: Mapping[str, Task] = field(default_factory=_empty)
    """The loose tasks of every store."""
    waits: Mapping[str, Wait] = field(default_factory=_empty)
    """The waits of every store."""
    archive: Mapping[str, Task] = field(default_factory=_empty)
    """The tasks of the archive."""
    deliverables: Mapping[str, Deliverable] = field(default_factory=_empty)
    """The deliverables, keyed by their field `id`."""
    assets: Mapping[str, Asset] = field(default_factory=_empty)
    """The assets, keyed by their field `id`."""
    endeavors: Mapping[str, EndeavorRecord] = field(default_factory=_empty)
    """The endeavor records, keyed by their field `id`."""
    parties: Mapping[str, Party] = field(default_factory=_empty)
    """The declared parties."""
    members: Mapping[str, Member] = field(default_factory=_empty)
    """The members of the team."""
    inbox: Inbox = field(default_factory=Inbox)
    """The inbox; empty when the plan holds none."""
    ideas: Ideas = field(default_factory=Ideas)
    """The ideas file; empty when the plan holds none."""
    clock_logs: tuple[ClockLog, ...] = ()
    """The clock logs, one per month."""

    def __post_init__(self) -> None:
        for item in fields(self):
            value = getattr(self, item.name)
            if isinstance(value, Mapping) and not isinstance(value, MappingProxyType):
                object.__setattr__(self, item.name, readonly(value))
