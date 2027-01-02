"""
Writing of the events of a record: one event appended to the list `events` of a task, of a work
package or of a record of output.

The file is one that the author also edits in a text editor, so the writer changes only the list
`events` of the record and keeps the rest of the file byte for byte. It reads and rewrites the file
through `ruamel.yaml` in round-trip mode, which keeps the comments and the layout, with the quotes
of the file, a width that never folds a line, and the indentation of the file, guessed from its
text. The new event takes the style of its siblings, a flow or a block mapping, and writes each
day and each moment as the siblings write them, unquoted.

A record lies in its file as follows:

- a task at `tasks/<key>` of a store of actions, or at `work_packages/<wp>/tasks/<key>`;
- a work package at `work_packages/<key>` of a store of actions;
- a deliverable, an asset or an endeavor record as the top-level mapping of its own file, whose
  field `id` is the key of the record.

A record without a list `events` receives the key `events` as its last key, a block list of flow
mappings, or a flow list inside a record written as one flow mapping.

Before the replacement, three guards compare the new content with the text read. The new text must
be the text read with one contiguous insertion, which lies within the record: whole lines, or a
part of the one line that holds a flow list `events` or a flow record. The new content must read
back, through the YAML reader of `tracking`, as the content read with the one event appended. The
new content must pass the schema of its file. Each layout that `ruamel.yaml` cannot keep therefore
draws a refusal, never a silent rewrite.
"""

from __future__ import annotations

import difflib
import io
import sys
from collections.abc import Mapping, Sequence
from copy import deepcopy
from pathlib import Path
from types import MappingProxyType
from typing import Any

import yaml
from ruamel.yaml import YAML
from ruamel.yaml.comments import CommentedMap, CommentedSeq
from ruamel.yaml.error import CommentMark
from ruamel.yaml.error import YAMLError as RuamelError
from ruamel.yaml.nodes import ScalarNode
from ruamel.yaml.representer import RoundTripRepresenter
from ruamel.yaml.tokens import CommentToken
from ruamel.yaml.util import load_yaml_guess_indent

from ..formats import ACTIONS, ASSET, DELIVERABLE, ENDEAVOR, Family
from .schemas import SchemaSet
from .writing import LayoutError, RecordNotFoundError, read_original, replace_file, validate
from .yaml_loader import load_yaml, scalar

FORMATS: Mapping[Family, str] = MappingProxyType(
    {
        Family.TASK: ACTIONS,
        Family.WORK_PACKAGE: ACTIONS,
        Family.DELIVERABLE: DELIVERABLE,
        Family.ASSET: ASSET,
        Family.ENDEAVOR: ENDEAVOR,
    }
)
"""The families whose records receive events, each with the format of the file that holds it."""

DEFAULT_INDENTATION = (2, 4, 2)
"""The indentation of a file that states none of its own: the indentation of a nested mapping, of
the content of a block list, and of its dash, as the stores of the fixtures write them."""

Location = tuple[str, ...]
"""The keys that lead from the top of a file to a record; empty for a record of output."""


class _Scalar(str):
    """A string of the new event, a key or a value, written plain whenever `scalar` writes it
    plain, such as a day or a moment."""


def _represent_scalar(representer: RoundTripRepresenter, data: _Scalar) -> Any:
    """Represent `data` in the style of its written form by `scalar`: plain, under the tag that
    `ruamel.yaml` resolves for its plain form; in single quotes, as ``'on'``; or in double quotes.

    The written form is that of a flow collection, whose conditions hold in a block mapping too,
    since the new event takes the style of its siblings."""
    value = str(data)
    written = scalar(value)
    if written == value:
        tag = representer.dumper.resolver.resolve(ScalarNode, value, (True, False))
        return representer.represent_scalar(tag, value)
    style = "'" if written.startswith("'") else '"'
    return representer.represent_scalar("tag:yaml.org,2002:str", value, style=style)


class _Representer(RoundTripRepresenter):
    """The representer of the round trip, which writes the strings of a new event plain."""


_Representer.add_representer(_Scalar, _represent_scalar)


def _mapping_indent(text: str) -> int | None:
    """Return the indentation of the first nested block mapping of `text`, or None."""
    previous: int | None = None
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        indent = len(line) - len(line.lstrip(" "))
        if previous is not None and indent > previous and not stripped.startswith("-"):
            return indent - previous
        key_only = stripped.endswith(":") and not stripped.startswith("-")
        previous = indent if key_only else None
    return None


