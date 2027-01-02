"""
Writing of the capture files whose list `entries` holds one line of text per entry.

The inbox receives the work that arises during a block, one line of authored text per entry. An
entry is appended as one line to the list `entries` of the file, in the form of the clock entries,
so that the rest of the file, comments included, is left as written. The text is written by
`scalar` as the item of a block list: plain when a reader of YAML 1.1 and a reader of YAML 1.2 read
the plain form alike, a day or a moment included, and quoted otherwise, such as a text that holds
``: `` or `` #``, starts with ``- `` or ``{``, or reads as a boolean or a null. A comma stays plain,
since the item lies in no flow collection.
"""

from __future__ import annotations

from pathlib import Path

from ..formats import CENTRAL_FILES, INBOX
from .schemas import SchemaSet
from .writing import InvalidResultError, append_entry
from .yaml_loader import scalar

INBOX_PLACE = next(place for place, schema_id in CENTRAL_FILES.items() if schema_id == INBOX)
"""The place of the inbox in the central folder of a plan."""


def append_text_entry(
    path: Path, schema_id: str, text: str, *, schemas: SchemaSet | None = None
) -> None:
    """Append `text` as one line to the list `entries` of the capture file `path`, of the format
    `schema_id`, and create the file with its key `_schema` when it is absent.

    Raises
    ------
    InvalidResultError
        If `text` is empty or holds a line break, since an entry is one line of text, or if the
        result fails the schema `schema_id`.
    LayoutError
        If the list `entries` is not the last key of the file, or if the entry would not read back
        as `text`.
    FileChangedError
        If the file changed between its read and the rename, or was created meanwhile.
    """
    if not text or "\n" in text or "\r" in text:
        raise InvalidResultError(f"{path}: an entry is one line of text, not {text!r}")
    path.parent.mkdir(parents=True, exist_ok=True)
    append_entry(
        path,
        f"_schema: {schema_id}\nentries:\n",
        f"  - {scalar(text, flow=False)}\n",
        SchemaSet.load() if schemas is None else schemas,
        expected=text,
    )


def append_inbox_entry(plan_folder: Path, text: str, *, schemas: SchemaSet | None = None) -> Path:
    """Append `text` to the inbox of the plan whose central folder is `plan_folder`, and return the
    path of the inbox. The errors are those of `append_text_entry`."""
    path = plan_folder / INBOX_PLACE
    append_text_entry(path, INBOX, text, schemas=schemas)
    return path
