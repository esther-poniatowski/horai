"""
Loading of the files of a plan into the records of `tracking`.

The loader reads the central folder at the places of the file layout, then finds every other file
of the central folder and of the roots of the configuration by its key `_schema`. A file of a
format of `tracking` becomes its records. A file of a format of `planning` or of a retired format
draws a warning that names the file and its format, and is not read. Any other format of the owner
`horai` is an error, and its file is not read, so that a mistyped identifier never hides a record of
`tracking`. Outside the places of the central folder, a file is read only when its first key is
`_schema` with a value of the owner `horai`; any other file is skipped.

A defect of one file excludes that file alone, and every defect is an issue that names its file.
A defect located in one entry of a keyed mapping, such as a task of a store or a party, excludes
that entry alone, and the other entries of the file load. When several records hold one key, every
holder is excluded, so that no key resolves to a holder chosen by the order of the files. The
families that a logical target can name, `NAMED`, share one space of keys, so that a task and a
wait of one key exclude each other; every other family holds its keys apart. The loader records the
key of every record that it excludes.
The loader records, for each record, the file that holds it and the identity of the repository of
that file. It keeps every logical target as written; the resolution of the targets comes later.
"""

from __future__ import annotations

import os
import re
from collections.abc import Callable, Iterable, Iterator, Mapping, Sequence
from dataclasses import dataclass, replace
from enum import StrEnum
from functools import cache
from importlib.resources import files
from pathlib import Path, PurePath
from types import MappingProxyType
from typing import Any

import yaml
from anagraphe_read import ConfigurationError as RepositoryError
from anagraphe_read import open_repository

from .io.config import CONFIG_SCHEMA, Configuration, is_excluded, missing_root_issues
from .io.schemas import SchemaSet
from .io.yaml_loader import load_yaml
from .issues import Issue, Severity
from .records.actors import Member, Party
from .records.captures import Ideas, Inbox
from .records.clock import ClockLog
from .records.outputs import Asset, Deliverable, EndeavorRecord
from .records.plan import Plan
from .records.work import Task, Wait, WorkPackage

RECORD_SUFFIXES = (".yml", ".yaml")
"""Suffixes of the files in which the records are sought."""

ACTIONS = "horai:actions@1"
DELIVERABLE = "horai:deliverable@1"
ASSET = "horai:asset@1"
ENDEAVOR = "horai:endeavor@1"
CLOCK_LOG = "horai:clock-log@1"
PARTIES = "horai:parties@1"
TEAM = "horai:team@1"
INBOX = "horai:inbox@1"
IDEAS = "horai:ideas@1"
ARCHIVE = "horai:archive@1"

CENTRAL_FILES: Mapping[str, str] = MappingProxyType(
    {
        "settings/parties.yml": PARTIES,
        "settings/team.yml": TEAM,
        "capture/inbox.yml": INBOX,
        "capture/ideas.yml": IDEAS,
        "capture/archive.yml": ARCHIVE,
    }
)
"""The files of a fixed name of the central folder, each read under that name alone."""

CENTRAL_FOLDERS: Mapping[str, str] = MappingProxyType(
    {
        "plan/deliverables": DELIVERABLE,
        "plan/assets": ASSET,
        "plan/endeavors": ENDEAVOR,
        "log/clock": CLOCK_LOG,
    }
)
"""The folders of the central folder whose files hold one format each."""

DISTRIBUTED = frozenset({ACTIONS, DELIVERABLE, ASSET, ENDEAVOR})
"""The formats of the records of the hierarchy, which may lie in any folder under the roots."""

_HEADER_LINE = re.compile(r"\s*(#.*)?|%.*|---(\s+#.*)?")
"""A line before the first key of a file: blank, a comment, a directive or the marker `---`."""
_SCHEMA_KEY = re.compile(r"_schema:\s*['\"]?horai:")
_MONTH = re.compile(r"^\d{4}-\d{2}$")
_ANY_FILE = "any.yml"
"""A file name that stands for every file of a folder, since an exclusion depends on its folders
alone."""


class Family(StrEnum):
    """The family of a record, which together with its key names the record in a plan."""

    WORK_PACKAGE = "work-package"
    TASK = "task"
    """A task of a work package or a loose task of a store."""
    WAIT = "wait"
    ARCHIVED_TASK = "archived-task"
    DELIVERABLE = "deliverable"
    ASSET = "asset"
    ENDEAVOR = "endeavor"
    PARTY = "party"
    MEMBER = "member"
    INBOX = "inbox"
    IDEAS = "ideas"
    CLOCK_LOG = "clock-log"
    """A clock log, keyed by its month."""
    INTERMEDIATE_OUTPUT = "intermediate-output"
    """An intermediate output, keyed by the `id` of the field `creates` of its producing task; it
    has no record of its own."""


