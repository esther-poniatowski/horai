"""
Target output of a work package and of a task: the output to which their hours are charged.

The rules read the field `serves`, resolved through the index of the named records from the
repository of the record that states it:

- a work package that names a deliverable or an asset has that output as its target output;
- a work package that names an endeavor record has the standing output that the endeavor names in
  its own `serves`;
- a work package of the overhead has its own management output, which has no record;
- a task of a work package takes the target output of its work package, whatever it states itself;
- a loose task, of a store or of the archive, applies the rules of a work package to its own
  `serves`;
- a record without `serves`, or whose `serves` or endeavor does not resolve to a record, has no
  target output.

A `serves` that resolves to a record of another family, such as a task, gives no target output
either. Each departure from a resolved output carries a mark, which the warnings of `horai check`
read; this module emits no issue.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum

from .formats import Family
from .loader import LoadedPlan
from .placement import task_family, task_repository, work_package_of
from .records.outputs import EndeavorRecord
from .records.work import Overhead, Serves, Task, WorkPackage
from .resolution import Named, NameIndex, Resolution, Status

OUTPUT_FAMILIES = frozenset({Family.DELIVERABLE, Family.ASSET})
"""The families of a record that is a target output."""


@dataclass(frozen=True)
class ManagementOutput:
    """The management output of work for the overhead, which has no record: the output of the work
    package, or of the loose task, that states `serves: overhead`."""

    family: Family
    """The family of the record whose output it is: a work package, a task or an archived task."""
    key: str
    """The identifier of the work package or of the loose task whose output it is."""

    def __str__(self) -> str:
        return f"overhead/{self.key}"


class OutputMark(StrEnum):
    """Why a record that states `serves` has no target output."""

    UNRESOLVED_SERVES = "unresolved-serves"
    """The target of `serves` resolves to an excluded key or to no record."""
    SERVES_OTHER_FAMILY = "serves-other-family"
    """The target of `serves` names a record that is neither an output nor an endeavor record."""
    UNRESOLVED_ENDEAVOR = "unresolved-endeavor"
    """The `serves` of the endeavor record named resolves to an excluded key or to no record."""
    ENDEAVOR_SERVES_OTHER_FAMILY = "endeavor-serves-other-family"
    """The `serves` of the endeavor record named names a record that is not an output."""


@dataclass(frozen=True)
class TargetOutput:
    """The target output of a work package or of a task; `output` is None when it has none."""

    output: Named | ManagementOutput | None
    """The deliverable or the asset, as the index names it, or the management output; None for a
    record without a parent or whose parent does not resolve to an output."""
    mark: OutputMark | None = None
    """For a record that states `serves` and has no target output, why it has none."""
    resolution: Resolution | None = None
    """The resolution of the target that decided the answer: the `serves` of the record, or of the
    endeavor record that it names; None for the overhead and for a record without `serves`."""


def work_package_output(package: WorkPackage, loaded: LoadedPlan, index: NameIndex) -> TargetOutput:
    """Return the target output of a work package.

    Examples
    --------
    >>> from horai.tracking.records.plan import Plan
    >>> package = WorkPackage(key="p", serves=Overhead.OVERHEAD)
    >>> loaded = LoadedPlan(Plan(work_packages={"p": package}), {})
    >>> str(work_package_output(package, loaded, NameIndex(loaded)).output)
    'overhead/p'
    """
    repository = loaded.repository(Family.WORK_PACKAGE, package.key)
    return _output_of(package.serves, Family.WORK_PACKAGE, package.key, repository, index)


def task_output(task: Task, loaded: LoadedPlan, index: NameIndex) -> TargetOutput:
    """Return the target output of a task: that of its work package, or, for a loose task of a
    store or of the archive, the output that its own `serves` gives."""
    package = work_package_of(loaded.plan, task.key)
    if package is not None:
        return work_package_output(package, loaded, index)
    family = task_family(loaded.plan, task.key)
    return _output_of(task.serves, family, task.key, task_repository(loaded, task.key), index)


def _output_of(
    serves: Serves | None, family: Family, key: str, repository: str | None, index: NameIndex
) -> TargetOutput:
    """Apply the rules of the target output to the `serves` of the record `key` of `family`."""
    resolved = index.resolve_serves(serves, repository)
    if resolved is None:
        return TargetOutput(None)
    if isinstance(resolved, Overhead):
        return TargetOutput(ManagementOutput(family, key))
    named = resolved.named
    if (
        resolved.status is Status.FOUND
        and named is not None
        and named.family == Family.ENDEAVOR
        and isinstance(named.record, EndeavorRecord)
    ):
        standing = index.resolve(named.record.serves, named.repository)
        return _output_or_mark(
            standing, OutputMark.UNRESOLVED_ENDEAVOR, OutputMark.ENDEAVOR_SERVES_OTHER_FAMILY
        )
    return _output_or_mark(resolved, OutputMark.UNRESOLVED_SERVES, OutputMark.SERVES_OTHER_FAMILY)


def _output_or_mark(
    resolution: Resolution, unresolved: OutputMark, other_family: OutputMark
) -> TargetOutput:
    """Return the output that a resolution designates, or no output with the mark that applies:
    `unresolved` for an excluded or missing target, `other_family` for a record that is not an
    output."""
    named = resolution.named
    if resolution.status is not Status.FOUND or named is None:
        return TargetOutput(None, unresolved, resolution)
    if named.family not in OUTPUT_FAMILIES:
        return TargetOutput(None, other_family, resolution)
    return TargetOutput(named, None, resolution)
