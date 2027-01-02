"""
Reading and writing of YAML by the rule of the YAML scalars specification of Anagraphe.

The `YAML scalars specification
<https://github.com/esther-poniatowski/anagraphe/blob/main/docs/specification/yaml-scalars.md>`_
owns the rule, and ``anagraphe_read`` implements it. ``load_yaml`` reads a file by the core schema
of YAML 1.2, so a day, an hour and ``no`` stay strings. ``reads_alike`` decides whether a reader of
YAML 1.1 and a reader of YAML 1.2 give one plain scalar the same value. ``scalar`` returns the
written form of a string, so that ``on``, the day of an event, is written ``'on'``. This module
adds the check of ``horai check``, which warns on each plain scalar that the two readers read
apart.
"""

from __future__ import annotations

import yaml
from anagraphe_read import load_yaml, reads_alike, scalar

__all__ = ["load_yaml", "reads_alike", "scalar", "unportable_scalars"]


def unportable_scalars(text: str) -> list[str]:
    """Return the plain scalars of the YAML document `text`, keys and values, that a reader of YAML
    1.1 and a reader of YAML 1.2 read apart, each once, in the order of the document.

    Examples
    --------
    >>> unportable_scalars("events:\\n  - {event: completed, on: 2026-12-01}\\n  - {'on': x}\\n")
    ['on']
    """
    found: dict[str, None] = {}
    # The walk reads the style and the text of each scalar, never its resolved tag, so the safe
    # loader of PyYAML composes the tree.
    pending = [yaml.compose(text, Loader=yaml.SafeLoader)]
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
