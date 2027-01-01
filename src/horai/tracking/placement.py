"""
Placement of a task in a loaded plan: its work package, its family and the repository of its file.

A task lies in a work package, among the loose tasks of a store, or in the archive. The computed
values of `tracking` read that placement to find the parent of a task and the repository from which
its targets resolve.
"""

from __future__ import annotations

from .formats import Family
from .loader import LoadedPlan
from .records.plan import Plan
from .records.work import Task, WorkPackage


def plan_tasks(plan: Plan) -> tuple[Task, ...]:
    """Return every task of a plan: the loose tasks, the tasks of the work packages and the tasks
    of the archive.

    Examples
    --------
    >>> plan = Plan(tasks={"t": Task(key="t")}, archive={"a": Task(key="a")})
    >>> [task.key for task in plan_tasks(plan)]
    ['t', 'a']
    """
    return (
        *plan.tasks.values(),
        *(task for package in plan.work_packages.values() for task in package.tasks.values()),
        *plan.archive.values(),
    )


def work_package_of(plan: Plan, task_key: str) -> WorkPackage | None:
    """Return the work package that holds the task `task_key`, or None for a loose task.

    Examples
    --------
    >>> plan = Plan(work_packages={"p": WorkPackage(key="p", tasks={"t": Task(key="t")})})
    >>> work_package_of(plan, "t").key, work_package_of(plan, "other")
    ('p', None)
    """
    for package in plan.work_packages.values():
        if task_key in package.tasks:
            return package
    return None


def task_family(plan: Plan, task_key: str) -> Family:
    """Return the family of a task: `archived-task` for a task of the archive, `task` otherwise.

    Examples
    --------
    >>> task_family(Plan(archive={"a": Task(key="a")}), "a")
    <Family.ARCHIVED_TASK: 'archived-task'>
    """
    return Family.ARCHIVED_TASK if task_key in plan.archive else Family.TASK


def task_repository(loaded: LoadedPlan, task_key: str) -> str | None:
    """Return the repository of the file that holds a task; None when the plan records no origin
    for it, or when that repository has no identity."""
    return loaded.repository(task_family(loaded.plan, task_key), task_key)