NAMED = frozenset(
    {
        Family.WORK_PACKAGE,
        Family.TASK,
        Family.WAIT,
        Family.ARCHIVED_TASK,
        Family.DELIVERABLE,
        Family.ASSET,
        Family.ENDEAVOR,
        Family.INTERMEDIATE_OUTPUT,
    }
)
"""The families of `tracking` that a logical target can name, which share one space of keys, by the
rule on duplicate identifiers. The members, the parties and the milestones of a roadmap stay
outside, since a field names them through their map or their roadmap."""


KEYED: Mapping[str, Mapping[str, Family]] = MappingProxyType(
    {
        ACTIONS: MappingProxyType(
            {"work_packages": Family.WORK_PACKAGE, "tasks": Family.TASK, "waits": Family.WAIT}
        ),
        ARCHIVE: MappingProxyType({"tasks": Family.ARCHIVED_TASK}),
        PARTIES: MappingProxyType({"parties": Family.PARTY}),
        TEAM: MappingProxyType({"members": Family.MEMBER}),
    }
)
"""The keyed mappings at the top of each format, each with the family of its entries, whose invalid
entries are excluded alone.

The tasks of a work package belong to the entry of their work package, so that a defect of one of
them excludes the whole work package.
"""


@dataclass(frozen=True)
class Origin:
    """Where a record lies: its file and the repository of that file."""

    path: str
    """The file that holds the record, relative to the root of the plan, as an issue names it."""
    repository: str | None
    """The identifier of the repository that holds the file, as `anagraphe-read` derives it; None
    when that repository has no identity."""


@dataclass(frozen=True)
class LoadedPlan:
    """The records of `tracking` of a plan, with the origin of each record.

    The key of an origin is the family of the record and its key: the key of an entry of a store or
    of the settings, the field `id` of a record of output, the `id` of the field `creates` of an
    intermediate output, the month of a clock log, and the empty string for the inbox and the ideas
    file.
    """

    plan: Plan
    """The records of the valid files."""
    origins: Mapping[tuple[Family, str], Origin]
    """The origin of each record of `plan`, and of each intermediate output that a task of `plan`
    creates, which lies in the file of that task."""
    excluded: frozenset[tuple[Family, str]] = frozenset()
    """The family and the key of each record that the loader excluded: an invalid entry, an entry or
    a file whose value cannot be read, an invalid file of a known format whose records state their
    keys, and every holder of a key or of a file name that several holders share, valid or not, and
    the intermediate output of an excluded task. A reference to one of these keys designates an
    excluded record, not a missing one, and no key of this set names a record of `plan` in its
    family, nor an intermediate output of `origins`."""

    def repository(self, family: Family, key: str = "") -> str | None:
        """Return the identifier of the repository that holds a record, or None.

        Examples
        --------
        >>> loaded = LoadedPlan(Plan(), {(Family.WAIT, "w"): Origin("plan/TODO.yml", "vault")})
        >>> loaded.repository(Family.WAIT, "w"), loaded.repository(Family.TASK, "w")
        ('vault', None)
        """
        origin = self.origins.get((family, key))
        return None if origin is None else origin.repository


@cache
def formats_not_read() -> Mapping[str, str]:
    """Return the formats of `planning` and the retired formats, each with its group.

    The list is the data file ``formats-not-read.yml`` of the package. Each format maps to
    ``planning`` or to ``retired``.

    Examples
    --------
    >>> formats_not_read()["horai:domain-profile@1"], formats_not_read()["horai:profile@1"]
    ('planning', 'retired')
    """
    text = files("horai").joinpath("data", "formats-not-read.yml").read_text(encoding="utf-8")
    data = load_yaml(text)
    return MappingProxyType(
        {identifier: group for group, identifiers in data.items() for identifier in identifiers}
    )


def _declares_horai(lines: Iterable[str]) -> bool:
    """Whether the first key of a file is `_schema` with a value of the owner `horai`.

    The blank lines, the comment lines, the directives `%` and the marker `---` before the first
    key are skipped, whatever their number and their length.

    Examples
    --------
    >>> _declares_horai(["# Tasks", "", "%YAML 1.2", "---", "_schema: horai:actions@1"])
    True
    >>> _declares_horai(["title: Notes", "_schema: horai:actions@1"])
    False
    >>> _declares_horai(["_schema: other:record@1"]), _declares_horai(["# only a comment"])
    (False, False)
    """
    for line in lines:
        text = line.rstrip()
        if _HEADER_LINE.fullmatch(text) is None:
            return _SCHEMA_KEY.match(text) is not None
    return False


