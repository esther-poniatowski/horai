"""
Reading of YAML with the scalar types of the YAML 1.2 core schema.

PyYAML follows YAML 1.1, which reads ``2026-11-13`` as a date, ``10:00`` as the integer 600 and
``no`` as false. The records of a plan hold dates, hours and durations as strings, which their
schemas validate, so this loader keeps such scalars as strings. It resolves only ``true`` and
``false`` as booleans, and only decimal numbers as integers and floats.

Other readers of the same files follow YAML 1.1 or YAML 1.2. A writer therefore writes a scalar
plain only when every reader reads it alike, and quotes it otherwise, so that ``on``, the day of an
event, is written ``'on'``; `horai check` warns on a plain scalar that readers read apart.
"""

from __future__ import annotations

import datetime
import json
import re
from typing import Any

import yaml
from ruamel.yaml import YAML
from ruamel.yaml.error import YAMLError as RuamelError


class CoreLoader(yaml.SafeLoader):  # pylint: disable=too-many-ancestors
    """A safe loader that resolves the scalar types of the YAML 1.2 core schema only."""


CoreLoader.yaml_implicit_resolvers = {}
for _tag, _pattern, _first in [
    ("tag:yaml.org,2002:bool", r"^(?:true|True|TRUE|false|False|FALSE)$", "tTfF"),
    ("tag:yaml.org,2002:int", r"^[-+]?[0-9]+$", "-+0123456789"),
    (
        "tag:yaml.org,2002:float",
        r"^[-+]?(?:\.[0-9]+|[0-9]+(?:\.[0-9]*)?)(?:[eE][-+]?[0-9]+)?$",
        "-+.0123456789",
    ),
    ("tag:yaml.org,2002:null", r"^(?:~|null|Null|NULL|)$", "~nN"),
]:
    # The resolver of an empty scalar is registered under the empty string.
    _starts = list(_first) + ([""] if _tag.endswith(":null") else [])
    CoreLoader.add_implicit_resolver(_tag, re.compile(_pattern), _starts)


def load_yaml(text: str) -> Any:
    """Parse a YAML document with the scalar types of the YAML 1.2 core schema.

    Examples
    --------
    >>> load_yaml("day: 2026-11-13\\nstart: 10:00\\nanswer: no\\nrisk: true")
    {'day': '2026-11-13', 'start': '10:00', 'answer': 'no', 'risk': True}
    """
    return yaml.load(text, Loader=CoreLoader)  # noqa: S506 - CoreLoader derives from SafeLoader


_RUAMEL = YAML(typ="safe", pure=True)
"""A reader of YAML 1.2, whose resolution of scalars differs from that of the reader of
`tracking` on dates and on numbers in octal, hexadecimal or infinite form."""


def _readings(text: str) -> list[Any]:
    """Return the values that the reader of `tracking`, a reader of YAML 1.1 and a reader of YAML
    1.2 give to the plain scalar `text`, read as the item of a block list."""
    document = f"- {text}\n"
    return [
        reading[0] if isinstance(reading, list) and len(reading) == 1 else reading
        for reading in (load_yaml(document), yaml.safe_load(document), _RUAMEL.load(document))
    ]


def reads_alike(text: str) -> bool:
    """Whether the plain scalar `text` reads as one value under the reader of `tracking`, a reader
    of YAML 1.1 and a reader of YAML 1.2.

    A day or a moment in ISO form is exempt: a reader that gives it a date object keeps its text,
    which the consumer writes back in ISO form. Any other difference loses the text, such as the
    boolean that YAML 1.1 gives to ``on``, ``yes`` or ``off``, the integer 600 that it gives to
    ``10:00``, or the moment that it gives to ``2026-12-31 10:00:00``, whose ISO form holds a ``T``.

    Examples
    --------
    >>> texts = ["Call Ana", "2026-12-01", "on", "no", "10:00", "017", "2026-12-31 10:00:00"]
    >>> [reads_alike(text) for text in texts]
    [True, True, False, False, False, False, False]
    """
    try:
        core, *others = _readings(text)
    except (yaml.YAMLError, RuamelError, ValueError):
        return False
    return all(
        (type(other) is type(core) and other == core)
        or (isinstance(other, datetime.date) and other.isoformat() == core)
        for other in others
    )


def writes_plain(text: str) -> bool:
    """Whether the string `text` can be written as a plain scalar: it reads back as the string
    `text` under the reader of `tracking`, and as the same value under every other reader.

    Examples
    --------
    >>> [writes_plain(text) for text in ["Call Ana", "2026-12-01", "on", "a: b", "null"]]
    [True, True, False, False, False]
    """
    try:
        plain = load_yaml(f"- {text}\n") == [text]
    except yaml.YAMLError:
        return False
    return plain and reads_alike(text)


def scalar(text: str) -> str:
    """Write `text` as a YAML scalar that every reader reads back as `text`: plain when possible,
    else in single quotes, or in double quotes when the text holds a character that single quotes
    cannot hold.

    Examples
    --------
    >>> [scalar(text) for text in ["Call Ana", "on", "it's: done", "tab\\there"]]
    ['Call Ana', "'on'", "'it''s: done'", '"tab\\\\there"']
    """
    if writes_plain(text):
        return text
    if text.isprintable():
        return "'" + text.replace("'", "''") + "'"
    return json.dumps(text, ensure_ascii=False)


def unportable_scalars(text: str) -> list[str]:
    """Return the plain scalars of the YAML document `text`, keys and values, that do not read
    alike under every reader, each once, in the order of the document.

    Examples
    --------
    >>> unportable_scalars("events:\\n  - {event: completed, on: 2026-12-01}\\n  - {'on': x}\\n")
    ['on']
    """
    found: dict[str, None] = {}
    pending = [yaml.compose(text, Loader=CoreLoader)]
    while pending:
        node = pending.pop()
        if isinstance(node, yaml.ScalarNode):
            if node.style is None and node.value and not reads_alike(node.value):
                found.setdefault(node.value)
        elif isinstance(node, yaml.MappingNode):
            pending.extend(part for pair in reversed(node.value) for part in reversed(pair))
        elif isinstance(node, yaml.SequenceNode):
            pending.extend(reversed(node.value))
    return list(found)