def _load(path: Path, text: str) -> tuple[YAML, Any]:
    """Return the round-trip reader and writer of `text`, set to its indentation, and the document.

    Raises
    ------
    LayoutError
        If `ruamel.yaml` cannot read the text, such as a mapping that holds a key twice.
    """
    handler = YAML()
    handler.Representer = _Representer
    handler.preserve_quotes = True
    handler.width = sys.maxsize
    try:
        document, sequence, offset = load_yaml_guess_indent(text, yaml=handler)
    except RuamelError as error:
        raise LayoutError(f"{path}: the file cannot be read in round trip: {error}") from error
    mapping = _mapping_indent(text) or DEFAULT_INDENTATION[0]
    if sequence is None or offset is None:
        sequence, offset = DEFAULT_INDENTATION[1:]
    handler.indent(mapping=mapping, sequence=sequence, offset=offset)
    return handler, document


def _child(mapping: Any, name: str) -> Any:
    """Return the key of `mapping` written `name`, whatever type the reader gave it, or None."""
    if not isinstance(mapping, Mapping):
        return None
    return next((key for key in mapping if str(key) == name), None)


def _walk(document: Any, location: Location) -> Any:
    """Return the value at `location` in `document`."""
    value = document
    for name in location:
        value = value[_child(value, name)]
    return value


def _locations(data: Mapping[str, Any], family: Family, key: str) -> list[Location]:
    """Return every location of the record of `family` and `key` in the content `data`."""
    if family in (Family.TASK, Family.WORK_PACKAGE):
        packages = data.get("work_packages")
        packages = packages if isinstance(packages, Mapping) else {}
        if family is Family.WORK_PACKAGE:
            name = _child(packages, key)
            return [] if name is None else [("work_packages", str(name))]
        found: list[Location] = []
        if _child(data.get("tasks"), key) is not None:
            found.append(("tasks", key))
        for name, package in packages.items():
            if isinstance(package, Mapping) and _child(package.get("tasks"), key) is not None:
                found.append(("work_packages", str(name), "tasks", key))
        return found
    return [()] if str(data.get("id")) == key else []


def _locate(path: Path, data: Any, family: Family, key: str) -> Location:
    """Return the location of the one record of `family` and `key` in `data`.

    Raises
    ------
    RecordNotFoundError
        If the format of the file holds no record of `family`, or if the file holds no such record,
        or several, or one that is not a mapping.
    """
    schema_id = data.get("_schema") if isinstance(data, Mapping) else None
    if schema_id != FORMATS[family]:
        raise RecordNotFoundError(
            f"{path}: a file of the format {schema_id} holds no record of the family {family}"
        )
    locations = _locations(data, family, key)
    if len(locations) != 1:
        count = "no" if not locations else "more than one"
        raise RecordNotFoundError(f"{path}: the file holds {count} {family} {key}")
    if not isinstance(_walk(data, locations[0]), Mapping):
        raise RecordNotFoundError(f"{path}: the {family} {key} is not a mapping")
    return locations[0]


def _node(value: Any) -> Any:
    """Return `value` as a node of the round trip: each mapping and each list in flow style, and
    each string, a key or a value, written plain when every reader reads it alike."""
    if isinstance(value, str):
        return _Scalar(value)
    if isinstance(value, Mapping):
        mapping = CommentedMap((_node(name), _node(item)) for name, item in value.items())
        mapping.fa.set_flow_style()
        return mapping
    if isinstance(value, Sequence):
        sequence = CommentedSeq(_node(item) for item in value)
        sequence.fa.set_flow_style()
        return sequence
    return value


def _plain(value: Any) -> Any:
    """Return `value` with each mapping as a dict and each list as a list, as the reader of
    `tracking` reads them."""
    if isinstance(value, Mapping):
        return {name: _plain(item) for name, item in value.items()}
    if isinstance(value, Sequence) and not isinstance(value, str):
        return [_plain(item) for item in value]
    return value


def _flow_lines(document: Any, location: Location) -> set[int]:
    """Return the lines, counted from 0, that hold a flow list `events` or a flow record at
    `location`, the lines on which the event may be inserted within the line."""
    record = _walk(document, location)
    lines: set[int] = set()
    if location and record.fa.flow_style():
        parent = _walk(document, location[:-1])
        lines.add(parent.lc.value(_child(parent, location[-1]))[0])
    name = _child(record, "events")
    if isinstance(record.get(name), CommentedSeq) and (
        record[name].fa.flow_style() or not record[name]
    ):
        lines.add(record.lc.value(name)[0])
    return lines