def _walk(base: Path, patterns: Sequence[str] = ()) -> Iterator[Path]:
    """Yield the files under `base` that may hold a record, outside the hidden folders.

    A folder is not entered when `patterns` exclude the files that it holds: an exclusion depends on
    the folders of a file alone, so that every file below that folder is excluded as well.
    """
    for folder, subfolders, entries in os.walk(base):
        relative = PurePath(folder).relative_to(base)
        subfolders[:] = sorted(
            name
            for name in subfolders
            if not name.startswith(".") and not is_excluded(relative / name / _ANY_FILE, patterns)
        )
        for entry in sorted(entries):
            if entry.endswith(RECORD_SUFFIXES):
                yield Path(folder, entry)


class _Repositories:  # pylint: disable=too-few-public-methods  # one cache, one query
    """The identities of the repositories that hold the files of a plan, each derived once."""

    def __init__(self, roots: Sequence[Path], central: Path, base: Path) -> None:
        self._roots = sorted(roots, key=lambda root: len(root.parts), reverse=True)
        self._central = central
        self._base = base
        self._tops: dict[Path, Path | None] = {}
        self._identities: dict[Path, str | None] = {}
        self.issues: list[Issue] = []

    def of(self, path: Path) -> str | None:
        """Return the identifier of the repository of the file `path`.

        The repository is the nearest folder at or above the file that holds `.git`, else the
        innermost root that holds the file, else the central folder.
        """
        top = self._top(path.parent)
        if top is None:
            top = next((root for root in self._roots if path.is_relative_to(root)), self._central)
        if top not in self._identities:
            self._identities[top] = self._identity(top)
        return self._identities[top]

    def _top(self, folder: Path) -> Path | None:
        """Return the nearest folder at or above `folder` that holds `.git`, or None."""
        chain: list[Path] = []
        current = folder
        while True:
            if current in self._tops:
                found = self._tops[current]
                break
            chain.append(current)
            if (current / ".git").exists():
                found = current
                break
            if current.parent == current:
                found = None
                break
            current = current.parent
        for item in chain:
            self._tops[item] = found
        return found

    def _identity(self, top: Path) -> str | None:
        """Derive the identity of the repository at `top` through `anagraphe-read`."""
        where = os.path.relpath(top, self._base)
        try:
            identifier = open_repository(top).identity.id
        except RepositoryError as error:
            message = f"the identity of the repository cannot be derived: {error}"
            self.issues.append(Issue("repository/identity", message, where))
            return None
        if identifier is None:
            message = (
                "the repository has no identity: neither its remote origin nor the name of its "
                "folder is a repository identifier, so its records name no repository"
            )
            self.issues.append(Issue("repository/identity", message, where, "", Severity.WARNING))
        return identifier


