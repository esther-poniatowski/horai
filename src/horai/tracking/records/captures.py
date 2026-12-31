"""
Captured entries: the inbox and the ideas file, each a list of lines of authored text.

An entry bears no field beyond its text, so each file is one record that holds its entries in
their order.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True, kw_only=True)
class Inbox:
    """The inbox: the work that arises during a block, one line each."""

    entries: tuple[str, ...] = ()
    """The entries of the inbox, in their order."""

    @classmethod
    def from_data(cls, data: Mapping[str, Any]) -> Inbox:
        """Build the inbox from the validated content of its file.

        Examples
        --------
        >>> Inbox.from_data({"_schema": "horai:inbox@1", "entries": ["Answer the mail"]}).entries
        ('Answer the mail',)
        """
        return cls(entries=tuple(data["entries"]))


@dataclass(frozen=True, kw_only=True)
class Ideas:
    """The ideas file: the possible deliverables, work packages and readings, one line each."""

    entries: tuple[str, ...] = ()
    """The entries of the ideas file, in their order."""

    @classmethod
    def from_data(cls, data: Mapping[str, Any]) -> Ideas:
        """Build the ideas file from the validated content of its file."""
        return cls(entries=tuple(data["entries"]))
