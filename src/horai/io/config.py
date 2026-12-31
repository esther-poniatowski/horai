"""
Resolution of the root, the configuration file and the folder of a plan.

Hodegos locates the root and the configuration file, as its specification states:
https://github.com/esther-poniatowski/hodegos/blob/main/docs/specification.md

The file ``horai.yml`` lies at one of three places of the root: the root itself, its subfolder
``.config/``, or its subfolder ``config/``. Horai adds one extension: the environment variable
``HORAI_CONFIG`` names a configuration file at any path, so that a path chosen once serves every
command, and the plugin sets it from its settings.

The relative paths written in the file resolve from the root, wherever the file lies. A
configuration that states no root reads the root of the plan as its one root. A root of the records
missing on the machine, such as a repository not cloned there, is kept and marked missing, so that
each loader reports it and loads the other roots.
"""

from __future__ import annotations

import os
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from fnmatch import fnmatch
from typing import Any
from pathlib import Path, PurePath
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from hodegos import DiscoveryError, ErrorCode, Tool, discover

from ..issues import Issue, Severity
from .schemas import SchemaSet
from .yaml_loader import load_yaml

TOOL = Tool("horai", ("yml",))
"""Convention of Horai for Hodegos: the file ``horai.yml`` and the variable ``HORAI_ROOT``."""

CONFIG_SCHEMA = "horai:configuration@1"
CONFIG_VARIABLE = "HORAI_CONFIG"
ACTIONS_FILE = "TODO.yml"
DEFAULT_ROOTS = (".",)
"""The roots of a configuration that states no key `roots`: the root of the plan alone."""


class ConfigurationError(Exception):
    """A wrong command line or configuration, reported with the exit status 2."""


@dataclass(frozen=True)
class RecordRoot:
    """A folder under which the records of the plan are found by their key `_schema`."""

    path: Path
    """The folder, resolved from the root of the plan."""
    exclude: tuple[str, ...] = ()
    """Patterns of paths, relative to this folder, under which no record is sought, in addition to
    the global list `exclude` of the configuration."""
    missing: bool = False
    """Whether the folder is absent on this machine, such as a repository not cloned there."""


@dataclass(frozen=True)
class Configuration:
    """The resolved configuration of one run."""

    root: Path
    """Folder from which the paths of the configuration are resolved."""
    plan: Path
    """Folder of the plan."""
    timezone: ZoneInfo | None
    """Time zone of the agent, or None for the local zone of the machine."""
    path: Path | None
    """Configuration file read, or None when the built-in defaults apply."""
    record_roots: tuple[RecordRoot, ...] = ()
    """Folders under which the records are found by their key `_schema`, in the order of the
    configuration, the missing ones included; the root of the plan alone when the configuration
    states no root."""
    exclude: tuple[str, ...] = ()
    """Patterns of paths, relative to each root, under which no record is sought."""
    actions_file: str = ACTIONS_FILE
    """Name of the file in which each folder keeps its actions."""


def is_excluded(relative: PurePath, patterns: Sequence[str]) -> bool:
    """Whether a file lies under a path that the patterns `exclude` of a configuration exclude.

    `relative` is the path of the file relative to a root. A pattern without a slash matches a
    folder name at any depth, as in `.gitignore`; a pattern with a slash matches a path from the
    root. The result depends on the folders of the file alone, never on its name.

    Examples
    --------
    >>> is_excluded(PurePath("projects/x/archive/a.yml"), ["archive"])
    True
    >>> is_excluded(PurePath("utils/scripts/tests/a.yml"), ["utils/scripts/tests"])
    True
    >>> is_excluded(PurePath("conferences/a.yml"), ["archive"])
    False
    """
    folders = relative.parts[:-1]
    posix = relative.as_posix()
    for pattern in patterns:
        bare = pattern.strip("/")
        if "/" not in bare:
            if any(fnmatch(part, bare) for part in folders):
                return True
        elif fnmatch(posix, pattern.rstrip("/") + "/*"):
            return True
    return False


def missing_root_issues(roots: Sequence[RecordRoot], base: Path) -> list[Issue]:
    """Return one warning `root/missing` for each root absent on the machine.

    The path of each warning is the path of the root relative to `base`, the root of the plan.

    Examples
    --------
    >>> roots = [RecordRoot(Path("/p/a")), RecordRoot(Path("/b"), missing=True)]
    >>> issues = missing_root_issues(roots, Path("/p"))
    >>> [(issue.rule, issue.path, issue.severity.value) for issue in issues]
    [('root/missing', '../b', 'warning')]
    """
    message = "the root is missing on this machine; the other roots are loaded"
    return [
        Issue("root/missing", message, os.path.relpath(root.path, base), "", Severity.WARNING)
        for root in roots
        if root.missing
    ]