class _Loading:  # pylint: disable=too-many-instance-attributes
    """The state of one loading: the records built so far, their origins and the issues."""

    def __init__(self, configuration: Configuration, schemas: SchemaSet) -> None:
        self.configuration = configuration
        self.schemas = schemas
        self.tracked = frozenset(schemas.types())
        self.issues: list[Issue] = []
        self.loaded: set[Path] = set()
        self.named: dict[tuple[str, Path, str], list[str]] = {}
        self.keys: dict[str, frozenset[tuple[Family, str]]] = {}
        self.candidates: list[tuple[Family, str, Any, Origin]] = []
        self.excluded: set[tuple[Family, str]] = set()
        self.invalid: list[tuple[Family, str, str]] = []
        self.origins: dict[tuple[Family, str], Origin] = {}
        self.records: dict[Family, dict[str, Any]] = {family: {} for family in Family}
        self.roots = [root for root in configuration.record_roots if not root.missing]
        self.repositories = _Repositories(
            [root.path for root in self.roots], configuration.plan, configuration.root
        )

    def relative(self, path: Path) -> str:
        """Return `path` relative to the root of the plan, as an issue names it."""
        return os.path.relpath(path, self.configuration.root)

    def skipped(self, path: Path) -> bool:
        """Whether a file lies under an excluded path of a root that holds it.

        A file of the central folder that no root holds follows the global list `exclude`, read
        from the central folder.
        """
        exclude = self.configuration.exclude
        holding = [root for root in self.roots if path.is_relative_to(root.path)]
        if not holding:
            return is_excluded(path.relative_to(self.configuration.plan), exclude)
        return any(
            is_excluded(path.relative_to(root.path), (*exclude, *root.exclude)) for root in holding
        )

    # --- Reading -------------------------------------------------------------------------------

    def parse(self, path: Path) -> dict[str, Any] | None:
        """Parse one file into a mapping, or report why it cannot be read."""
        self.loaded.add(path)
        relative = self.relative(path)
        try:
            data = load_yaml(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, yaml.YAMLError) as error:
            message = f"cannot be read as YAML: {error}"
            self.issues.append(Issue("file/unreadable", message, relative))
            return None
        if not isinstance(data, dict):
            self.issues.append(Issue("file/not-a-record", "the file must hold a mapping", relative))
            return None
        return data

    def expected(self, path: Path, schema_id: str) -> None:
        """Read a file at a place of the central folder, which holds the format `schema_id`."""
        data = self.parse(path)
        if data is None:
            return
        if data.get("_schema") != schema_id:
            found = data.get("_schema", "nothing")
            message = f"the key _schema must hold {schema_id}, not {found}"
            self.issues.append(Issue("schema/type", message, self.relative(path)))
            return
        self.validated(path, schema_id, data)

    def found(self, path: Path) -> None:
        """Read a file whose first key is `_schema` of the owner `horai`, and classify it by its
        format."""
        try:
            with path.open(encoding="utf-8") as stream:
                declared = _declares_horai(stream)
        except (OSError, UnicodeDecodeError):
            return
        if not declared:
            return
        data = self.parse(path)
        if data is None:
            return
        schema_id = data.get("_schema")
        relative = self.relative(path)
        if not isinstance(schema_id, str) or not schema_id.startswith("horai:"):
            return
        if schema_id == CONFIG_SCHEMA:
            return
        if schema_id in DISTRIBUTED:
            self.validated(path, schema_id, data)
        elif schema_id in self.tracked:
            place = _central_place(schema_id)
            message = f"a record {schema_id} belongs to the central folder of the plan, at {place}"
            self.issues.append(Issue("placement/central", message, relative))
        elif schema_id in formats_not_read():
            self.issues.append(_not_read(schema_id, relative))
        else:
            message = (
                f"the format {schema_id} is unknown to this version of horai; the file is not read"
            )
            self.issues.append(Issue("schema/unknown", message, relative))

    def validated(self, path: Path, schema_id: str, data: dict[str, Any]) -> None:
        """Validate a file of a format of `tracking`, then store its records.

        The keys that the file states are recorded as excluded when the whole file is excluded.
        """
        relative = self.relative(path)
        self.named.setdefault((schema_id, path.parent, path.stem), []).append(relative)
        self.keys[relative] = _keys(schema_id, data)
        messages = list(self.schemas.errors(schema_id, data))
        if messages:
            kept = self.valid_entries(relative, schema_id, data, messages)
            if kept is None:
                self.exclude(self.keys[relative], relative)
                return
            data = kept
        elif schema_id == CLOCK_LOG:
            problems = _month_issues(path, relative, data)
            if problems:
                self.issues += problems
                self.exclude(self.keys[relative], relative)
                return
        if schema_id == ACTIONS and path.name != self.configuration.actions_file:
            name = self.configuration.actions_file
            message = f"a store of actions must be named {name}, the name of every store"
            self.issues.append(Issue("identifier/actions-file", message, relative))
        origin = Origin(relative, self.repositories.of(path))
        try:
            self.store(schema_id, data, origin)
        except ValueError as error:
            message = f"a value cannot be read: {error}"
            self.issues.append(Issue("file/invalid-value", message, relative))
            self.exclude(self.keys[relative], relative)

    def valid_entries(
        self, relative: str, schema_id: str, data: dict[str, Any], messages: list[str]
    ) -> dict[str, Any] | None:
        """Return the content of an invalid file without its invalid entries, or None when the file
        is excluded whole.

        The file without the entries of its keyed mappings is validated first: an error there lies
        outside every entry, and excludes the whole file. Each entry is then validated alone in that
        frame, so that an entry is located by its key, also for a key that is not a slug, and each
        invalid entry draws one issue. When no entry fails alone, or when the valid entries together
        still fail, the errors lie across entries, and the whole file is excluded.
        """
        names = [name for name in KEYED.get(schema_id, {}) if isinstance(data.get(name), dict)]
        frame = {**data, **{name: {} for name in names}}
        kept: dict[str, Any] = dict(frame)
        excluded: list[Issue] = []
        keys: list[tuple[Family, str]] = []
        if names and not any(True for _ in self.schemas.errors(schema_id, frame)):
            for name in names:
                kept[name] = {}
                for key, entry in data[name].items():
                    alone = list(self.schemas.errors(schema_id, {**frame, name: {key: entry}}))
                    if alone:
                        message = f"the entry {name}/{key} is not loaded: " + "; ".join(alone)
                        excluded.append(Issue("schema/invalid", message, relative, str(key)))
                        keys += _entry_keys(KEYED[schema_id][name], key, entry)
                    else:
                        kept[name][key] = entry
        if not excluded or any(True for _ in self.schemas.errors(schema_id, kept)):
            self.issues += [Issue("schema/invalid", message, relative) for message in messages]
            return None
        self.issues += excluded
        self.exclude(keys, relative)
        return kept

    # --- Records --------------------------------------------------------------------------------

    def store(self, schema_id: str, data: Mapping[str, Any], origin: Origin) -> None:
        """Build the records of one valid file as candidates, which `resolve` admits once every
        file is read.

        A value that cannot be read in an entry of a keyed mapping excludes that entry alone;
        elsewhere it excludes the whole file.
        """
        if schema_id in KEYED:
            for name, family in KEYED[schema_id].items():
                for key, record in self.entries(data, name, family, origin).items():
                    self.candidates.append((family, key, record, origin))
            return
        if schema_id in _OUTPUTS:
            family, builder = _OUTPUTS[schema_id]
            record = builder(data)
            self.candidates.append((family, record.id, record, origin))
        elif schema_id == INBOX:
            self.candidates.append((Family.INBOX, "", Inbox.from_data(data), origin))
        elif schema_id == IDEAS:
            self.candidates.append((Family.IDEAS, "", Ideas.from_data(data), origin))
        else:  # CLOCK_LOG, the one format of `tracking` left
            log = ClockLog.from_data(data)
            self.candidates.append((Family.CLOCK_LOG, log.month, log, origin))

    def entries(
        self, data: Mapping[str, Any], name: str, family: Family, origin: Origin
    ) -> dict[str, Any]:
        """Build each entry of the keyed mapping `name`, and exclude alone an entry whose value
        cannot be read."""
        built: dict[str, Any] = {}
        for key, entry in data.get(name, {}).items():
            try:
                built[key] = _BUILDERS[family](key, entry)
            except ValueError as error:
                message = f"a value of the entry {name}/{key} cannot be read: {error}"
                self.issues.append(Issue("file/invalid-value", message, origin.path, str(key)))
                self.exclude(_entry_keys(family, key, entry), origin.path)
        return built

    def exclude(self, keys: Iterable[tuple[Family, str]], relative: str) -> None:
        """Record the keys of the invalid entries or records of the file `relative` as excluded,
        and as held by that file, so that a valid record of the same key is excluded as well."""
        for family, key in keys:
            self.excluded.add((family, key))
            self.invalid.append((family, key, relative))

    def resolve(self) -> None:
        """Exclude every holder of a file name or of a key that several holders share, then admit
        the other records with their origins.

        Two files of one format and one name in one folder, such as `a.yml` and `a.yaml`, are both
        excluded, and each draws one error. An entry, a record of output and an intermediate output
        hold their key whether they are valid or not. The families of `NAMED` share one space of
        keys, and every other family holds its keys apart. Every holder of a key that several hold
        in one space is excluded, a task of a work package included. Each file of a valid holder
        draws one error, unless it already drew one for its name; an invalid holder keeps the issue
        of its defect. An intermediate output is admitted with its producing task; the output of an
        excluded task is excluded, and a task whose output is excluded stays loaded.
        """
        shared = self.shared_names()
        duplicates = self.duplicates(shared)
        self.excluded.update(duplicates)
        for family, key, record, origin in self.candidates:
            if origin.path in shared or (family, key) in duplicates:
                self.excluded.update(_held_below(family, record))
                continue
            if family is Family.WORK_PACKAGE:
                tasks = {
                    task: value
                    for task, value in record.tasks.items()
                    if (Family.TASK, task) not in duplicates
                }
                for task, value in record.tasks.items():
                    if task not in tasks:
                        self.excluded.update(_held_below(Family.TASK, value))
                if len(tasks) != len(record.tasks):
                    record = replace(record, tasks=MappingProxyType(tasks))
                self.origins.update({(Family.TASK, task): origin for task in tasks})
                for value in tasks.values():
                    self.admit_output(value, origin, duplicates)
            elif family in (Family.TASK, Family.ARCHIVED_TASK):
                self.admit_output(record, origin, duplicates)
            self.origins[(family, key)] = origin
            self.records[family][key] = record

    def duplicates(self, shared: set[str]) -> set[tuple[Family, str]]:
        """Report the key of each space that several holders share, once for each file of a valid
        holder outside the files of `shared`, and return the family and the key of every holder."""
        holders, valid = self.holders()
        invalid = _invalid_only(holders, valid)
        spaces: dict[tuple[Family | None, str], list[tuple[Family, str]]] = {}
        for family, key in holders:
            spaces.setdefault(_space(family, key), []).append((family, key))
        duplicates: set[tuple[Family, str]] = set()
        for (_, key), held in spaces.items():
            if sum(len(holders[name]) for name in held) < 2:
                continue
            duplicates.update(held)
            listed = ", ".join(
                f"{family} in {path}"
                for source in (valid, invalid)
                for family, _ in held
                for path in source.get((family, key), [])
            )
            message = f"the identifier {key} is held by each of: {listed}; none of them is loaded"
            reported = {path for name in held for path in valid.get(name, []) if path not in shared}
            self.issues += [
                Issue("identifier/duplicate", message, path, key)
                for path in _ordered(reported, holders, held)
            ]
        return duplicates

    def admit_output(self, task: Task, origin: Origin, duplicates: set[tuple[Family, str]]) -> None:
        """Admit the intermediate output of an admitted task, at the origin of that task, unless
        its key is a duplicate."""
        output = _output_key(task)
        if output is not None and output not in duplicates:
            self.origins[output] = origin

    def holders(
        self,
    ) -> tuple[dict[tuple[Family, str], list[str]], dict[tuple[Family, str], list[str]]]:
        """Return the files of the holders of each key, valid or not, and those of its valid
        holders alone; a task holds the key of its intermediate output as well."""
        holders: dict[tuple[Family, str], list[str]] = {}
        valid: dict[tuple[Family, str], list[str]] = {}
        for family, key, record, origin in self.candidates:
            for name in [(family, key), *_held_below(family, record)]:
                holders.setdefault(name, []).append(origin.path)
                valid.setdefault(name, []).append(origin.path)
        for family, key, relative in self.invalid:
            holders.setdefault((family, key), []).append(relative)
        return holders, valid

    def shared_names(self) -> set[str]:
        """Report each file whose format and name another file holds in its folder, such as `a.yml`
        beside `a.yaml`, record its keys as excluded, and return these files."""
        shared: set[str] = set()
        for (schema_id, _, stem), paths in self.named.items():
            if len(paths) < 2:
                continue
            listed = ", ".join(paths)
            message = (
                f"the files {listed} of the format {schema_id} share the name {stem} in one "
                "folder; none of them is loaded, and all but one must be renamed"
            )
            for path in paths:
                self.issues.append(Issue("identifier/duplicate", message, path))
                self.excluded.update(self.keys[path])
            shared.update(paths)
        return shared

    def plan(self) -> Plan:
        """Return the plan of the records admitted."""
        records = self.records
        inbox = records[Family.INBOX].get("", Inbox())
        ideas = records[Family.IDEAS].get("", Ideas())
        return Plan(
            work_packages=records[Family.WORK_PACKAGE],
            tasks=records[Family.TASK],
            waits=records[Family.WAIT],
            archive=records[Family.ARCHIVED_TASK],
            deliverables=records[Family.DELIVERABLE],
            assets=records[Family.ASSET],
            endeavors=records[Family.ENDEAVOR],
            parties=records[Family.PARTY],
            members=records[Family.MEMBER],
            inbox=inbox,
            ideas=ideas,
            clock_logs=tuple(records[Family.CLOCK_LOG].values()),
        )