def _span(document: Any, location: Location, lines: Sequence[str]) -> tuple[int, int]:
    """Return the first line of the record at `location` and the line after its last, counted
    from 0: the line of its key, and the line after the last line of the record that is neither
    blank nor a comment, so that the comments that follow the record lie outside it. The record
    ends before the next such line indented no deeper than its key."""
    first, column = 0, -1
    if location:
        parent = _walk(document, location[:-1])
        first, column = parent.lc.key(_child(parent, location[-1]))
    last = first
    for number in range(first + 1, len(lines)):
        stripped = lines[number].strip()
        if not stripped or stripped.startswith("#"):
            continue
        if len(lines[number]) - len(lines[number].lstrip(" ")) <= column:
            break
        last = number
    return first, last + 1


def _insertion(old: str, new: str) -> tuple[int, str] | None:
    """Return the offset in `old` and the text of the one contiguous insertion that turns `old`
    into `new`, moved to the start of a line when the insertion allows it; None when `new` differs
    from `old` otherwise.

    Examples
    --------
    >>> _insertion("a: 1\\nb: 2\\n", "a: 1\\nc: 3\\nb: 2\\n")
    (5, 'c: 3\\n')
    >>> _insertion("a: [1]\\n", "a: [1, 2]\\n")
    (5, ', 2')
    >>> _insertion("a: 1\\n", "a: 2\\n") is None
    True
    """
    size = len(new) - len(old)
    if size <= 0:
        return None
    start = 0
    while start < len(old) and old[start] == new[start]:
        start += 1
    if new[start + size :] != old[start:]:
        return None
    inserted = new[start : start + size]
    while start > 0 and old[start - 1] != "\n" and inserted[-1] == old[start - 1]:
        start -= 1
        inserted = old[start] + inserted[:-1]
    return start, inserted


def _first_changed_line(old: str, new: str) -> int:
    """Return the number, counted from 1, of the first line of `old` that `new` replaces or
    removes, or else of the line before which `new` inserts lines.

    Examples
    --------
    >>> _first_changed_line("a\\nb\\nc\\n", "a\\nx\\nb\\nC\\n")
    3
    """
    matcher = difflib.SequenceMatcher(None, old.splitlines(True), new.splitlines(True), False)
    changes = [(tag, first) for tag, first, _, _, _ in matcher.get_opcodes() if tag != "equal"]
    removed = [first for tag, first in changes if tag in ("replace", "delete")]
    return (removed or [first for _, first in changes] or [0])[0] + 1


def _check_layout(  # pylint: disable=too-many-arguments
    path: Path, old: str, new: str, *, span: tuple[int, int], flow_lines: set[int], key: str
) -> None:
    """Refuse a new text that changes a line of `old` beyond the one insertion of the event.

    `span` holds the first line of the record and the line after its last, and `flow_lines` the
    lines that hold a flow list `events` or a flow record, all counted from 0.

    Raises
    ------
    LayoutError
        Naming the first line that would change.
    """
    lines = old.splitlines(True)
    found = _insertion(old, new)
    if found is not None:
        offset, inserted = found
        number = old.count("\n", 0, offset)
        at_line_start = not offset or old[offset - 1] == "\n"
        first, end = span
        if at_line_start and inserted.endswith("\n") and first < number <= end:
            return
        if "\n" not in inserted and number in flow_lines:
            return
        number += 1
    else:
        number = _first_changed_line(old, new)
    shown = lines[number - 1].rstrip("\n") if number <= len(lines) else ""
    raise LayoutError(
        f"{path}:{number}: the writer cannot keep this line while appending the event of {key}: "
        f"{shown!r}"
    )


def _trailing_comment(node: CommentedMap | CommentedSeq) -> tuple[list[Any], int] | None:
    """Return the slot of the comment that ends the last line of the block collection `node`: the
    comment list of its last item, and the position of the comment in that list; None without one.

    `ruamel.yaml` attaches to that comment the comment lines and the blank lines that follow the
    collection, which an append would otherwise leave above the new item."""
    if not node:
        return None
    last = len(node) - 1 if isinstance(node, CommentedSeq) else list(node)[-1]
    position = 0 if isinstance(node, CommentedSeq) else 2
    slots = node.ca.items.get(last)
    if slots is not None and len(slots) > position and slots[position] is not None:
        return slots, position
    child = node[last]
    if isinstance(child, (CommentedMap, CommentedSeq)) and not child.fa.flow_style():
        return _trailing_comment(child)
    return None


