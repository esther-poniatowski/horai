"""Tests of the computed values of `tracking` on plan A, loaded from its files, so that each
target resolves from the repository of the file that states it."""

from __future__ import annotations

import shutil
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import pytest

from horai.tracking.checks import check_tracking
from horai.tracking.io.config import resolve_configuration
from horai.tracking.io.schemas import SchemaSet
from horai.tracking.issues import Issue, Severity
from horai.tracking.formats import Family
from horai.tracking.loader import LoadedPlan, load_plan
from horai.tracking.performers import acknowledgement, assignee, author
from horai.tracking.placement import plan_tasks
from horai.tracking.readiness import readiness, waiting
from horai.tracking.records.events import Acknowledgement, EventName, Performer
from horai.tracking.resolution import NameIndex
from horai.tracking.status import (
    MemberStatus,
    default_period_starts,
    member_status,
    record_status,
    task_status,
)
from horai.tracking.target_output import ManagementOutput, task_output, work_package_output
from horai.tracking.time_spent import RecordRef, TimeSpent

FIXTURE = Path(__file__).parents[1] / "fixtures" / "plans" / "tracking"
DAY = date(2026, 12, 31)
H = timedelta(hours=1)
PARIS = timezone(timedelta(hours=1))


@pytest.fixture(name="loaded", scope="module")
def fixture_loaded(tmp_path_factory: pytest.TempPathFactory, schemas: SchemaSet) -> LoadedPlan:
    """Plan A, copied beside an empty folder `repo1`, the second root of its configuration."""
    base = tmp_path_factory.mktemp("plan-a")
    root = base / "tracking"
    shutil.copytree(FIXTURE, root)
    (base / "repo1").mkdir()
    plan, _ = load_plan(resolve_configuration(root, None, {}, root), schemas)
    return plan


def test_status_of_the_records_of_plan_a(loaded: LoadedPlan) -> None:
    """The status of each record is the name of its last event."""
    plan = loaded.plan
    starts = default_period_starts(plan_tasks(plan), DAY)
    assert task_status(plan.tasks["week-planning"], starts, DAY).value is EventName.REOPENED
    assert task_status(plan.tasks["review-code"], starts, DAY).value is EventName.DROPPED
    assert record_status(plan.work_packages["horai-schemas"]).value is EventName.COMMITTED
    assert record_status(plan.deliverables["horai"]).value is EventName.RESUMED
    assert task_status(plan.archive["old-reading"], starts, DAY).value is EventName.CREATED
    reviewer = plan.members["reviewer"]
    assert member_status(reviewer, datetime(2026, 12, 31, tzinfo=PARIS)) is MemberStatus.LEFT
    coder = plan.members["coder"]
    assert member_status(coder, datetime(2026, 12, 31, tzinfo=PARIS)) is MemberStatus.ACTIVE


def test_readiness_and_waiting_of_plan_a(loaded: LoadedPlan) -> None:
    """The blocking entries of a task are its own, then those of its work package, each resolved
    from the repository of the file that states it; two runs agree."""
    index = NameIndex(loaded)
    starts = default_period_starts(plan_tasks(loaded.plan), DAY)
    write_common = loaded.plan.work_packages["horai-schemas"].tasks["write-common"]
    first = readiness(write_common, loaded, index, starts, DAY)
    assert [(entry.dependency.on.id, entry.work_package) for entry in first.blocking] == [
        ("conditional-form", None),
        ("dataset-release", "horai-schemas"),
    ]
    assert first == readiness(write_common, loaded, index, starts, DAY)
    request_data = loaded.plan.tasks["request-data"]
    blocking = readiness(request_data, loaded, index, starts, DAY).blocking
    assert [entry.dependency.on.id for entry in blocking] == ["horai-schemas"]
    assert not waiting(request_data, loaded, index, DAY).waiting
    assert waiting(request_data, loaded, index, date(2026, 12, 21)).waiting


def test_target_output_of_plan_a(loaded: LoadedPlan) -> None:
    """The work package on the endeavor of the first release charges the standing deliverable
    `horai`, and so do its tasks; the week planning charges its management output."""
    index = NameIndex(loaded)
    package = loaded.plan.work_packages["horai-schemas"]
    found = work_package_output(package, loaded, index).output
    assert found is not None and not isinstance(found, ManagementOutput)
    assert (found.family, found.key) == (Family.DELIVERABLE, "horai")
    task = task_output(package.tasks["write-common"], loaded, index).output
    assert task == found
    overhead = task_output(loaded.plan.tasks["week-planning"], loaded, index).output
    assert overhead == ManagementOutput(Family.TASK, "week-planning")


def test_time_spent_of_plan_a(loaded: LoadedPlan) -> None:
    """The work package `horai-schemas` consumes the time of `write-common` and its own, charged
    to `horai`; two runs agree."""
    time = TimeSpent(loaded, NameIndex(loaded))
    assert time.consumed(loaded.plan.work_packages["horai-schemas"]) == 2.5 * H
    assert time.by_output() == {RecordRef(Family.DELIVERABLE, "horai"): 2.5 * H}
    assert not time.unresolved()
    again = TimeSpent(loaded, NameIndex(loaded))
    assert (again.by_task(), again.by_day()) == (time.by_task(), time.by_day())


def test_performers_of_plan_a(loaded: LoadedPlan) -> None:
    """`write-common` was delegated to the coder, then back to the user; `choose-dialect` was
    created by the coder and acknowledged by the user."""
    tasks = loaded.plan.work_packages["horai-schemas"].tasks
    assert author(tasks["write-common"]).is_user
    assert assignee(tasks["write-common"]).is_user
    assert author(tasks["choose-dialect"]) == Performer(member="coder")
    assert assignee(tasks["choose-dialect"]) == Performer(member="coder")
    assert acknowledgement(tasks["choose-dialect"]) is Acknowledgement.UNDERSTOOD
    fit_model = loaded.plan.work_packages["ctx-exploration"].tasks["fit-model"]
    assert assignee(fit_model) == Performer(party="colleague-b")


def test_check_of_plan_a(loaded: LoadedPlan) -> None:
    """Plan A draws two warnings and no error; the issues of the loader come first; two runs
    give the same list."""
    moment = datetime(2026, 12, 31, 12, tzinfo=PARIS)
    found = check_tracking(loaded, [], DAY, moment)
    assert [(issue.rule, issue.path, issue.record, issue.severity) for issue in found] == [
        ("reference/unresolved", "plan/TODO.yml", "fit-model", Severity.WARNING),
        ("status/completion-due", "plan/TODO.yml", "ctx-exploration", Severity.WARNING),
    ]
    loader = [Issue("root/missing", "the root is missing", "../repo2", "", Severity.WARNING)]
    with_loader = check_tracking(loaded, loader, DAY, moment)
    assert with_loader == [*loader, *found]
    assert with_loader == check_tracking(loaded, loader, DAY, moment)