_OUTPUTS: Mapping[str, tuple[Family, Any]] = MappingProxyType(
    {
        DELIVERABLE: (Family.DELIVERABLE, Deliverable.from_data),
        ASSET: (Family.ASSET, Asset.from_data),
        ENDEAVOR: (Family.ENDEAVOR, EndeavorRecord.from_data),
    }
)

_BUILDERS: Mapping[Family, Callable[[str, Any], Any]] = MappingProxyType(
    {
        Family.WORK_PACKAGE: WorkPackage.from_data,
        Family.TASK: Task.from_data,
        Family.WAIT: Wait.from_data,
        Family.ARCHIVED_TASK: Task.from_data,
        Family.PARTY: Party.from_data,
        Family.MEMBER: Member.from_data,
    }
)
"""The builder of the entries of each family of a keyed mapping."""

_KEY_FIELDS: Mapping[str, tuple[Family, str]] = MappingProxyType(
    {
        DELIVERABLE: (Family.DELIVERABLE, "id"),
        ASSET: (Family.ASSET, "id"),
        ENDEAVOR: (Family.ENDEAVOR, "id"),
        CLOCK_LOG: (Family.CLOCK_LOG, "month"),
    }
)
"""The family of the one record of each format whose field states its key."""


def _entry_keys(family: Family, key: Any, entry: Any) -> list[tuple[Family, str]]:
    """Return the key of one entry of a keyed mapping, valid or not, with the keys of the tasks of a
    work package and the key of the intermediate output that a task creates.

    Examples
    --------
    >>> _entry_keys(Family.TASK, "t", {"creates": {"type": "note", "name": "N", "id": "n"}})
    [(<Family.TASK: 'task'>, 't'), (<Family.INTERMEDIATE_OUTPUT: 'intermediate-output'>, 'n')]
    >>> _entry_keys(Family.WAIT, "w", {"creates": {"id": "n"}})
    [(<Family.WAIT: 'wait'>, 'w')]
    """
    keys = [(family, str(key))]
    if not isinstance(entry, dict):
        return keys
    if family in (Family.TASK, Family.ARCHIVED_TASK):
        creates = entry.get("creates")
        if isinstance(creates, dict) and isinstance(creates.get("id"), str):
            keys.append((Family.INTERMEDIATE_OUTPUT, creates["id"]))
    tasks = entry.get("tasks") if family is Family.WORK_PACKAGE else None
    if isinstance(tasks, dict):
        for task, value in tasks.items():
            keys += _entry_keys(Family.TASK, task, value)
    return keys