def _locate(
    root: Path | None, config: Path | None, environ: Mapping[str, str], cwd: Path
) -> tuple[Path, Path | None]:
    """Return the root and the configuration file, or None when the built-in defaults apply."""
    source = "--config"
    if config is None and environ.get(CONFIG_VARIABLE):
        config, source = Path(environ[CONFIG_VARIABLE]), CONFIG_VARIABLE
    try:
        found = discover(TOOL, root=root, config=config, cwd=cwd, environ=environ)
    except DiscoveryError as error:
        if config is not None and error.code is ErrorCode.MISSING_CONFIG:
            raise ConfigurationError(
                f"configuration file not found: {cwd / config}, named by {source}"
            ) from error
        raise ConfigurationError(str(error)) from error
    if found.configuration is None:
        return found.root.resolve(), None
    return found.root.resolve(), found.configuration.path


def _read_config(path: Path | None) -> dict[str, Any]:
    """Read and validate the configuration file; without one, the built-in defaults apply."""
    if path is None:
        return {}
    data = load_yaml(path.read_text(encoding="utf-8")) or {}
    if not isinstance(data, dict) or data.get("_schema") != CONFIG_SCHEMA:
        raise ConfigurationError(f"{path}: the key _schema must hold {CONFIG_SCHEMA}")
    problems = list(SchemaSet.load().errors(CONFIG_SCHEMA, data))
    if problems:
        raise ConfigurationError(f"{path}: " + "; ".join(problems))
    return data


def _timezone(data: dict[str, Any]) -> ZoneInfo | None:
    """Return the configured time zone, or None for the local zone."""
    if "timezone" not in data:
        return None
    zone = data["timezone"]
    try:
        return ZoneInfo(zone)
    except ZoneInfoNotFoundError as error:
        raise ConfigurationError(f"unknown time zone: {zone}") from error


def _folder(path: Path, what: str) -> Path:
    """Return `path` resolved, or raise when it is not a folder."""
    resolved = path.resolve()
    if not resolved.is_dir():
        raise ConfigurationError(f"{what} not found: {resolved}")
    return resolved


def _record_root(entry: str | Mapping[str, Any], base: Path) -> RecordRoot:
    """Return one entry of `roots`, a path or a mapping `{path, exclude}`, resolved from `base`.

    A folder absent on the machine is kept and marked missing; a path that names a file is an
    error.
    """
    written, exclude = (
        (entry, ()) if isinstance(entry, str) else (entry["path"], entry.get("exclude", ()))
    )
    resolved = (base / written).resolve()
    if resolved.exists() and not resolved.is_dir():
        raise ConfigurationError(f"root of the plan is not a folder: {resolved}")
    return RecordRoot(resolved, tuple(exclude), missing=not resolved.exists())


def resolve_configuration(
    root: Path | None,
    config: Path | None,
    environ: Mapping[str, str],
    cwd: Path,
) -> Configuration:
    """Resolve the root, the configuration file and the folder of the plan.

    Parameters
    ----------
    root : Path | None
        Value of the option ``--root``.
    config : Path | None
        Value of the option ``--config``.
    environ : Mapping[str, str]
        Environment variables, read for ``HORAI_ROOT`` and ``HORAI_CONFIG``.
    cwd : Path
        Current folder.

    Returns
    -------
    Configuration
        The resolved configuration.

    Raises
    ------
    ConfigurationError
        If a named file is absent, if two places of the root hold a file, if the file is invalid,
        if the folder of the plan is absent, or if a root names a file. A root absent on the machine
        is no error: it is kept, marked missing. A configuration without the key `roots` has the
        root of the plan as its one root, and an empty list `roots` fails the schema.
    """
    resolved_root, path = _locate(root, config, environ, cwd)
    data = _read_config(path)
    return Configuration(
        root=resolved_root,
        plan=_folder(resolved_root / data.get("plan", "."), "folder of the plan"),
        timezone=_timezone(data),
        path=path,
        record_roots=tuple(
            _record_root(entry, resolved_root) for entry in data.get("roots", DEFAULT_ROOTS)
        ),
        exclude=tuple(data.get("exclude", ())),
        actions_file=data.get("actions_file", ACTIONS_FILE),
    )
