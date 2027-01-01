"""Tests of the target output of a work package and of a task."""

from __future__ import annotations


import pytest
from anagraphe_read import Target

from horai.tracking.formats import Family
from horai.tracking.loader import LoadedPlan
from horai.tracking.records.outputs import Asset, Deliverable, EndeavorRecord
from horai.tracking.records.plan import Plan
from horai.tracking.records.work import Overhead, Serves, Task, WorkPackage
from horai.tracking.resolution import NameIndex, Status
from horai.tracking.target_output import (
    ManagementOutput,
    OutputMark,
    TargetOutput,
    task_output,
    work_package_output,
)


def _package(key: str, serves: Serves | None, *tasks: Task) -> WorkPackage:
    return WorkPackage(key=key, output="Result", serves=serves, tasks={t.key: t for t in tasks})


INNER = Task(key="inner-task", action="Act", serves=Target(id="tool"))
PLAN = Plan(
    deliverables={
        "article": Deliverable(id="article", title="Article", type="article"),
        "library": Deliverable(id="library", title="Library", type="software", completes=False),
    },
    assets={"tool": Asset(id="tool", title="Tool", type="tool")},
    endeavors={
        "release": EndeavorRecord(id="release", title="Release", serves=Target(id="library")),
        "lost-release": EndeavorRecord(
            id="lost-release", title="Release", serves=Target(id="absent-output")
        ),
        "odd-release": EndeavorRecord(
            id="odd-release", title="Release", serves=Target(id="loose-task")
        ),
    },
    work_packages={
        "on-article": _package("on-article", Target(id="article"), INNER),
        "on-tool": _package("on-tool", Target(id="tool")),
        "on-release": _package("on-release", Target(id="release")),
        "on-overhead": _package("on-overhead", Overhead.OVERHEAD),
        "without-parent": _package(
            "without-parent", None, Task(key="orphan-task", action="Follow up")
        ),
        "on-absent": _package("on-absent", Target(id="absent-output")),
        "on-lost-release": _package("on-lost-release", Target(id="lost-release")),
    },
    tasks={
        "loose-task": Task(key="loose-task", action="Act", serves=Target(id="article")),
        "overhead-task": Task(key="overhead-task", action="Plan", serves=Overhead.OVERHEAD),
        "release-task": Task(key="release-task", action="Act", serves=Target(id="release")),
        "free-task": Task(key="free-task", action="Act"),
        "on-a-task": Task(key="on-a-task", action="Act", serves=Target(id="loose-task")),
        "odd-task": Task(key="odd-task", action="Act", serves=Target(id="odd-release")),
    },
    archive={
        "archived-task": Task(key="archived-task", action="Act", serves=Overhead.OVERHEAD),
    },
)
LOADED = LoadedPlan(PLAN, {})
INDEX = NameIndex(LOADED)


def _key(answer: TargetOutput) -> tuple[str, str] | ManagementOutput | None:
    """Return the family and the key of the output found, or the management output."""
    output = answer.output
    if output is None or isinstance(output, ManagementOutput):
        return output
    return output.family, output.key


@pytest.mark.parametrize(
    ("package", "expected"),
    [
        ("on-article", (Family.DELIVERABLE, "article")),
        ("on-tool", (Family.ASSET, "tool")),
        ("on-release", (Family.DELIVERABLE, "library")),
        ("on-overhead", ManagementOutput(Family.WORK_PACKAGE, "on-overhead")),
        ("without-parent", None),
    ],
)
def test_target_output_of_each_kind_of_work_package(
    package: str, expected: tuple[str, str] | ManagementOutput | None
) -> None:
    """A work package charges its output, the standing output of its endeavor, or its management
    output; without a parent it has none."""
    answer = work_package_output(PLAN.work_packages[package], LOADED, INDEX)
    assert _key(answer) == expected
    assert answer.mark is None


@pytest.mark.parametrize(
    ("task", "expected"),
    [
        ("loose-task", (Family.DELIVERABLE, "article")),
        ("release-task", (Family.DELIVERABLE, "library")),
        ("overhead-task", ManagementOutput(Family.TASK, "overhead-task")),
        ("archived-task", ManagementOutput(Family.ARCHIVED_TASK, "archived-task")),
        ("free-task", None),
    ],
)
def test_target_output_of_a_loose_task(
    task: str, expected: tuple[str, str] | ManagementOutput | None
) -> None:
    """A loose task applies the rules of a work package to its own `serves`."""
    record = PLAN.tasks.get(task) or PLAN.archive[task]
    assert _key(task_output(record, LOADED, INDEX)) == expected


def test_task_of_a_work_package_takes_its_target_output() -> None:
    """A task of a work package takes the output of its work package, not of its own `serves`."""
    assert _key(task_output(INNER, LOADED, INDEX)) == (Family.DELIVERABLE, "article")


def test_task_in_a_work_package_without_parent_has_none() -> None:
    """A task of a work package without a parent has no target output."""
    orphan = PLAN.work_packages["without-parent"].tasks["orphan-task"]
    assert task_output(orphan, LOADED, INDEX) == TargetOutput(None)


def test_unresolved_serves_has_no_target_output() -> None:
    """A `serves` that resolves to no record gives none, marked, for the tasks of the work package
    too."""
    answer = work_package_output(PLAN.work_packages["on-absent"], LOADED, INDEX)
    assert (answer.output, answer.mark) == (None, OutputMark.UNRESOLVED_SERVES)
    assert answer.resolution is not None and answer.resolution.status is Status.MISSING


def test_endeavor_whose_serves_does_not_resolve_gives_none() -> None:
    """An endeavor record whose own `serves` resolves to no record gives no target output."""
    answer = work_package_output(PLAN.work_packages["on-lost-release"], LOADED, INDEX)
    assert (answer.output, answer.mark) == (None, OutputMark.UNRESOLVED_ENDEAVOR)


def test_serves_of_another_family_gives_none() -> None:
    """A `serves` that names a task, directly or through an endeavor, gives none, marked."""
    direct = task_output(PLAN.tasks["on-a-task"], LOADED, INDEX)
    assert (direct.output, direct.mark) == (None, OutputMark.SERVES_OTHER_FAMILY)
    through = task_output(PLAN.tasks["odd-task"], LOADED, INDEX)
    assert (through.output, through.mark) == (None, OutputMark.ENDEAVOR_SERVES_OTHER_FAMILY)