def _output_key(task: Task) -> tuple[Family, str] | None:
    """Return the family and the key of the intermediate output that a task creates, or None."""
    if task.creates is None or task.creates.id is None:
        return None
    return (Family.INTERMEDIATE_OUTPUT, task.creates.id)


def _held_below(family: Family, record: Any) -> list[tuple[Family, str]]:
    """Return the keys that a built record holds beside its own: the tasks of a work package with
    their intermediate outputs, or the intermediate output of a task."""
    if family is Family.WORK_PACKAGE:
        below: list[tuple[Family, str]] = []
        for key, task in record.tasks.items():
            below.append((Family.TASK, key))
            below += _held_below(Family.TASK, task)
        return below
    if family in (Family.TASK, Family.ARCHIVED_TASK):
        output = _output_key(record)
        return [] if output is None else [output]
    return []


def _space(family: Family, key: str) -> tuple[Family | None, str]:
    """Return the space of keys of a holder: one space for the families of `NAMED`, and one space
    per family otherwise.

    Examples
    --------
    >>> _space(Family.TASK, "k") == _space(Family.WAIT, "k"), _space(Family.PARTY, "k")
    (True, (<Family.PARTY: 'party'>, 'k'))
    """
    return (None, key) if family in NAMED else (family, key)


def _invalid_only(
    holders: Mapping[tuple[Family, str], list[str]], valid: Mapping[tuple[Family, str], list[str]]
) -> dict[tuple[Family, str], list[str]]:
    """Return, for each key, the files of its invalid holders alone."""
    invalid: dict[tuple[Family, str], list[str]] = {}
    for name, paths in holders.items():
        remaining = list(valid.get(name, []))
        for path in paths:
            if path in remaining:
                remaining.remove(path)
            else:
                invalid.setdefault(name, []).append(path)
    return invalid


