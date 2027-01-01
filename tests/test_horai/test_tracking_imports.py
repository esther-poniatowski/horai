"""Tests of the direction of the imports: `tracking` imports, of horai, only its own modules.

The decision on tracking and planning places `planning`, the application layer and the command line
above `tracking`, which never imports them. The imports are read from the source of each module with
`ast`, the relative imports resolved, so that a module need not be imported to be checked.
"""

from __future__ import annotations

import ast
import sys
from pathlib import Path

import horai.tracking

ROOT = Path(horai.tracking.__file__).parent
ADMITTED_DISTRIBUTIONS = {
    "anagraphe_read",
    "hodegos",
    "jsonschema",
    "referencing",
    "ruamel",
    "yaml",
}
"""The distributions outside the standard library that `tracking` reads, by their import names:
`anagraphe-read` for the targets and the identities of the repositories, Hodegos for the
configuration, jsonschema and referencing for the schemas, PyYAML for the files, and `ruamel.yaml`
for the writers that keep the layout of a file."""


def _modules() -> list[tuple[str, Path, str]]:
    """Return each module of `horai.tracking` with its file and the package from which its relative
    imports resolve.

    The files are found by their path, so that no module is imported, and a module that fails to
    import is read as well.
    """
    modules = []
    for path in sorted(ROOT.rglob("*.py")):
        parts = ("horai", "tracking", *path.relative_to(ROOT).with_suffix("").parts)
        if parts[-1] == "__init__":
            name = ".".join(parts[:-1])
            modules.append((name, path, name))
        else:
            modules.append((".".join(parts), path, ".".join(parts[:-1])))
    return modules


def _imported_names(path: Path, package: str) -> set[str]:
    """Return the absolute names that one module of `package` imports: each module of an
    `import`, and each name `<module>.<name>` of a `from` import, relative imports resolved."""
    names: set[str] = set()
    for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
        if isinstance(node, ast.Import):
            names.update(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            module = node.module or ""
            if node.level:
                parts = package.split(".")
                base = ".".join(parts[: len(parts) - node.level + 1])
                module = f"{base}.{module}" if module else base
            names.update(f"{module}.{alias.name}" for alias in node.names)
    return names


def _within(name: str, package: str) -> bool:
    """Whether the imported name `name` lies in `package` or is `package` itself."""
    return name == package or name.startswith(f"{package}.")


def test_every_module_of_tracking_is_read() -> None:
    """The walk reaches the modules of each subpackage, so that no module escapes the tests."""
    names = {name for name, _, _ in _modules()}
    assert {
        "horai.tracking.loader",
        "horai.tracking.records.work",
        "horai.tracking.checks.clock",
        "horai.tracking.io.clock_writer",
    } <= names


def test_tracking_imports_no_module_of_horai_outside_tracking() -> None:
    """Among the modules of horai, each module of `tracking` imports only modules of
    `horai.tracking`."""
    offending = {
        name: foreign
        for name, path, package in _modules()
        if (
            foreign := {
                imported
                for imported in _imported_names(path, package)
                if _within(imported, "horai") and not _within(imported, "horai.tracking")
            }
        )
    }
    assert not offending


def test_tracking_imports_only_the_admitted_distributions() -> None:
    """Outside horai, `tracking` imports only the standard library and the admitted
    distributions."""
    offending = {
        name: foreign
        for name, path, package in _modules()
        if (
            foreign := {
                imported
                for imported in _imported_names(path, package)
                if not _within(imported, "horai")
                and imported.partition(".")[0] not in sys.stdlib_module_names
                and imported.partition(".")[0] not in ADMITTED_DISTRIBUTIONS
            }
        )
    }
    assert not offending
