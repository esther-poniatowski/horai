"""
Resolution of the root, the configuration file and the folder of a plan.

Hodegos locates the root and the configuration file, as its specification states:
https://github.com/esther-poniatowski/hodegos/blob/main/docs/specification.md

The file ``horai.yml`` lies at one of three places of the root: the root itself, its subfolder
``.config/``, or its subfolder ``config/``. Horai adds one extension: the environment variable
``HORAI_CONFIG`` names a configuration file at any path, so that a path chosen once serves every
command, and the plugin sets it from its settings.

Horai formerly searched ``config/tools/`` as well. A file left there stops the command with an
error, so that the built-in defaults never replace it without a message.

Classes
-------
ConfigurationError
    A wrong command line or configuration, reported with the exit status 2.
Configuration
    The resolved configuration of one run.

Functions
---------
resolve_configuration(root, config, environ, cwd) -> Configuration
    Resolve the root, the configuration file and the folder of the plan.
"""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from typing import Any
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from hodegos import DiscoveryError, ErrorCode, Tool, discover

from .schemas import SchemaSet
from .yaml_loader import load_yaml

TOOL = Tool("horai", ("yml",))
"""Convention of Horai for Hodegos: the file ``horai.yml`` and the variable ``HORAI_ROOT``."""

FORMER_PLACE = Path("config", "tools", TOOL.file_names[0])
"""Place of the configuration below the root that Horai no longer searches."""

CONFIG_SCHEMA = "horai:configuration@1"
CONFIG_VARIABLE = "HORAI_CONFIG"
ACTIONS_FILE = "TODO.yml"


class ConfigurationError(Exception):
    """A wrong command line or configuration, reported with the exit status 2."""


@dataclass(frozen=True)
class Configuration:
    """The resolved configuration of one run.

    Attributes
    ----------
    root : Path
        Folder from which the paths of the configuration are resolved.
    plan : Path
        Folder of the plan.
    timezone : ZoneInfo | None
        Time zone of the agent, or None for the local zone of the machine.
    path : Path | None
        Configuration file read, or None when the built-in defaults apply.
    roots : tuple[Path, ...]
        Folders under which the records of the hierarchy are found by their key `_schema`.
    exclude : tuple[str, ...]
        Patterns of paths, relative to a root, under which no record is sought.
    actions_file : str
        Name of the file in which each folder keeps its actions.
    """

    root: Path
    plan: Path
    timezone: ZoneInfo | None
    path: Path | None
    roots: tuple[Path, ...] = ()
    exclude: tuple[str, ...] = ()
    actions_file: str = ACTIONS_FILE


def _reject_former_place(folders: Iterable[Path]) -> None:
    """Raise on the first of `folders` that holds a file at the former place."""
    for folder in folders:
        path = folder / FORMER_PLACE
        if path.is_file():
            raise ConfigurationError(
                f"{path} is no longer searched: name it with --root {folder} --config {path}, "
                f"or move it to {folder}, to its .config/ or to its config/"
            )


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
        # A stated root is the only folder concerned; otherwise the search climbed from `cwd`.
        stated = root is not None or bool(environ.get(TOOL.variable))
        _reject_former_place((found.root, *(() if stated else found.root.parents)))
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
        If a named file is absent, if two places of the root hold a file, if the only file lies
        at the former place ``config/tools/``, or if the file is invalid.
    """
    resolved_root, path = _locate(root, config, environ, cwd)
    data = _read_config(path)
    return Configuration(
        root=resolved_root,
        plan=_folder(resolved_root / data.get("plan", "."), "folder of the plan"),
        timezone=_timezone(data),
        path=path,
        roots=tuple(
            _folder(resolved_root / entry, "root of the plan") for entry in data.get("roots", ())
        ),
        exclude=tuple(data.get("exclude", ())),
        actions_file=data.get("actions_file", ACTIONS_FILE),
    )