def _ordered(
    reported: set[str],
    holders: Mapping[tuple[Family, str], list[str]],
    held: Sequence[tuple[Family, str]],
) -> list[str]:
    """Return the files `reported` of the holders `held` of one key in the order of loading."""
    order = [path for name in held for path in holders[name]]
    return sorted(reported, key=order.index)


def _keys(schema_id: str, data: Mapping[str, Any]) -> frozenset[tuple[Family, str]]:
    """Return the family and the key of each record that a file of `tracking` states, valid or not.

    Examples
    --------
    >>> sorted(_keys(ASSET, {"id": "notebook"})), sorted(_keys(ASSET, {"title": "No id"}))
    ([(<Family.ASSET: 'asset'>, 'notebook')], [])
    >>> sorted(_keys(ACTIONS, {"work_packages": {"wp": {"tasks": {"t": {}}}}, "waits": "bad"}))
    [(<Family.TASK: 'task'>, 't'), (<Family.WORK_PACKAGE: 'work-package'>, 'wp')]
    """
    if schema_id in _KEY_FIELDS:
        family, field = _KEY_FIELDS[schema_id]
        value = data.get(field)
        return frozenset({(family, value)} if isinstance(value, str) else ())
    if schema_id in (INBOX, IDEAS):
        return frozenset({(Family.INBOX if schema_id == INBOX else Family.IDEAS, "")})
    return frozenset(
        held
        for name, family in KEYED.get(schema_id, {}).items()
        if isinstance(data.get(name), dict)
        for key, entry in data[name].items()
        for held in _entry_keys(family, key, entry)
    )