def _move_trailing_lines(
    found: tuple[list[Any], int] | None, events: CommentedSeq, node: CommentedMap
) -> None:
    """Move the comment lines and the blank lines held by the comment slot `found` of the former
    last item of `events` after `node`, the new last item, and leave on the former last item the
    comment of its own line."""
    if found is None:
        return
    slots, position = found
    own, _, following = slots[position].value.partition("\n")
    if not following:
        return
    slots[position].value = own + "\n"
    token = CommentToken("\n" + following, CommentMark(0), None)
    if node.fa.flow_style():
        events.ca.items[len(events) - 1] = [token, None, None, None]
    else:
        node.ca.items[list(node)[-1]] = [None, None, token, None]


def _append(document: Any, location: Location, event: Mapping[str, Any]) -> None:
    """Append `event` to the list `events` of the record at `location` of the round trip, in the
    style of its siblings."""
    record = _walk(document, location)
    flow_record = bool(location) and bool(record.fa.flow_style())
    node = _node(event)
    name = _child(record, "events")
    events = record.get(name) if name is not None else None
    if isinstance(events, CommentedSeq) and events:
        last = events[-1]
        sibling_flow = not isinstance(last, CommentedMap) or bool(last.fa.flow_style())
        if events.fa.flow_style():
            events.append(node)
            return
        if not sibling_flow:
            node.fa.set_block_style()
        found = _trailing_comment(events)
        events.append(node)
        _move_trailing_lines(found, events, node)
        return
    if isinstance(events, CommentedSeq):
        events.fa.set_flow_style()
        events.append(node)
        return
    created = CommentedSeq([node])
    if flow_record:
        created.fa.set_flow_style()
    else:
        created.fa.set_block_style()
    record[name if name is not None else "events"] = created


def _rewrite(path: Path, text: str, location: Location, event: Mapping[str, Any], key: str) -> str:
    """Return `text` rewritten in round trip with `event` appended to the record of `key` at
    `location`.

    Raises
    ------
    LayoutError
        If the round trip cannot read the text, or if the new text changes a line beyond the
        insertion of the event.
    """
    handler, document = _load(path, text)
    span = _span(document, location, text.splitlines(True))
    flow_lines = _flow_lines(document, location)
    _append(document, location, event)
    stream = io.StringIO()
    handler.dump(document, stream)
    new = stream.getvalue()
    _check_layout(path, text, new, span=span, flow_lines=flow_lines, key=key)
    return new


def append_event(
    path: Path,
    family: Family,
    key: str,
    event: Mapping[str, Any],
    *,
    schemas: SchemaSet | None = None,
) -> None:
    """Append `event` to the list `events` of the record of `family` and `key` in the file `path`.

    Parameters
    ----------
    path : Path
        The absolute path of the file, which may lie in any repository of the plan; the writer
        resolves nothing itself.
    family : Family
        A task, a work package, a deliverable, an asset or an endeavor record.
    key : str
        The key of the record: its key in the store, or the field `id` of a record of output.
    event : Mapping[str, Any]
        The event, such as ``{"event": "completed", "on": "2026-12-31"}``, whose values are those
        that the YAML reader of `tracking` reads: strings for a day and for a moment.
    schemas : SchemaSet | None
        The validators of the result; the schemas shipped with horai by default.

    Raises
    ------
    ValueError
        If `family` names no family whose records receive events.
    RecordNotFoundError
        If the file is absent, its format holds no record of `family`, or it holds no record of
        `key`, or several.
    LayoutError
        If the file cannot be read, or if the new text would change a line beyond the insertion of
        the event, or would not read back as the content read with the event appended.
    InvalidResultError
        If the new content fails the schema of the file.
    FileChangedError
        If the file changed between its read and the rename.
    """
    if family not in FORMATS:
        raise ValueError(f"the writer of events writes no record of the family {family}")
    original = read_original(path)
    if original is None:
        raise RecordNotFoundError(f"{path}: the file does not exist")
    try:
        text = original.decode("utf-8")
        data = load_yaml(text)
    except (UnicodeDecodeError, yaml.YAMLError) as error:
        raise LayoutError(f"{path}: the file cannot be read: {error}") from error
    location = _locate(path, data, family, key)
    new = _rewrite(path, text, location, event, key)
    expected = deepcopy(data)
    record = _walk(expected, location)
    if record.get("events") is None:
        record["events"] = []
    record["events"].append(_plain(event))
    if load_yaml(new) != expected:
        raise LayoutError(f"{path}: the new content would not read back with the event of {key}")
    validate(path, new, SchemaSet.load() if schemas is None else schemas)
    replace_file(path, original, new)
