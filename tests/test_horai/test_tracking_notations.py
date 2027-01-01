"""Tests of the notations of time and of the YAML loader with the core types."""

from __future__ import annotations

from datetime import timedelta

import pytest

from horai.tracking.io.yaml_loader import load_yaml
from horai.tracking.time import format_duration, parse_duration, parse_timestamp


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("PT4H", timedelta(hours=4)),
        ("PT1H30M", timedelta(minutes=90)),
        ("PT45M", timedelta(minutes=45)),
        ("P1D", timedelta(days=1)),
        ("P1DT2H", timedelta(hours=26)),
    ],
)
def test_parse_duration(text: str, expected: timedelta) -> None:
    """A duration in days, hours and minutes converts to its length."""
    assert parse_duration(text) == expected


@pytest.mark.parametrize("text", ["4h", "PT", "P", "PT1.5H", "1H30M", "PTH"])
def test_parse_duration_rejects_other_forms(text: str) -> None:
    """Any other notation of a duration is refused."""
    with pytest.raises(ValueError):
        parse_duration(text)


@pytest.mark.parametrize(
    "value", [timedelta(0), timedelta(minutes=5), timedelta(hours=3, minutes=7)]
)
def test_format_duration_round_trips(value: timedelta) -> None:
    """A written duration reads back as the same length."""
    assert parse_duration(format_duration(value)) == value


def test_timestamp_requires_offset() -> None:
    """A timestamp keeps the offset of its time zone, and one without an offset is refused."""
    assert parse_timestamp("2026-11-13T09:02+01:00").utcoffset() == timedelta(hours=1)
    with pytest.raises(ValueError):
        parse_timestamp("2026-11-13T09:02")


def test_loader_keeps_dates_hours_and_words_as_strings() -> None:
    """The YAML reader keeps dates, hours and words as strings, and reads the core types."""
    data = load_yaml(
        "day: 2026-11-13\nstart: 10:00\nanswer: no\nflag: true\ncount: 3\nshare: 0.45\nnothing:"
    )
    assert data == {
        "day": "2026-11-13",
        "start": "10:00",
        "answer": "no",
        "flag": True,
        "count": 3,
        "share": 0.45,
        "nothing": None,
    }