def _central_place(schema_id: str) -> str:
    """Return the place of the central folder that holds the format `schema_id`."""
    for place, identifier in (*CENTRAL_FILES.items(), *CENTRAL_FOLDERS.items()):
        if identifier == schema_id:
            return place
    return "its place in the file layout"


def _not_read(schema_id: str, relative: str) -> Issue:
    """Return the warning on a file of `planning` or of a retired format."""
    if formats_not_read()[schema_id] == "planning":
        message = f"the format {schema_id} belongs to planning, which this release does not read"
    else:
        message = f"the format {schema_id} is retired; this release does not read the file"
    return Issue("schema/not-read", message, relative, "", Severity.WARNING)


def _month_issues(path: Path, relative: str, data: Mapping[str, Any]) -> list[Issue]:
    """Check that a file of a month is named by the month that it states."""
    month = data.get("month")
    if _MONTH.match(path.stem) and month == path.stem:
        return []
    message = f"a file of a month must be named by its month {month}"
    return [Issue("identifier/month", message, relative)]


def load_plan(configuration: Configuration, schemas: SchemaSet) -> tuple[LoadedPlan, list[Issue]]:
    """Load the records of `tracking` from the central folder and from every root of a plan.

    Parameters
    ----------
    configuration : Configuration
        The resolved configuration: the central folder, the roots with their exclusions, the
        global exclusions and the name of the stores of actions.
    schemas : SchemaSet
        Validators of the formats.

    Returns
    -------
    tuple[LoadedPlan, list[Issue]]
        The records of the valid files, with the origin of each record and the keys of the
        excluded records, and the issues: a warning for each missing root and for each file of a
        format not read, an error for each file that cannot be read, that names an unknown format
        of horai or that fails its schema, and for each holder of a shared key.
    """
    loading = _Loading(configuration, schemas)
    loading.issues += missing_root_issues(configuration.record_roots, configuration.root)
    central = configuration.plan
    places = {**CENTRAL_FILES, f"plan/{configuration.actions_file}": ACTIONS}
    for relative, schema_id in places.items():
        if (central / relative).is_file():
            loading.expected(central / relative, schema_id)
    for relative, schema_id in CENTRAL_FOLDERS.items():
        folder = central / relative
        if folder.is_dir():
            for path in sorted(folder.iterdir()):
                if path.is_file() and path.name.endswith(RECORD_SUFFIXES):
                    loading.expected(path, schema_id)
    walks = [_walk(central)] + [
        _walk(root.path, (*configuration.exclude, *root.exclude)) for root in loading.roots
    ]
    for walk in walks:
        for path in walk:
            if path not in loading.loaded and not loading.skipped(path):
                loading.found(path)
    loading.resolve()
    loading.issues += loading.repositories.issues
    loaded = LoadedPlan(
        loading.plan(), MappingProxyType(loading.origins), frozenset(loading.excluded)
    )
    return loaded, loading.issues


def clock_repository(configuration: Configuration) -> str | None:
    """Return the identifier of the repository of the clock logs of a plan, from which the target of
    a clock entry resolves; None when that repository has no identity.

    The repository is derived as `load_plan` derives it for each clock log, also before the folder
    of the clock logs holds a file. An identity that cannot be derived gives None, and `load_plan`
    reports it.
    """
    place = next(place for place, schema_id in CENTRAL_FOLDERS.items() if schema_id == CLOCK_LOG)
    roots = [root.path for root in configuration.record_roots if not root.missing]
    repositories = _Repositories(roots, configuration.plan, configuration.root)
    return repositories.of(configuration.plan / place / _ANY_FILE)
