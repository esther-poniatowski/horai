"""
Conversions shared by the records of `tracking`.

A record is built from a mapping that its schema has validated, so these functions trust the shape
of their input and only convert its notations. A logical target is parsed by `anagraphe-read`, so
that `tracking` and Anagraphe read a target alike.
"""

from __future__ import annotations

from collections.abc import Mapping
from datetime import date, datetime
from types import MappingProxyType
from typing import Any

from anagraphe_read import Target

from horai.domain.time import parse_date, parse_timestamp


def date_or_none(value: str | None) -> date | None:
    """Convert an optional ISO 8601 date.

    Examples
    --------
    >>> date_or_none("2026-12-29")
    datetime.date(2026, 12, 29)
    >>> date_or_none(None) is None
    True
    """
    return None if value is None else parse_date(value)


def timestamp_or_none(value: str | None) -> datetime | None:
    """Convert an optional ISO 8601 timestamp, which carries the offset of its time zone."""
    return None if value is None else parse_timestamp(value)


def target_or_none(value: Mapping[str, Any] | None) -> Target | None:
    """Parse an optional logical target `{id}` or `{repository, id}`.

    Examples
    --------
    >>> target_or_none({"repository": "repo1", "id": "kernel-survey"})
    Target(repository='repo1', id='kernel-survey', unit=None)
    >>> target_or_none(None) is None
    True
    """
    return None if value is None else Target.parse(value)


def readonly(mapping: Mapping[str, Any] | None) -> Mapping[str, Any]:
    """Return a read-only copy of the first level of a mapping, empty when the mapping is absent.

    The values are kept as they are, so a nested mapping is carried untouched.

    Examples
    --------
    >>> group = readonly({"a": {"b": 1}})
    >>> group["a"]
    {'b': 1}
    >>> dict(readonly(None))
    {}
    """
    return MappingProxyType(dict(mapping or {}))
