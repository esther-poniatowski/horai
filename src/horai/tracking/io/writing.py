"""
The steps that every writer of horai shares: the refusals, the validation and the replacement.

A writer reads the bytes of its file once, builds the new content from those bytes, parses that
content back with the YAML reader of `tracking`, and validates it against the schema that its key
`_schema` names, since the schema alone states the rules across the fields of a record. The new
content then replaces the file through a temporary file in the same folder and a rename, and the
temporary file is removed on every failure.

Immediately before the rename, the writer reads the file again, and refuses to write when its bytes
differ from the bytes first read, or when a file absent at the first read now exists. No lock
excludes a text editor, so an edit saved between that second read and the rename is still lost;
the guard narrows the window of a lost edit to that interval, and does not close it.

The writers of the lists `entries`, the clock logs and the capture files, append one line of text
to the list, which is the last key of the file, so that the rest of the file, comments included, is
left as written.
"""

from __future__ import annotations

import os
import re
import tempfile
from pathlib import Path
from typing import Any

import yaml

from .schemas import SchemaSet
from .yaml_loader import load_yaml

_EMPTY_LIST = re.compile(r"^entries:\s*\[\s*\]\s*$", re.MULTILINE)
_TOP_KEY = re.compile(r"^[A-Za-z_][\w-]*:", re.MULTILINE)
_NOT_GIVEN = object()
"""The expected entry of a call of `append_entry` that states none."""


class WriteRefused(Exception):
    """A write that a writer refuses, leaving the file unchanged; each message names the file."""


class FileChangedError(WriteRefused):
    """A file changed since the writer read it, or created since the writer found it absent."""


class InvalidResultError(WriteRefused):
    """A new content that fails the schema named by its key `_schema`."""


class RecordNotFoundError(WriteRefused):
    """A file that does not hold the record named by its family and its key."""


class LayoutError(WriteRefused):
    """A file whose layout the writer cannot keep, or whose shape forbids the change."""


def read_original(path: Path) -> bytes | None:
    """Return the bytes of `path`, or None when no file lies there."""
    try:
        return path.read_bytes()
    except FileNotFoundError:
        return None


def validate(path: Path, text: str, schemas: SchemaSet) -> Any:
    """Parse `text` with the YAML reader of `tracking`, validate it against the schema that its key
    `_schema` names, and return the parsed content.

    Raises
    ------
    InvalidResultError
        If the text does not parse, names no schema of horai, or fails that schema.
    """
    try:
        data = load_yaml(text)
    except yaml.YAMLError as error:
        raise InvalidResultError(f"{path}: the new content does not parse: {error}") from error
    schema_id = data.get("_schema") if isinstance(data, dict) else None
    if schema_id not in schemas.types():
        raise InvalidResultError(f"{path}: the new content names no schema of horai in _schema")
    problems = list(schemas.errors(schema_id, data))
    if problems:
        raise InvalidResultError(
            f"{path}: the new content fails the schema {schema_id}: " + "; ".join(problems)
        )
    return data


def _write_temporary(descriptor: int, text: str) -> None:
    """Write `text` in UTF-8 to the temporary file open at `descriptor`, and close it."""
    with os.fdopen(descriptor, "wb") as handle:
        handle.write(text.encode("utf-8"))


def _new_file_mode() -> int:
    """Return the permissions that the process gives to a file that it creates: read and write for
    every class of user, less the umask of the process.

    The umask has no reader of its own, so the function sets it and restores it at once; a thread
    that creates a file in that interval would create it without the umask.
    """
    umask = os.umask(0)
    os.umask(umask)
    return 0o666 & ~umask


def replace_file(path: Path, original: bytes | None, text: str) -> None:
    """Replace `path` by `text` through a temporary file in the same folder and a rename.

    The temporary file takes the permissions of the file that it replaces, or, for a new file, the
    permissions that the umask of the process gives to a file that it creates, since `mkstemp`
    creates its temporary file readable by its owner alone. Immediately before the
    rename, the file is read again and compared with `original`, the bytes first read, or None
    when the file was absent. An edit saved between that read and the rename is not detected.

    Raises
    ------
    FileChangedError
        If the file changed or was removed since its first read, or exists although it was
        absent. The file is left unchanged, and the temporary file is removed.
    """
    descriptor, temporary = tempfile.mkstemp(
        dir=path.parent, prefix=f".{path.name}.", suffix=".tmp"
    )
    try:
        _write_temporary(descriptor, text)
        if original is None:
            os.chmod(temporary, _new_file_mode())
        else:
            try:
                os.chmod(temporary, path.stat().st_mode & 0o7777)
            except FileNotFoundError as error:
                raise FileChangedError(
                    f"{path}: the file was removed since it was read; nothing written"
                ) from error
        if read_original(path) != original:
            state = "was created" if original is None else "changed"
            raise FileChangedError(f"{path}: the file {state} since it was read; nothing written")
        os.replace(temporary, path)
    except BaseException:
        Path(temporary).unlink(missing_ok=True)
        raise


def _decode(path: Path, original: bytes, refusal: type[WriteRefused]) -> str:
    """Return the bytes of a file decoded from UTF-8, or raise `refusal`."""
    try:
        return original.decode("utf-8")
    except UnicodeDecodeError as error:
        raise refusal(f"{path}: the file is not UTF-8 text") from error


def _entries(path: Path, text: str, refusal: type[WriteRefused]) -> list[Any]:
    """Return the list `entries` of `text`, empty when absent, or raise `refusal` when the text
    does not parse as a mapping."""
    try:
        data = load_yaml(text)
    except yaml.YAMLError as error:
        raise refusal(f"{path}: the file does not parse: {error}") from error
    if data is None:
        return []
    if not isinstance(data, dict):
        raise refusal(f"{path}: the file does not hold a mapping")
    entries = data.get("entries")
    return entries if isinstance(entries, list) else []


def append_entry(  # pylint: disable=too-many-arguments
    path: Path,
    header: str,
    line: str,
    schemas: SchemaSet,
    *,
    refusal: type[WriteRefused] = LayoutError,
    expected: Any = _NOT_GIVEN,
) -> None:
    """Append `line` to the list `entries` of `path`, which must be the last key of the file.

    An absent file is created with `header`, which ends with the key `entries`. An empty flow list
    `entries: []` becomes a block list. The new content must parse back with one more entry, equal
    to `expected` when it is given, and must pass its schema before it replaces the file.

    Raises
    ------
    WriteRefused
        An instance of `refusal` when the list `entries` is not the last key of the file, or when
        the result does not read back with one more entry equal to `expected`;
        `InvalidResultError` when the result fails its schema; `FileChangedError` when the file
        changed since its read.
    """
    original = read_original(path)
    if original is None:
        text, before = header, 0
    else:
        text = _decode(path, original, refusal)
        before = len(_entries(path, text, refusal))
        text = _EMPTY_LIST.sub("entries:", text)
        keys = _TOP_KEY.findall(text)
        if not keys or keys[-1] != "entries:":
            raise refusal(f"{path}: the list entries must be the last key of the file")
        if not text.endswith("\n"):
            text += "\n"
    text += line
    after = _entries(path, text, refusal)
    if len(after) != before + 1 or (expected is not _NOT_GIVEN and after[-1] != expected):
        raise refusal(f"{path}: the entry would not be read back as a new entry of the list")
    validate(path, text, schemas)
    replace_file(path, original, text)
