"""
Writing of clock entries, the marks of the start and of the stop of work.

An entry is appended as one line to the list `entries` of the clock file of its month, so that the
rest of the file, comments included, is left as written. The new content is parsed back, must hold
one more entry and pass the schema of a clock log, and replaces the file through a temporary file
and a rename in the same folder, unless the file changed since it was read, as `writing` states.
"""

from __future__ import annotations

from pathlib import Path

from ..records.clock import ClockEntry
from .schemas import SchemaSet
from .writing import LayoutError, append_entry


class ClockFileError(LayoutError):
    """A clock file whose shape forbids an append, reported with the exit status 2."""


def _line(entry: ClockEntry) -> str:
    """Write `entry` as one line of the list entries, in flow style."""
    moment = entry.at.isoformat(timespec="minutes")
    fields = [f"at: {moment}", f"event: {entry.event}"]
    if entry.task is not None:
        fields.append(f"task: {entry.task}")
    if entry.recalled:
        fields.append("recalled: true")
    return "  - {" + ", ".join(fields) + "}\n"


def append_clock_entry(
    plan_folder: Path, entry: ClockEntry, *, schemas: SchemaSet | None = None
) -> Path:
    """Append `entry` to the clock file of its month, and return the path of that file.

    `schemas` validates the result, and defaults to the schemas shipped with horai.

    Raises
    ------
    ClockFileError
        If the existing file does not end with its list `entries`, or if the result does not parse
        back with one more entry.
    InvalidResultError
        If the result fails the schema of a clock log.
    FileChangedError
        If the file changed between its read and the rename, or was created meanwhile.
    """
    month = f"{entry.at:%Y-%m}"
    path = plan_folder / "log" / "clock" / f"{month}.yml"
    path.parent.mkdir(parents=True, exist_ok=True)
    header = f"_schema: horai:clock-log@1\nmonth: {month}\nentries:\n"
    append_entry(
        path,
        header,
        _line(entry),
        SchemaSet.load() if schemas is None else schemas,
        refusal=ClockFileError,
    )
    return path
