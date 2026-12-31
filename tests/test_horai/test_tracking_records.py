"""Tests of the records of `tracking`, built from the files of the fixture plan of tracking."""

from __future__ import annotations

import ast
import pkgutil
import shutil
import sys
from collections.abc import Mapping
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any

import pytest
from anagraphe_read import Target

import horai.tracking
from horai.io.yaml_loader import load_yaml
from horai.tracking.records.actors import Member, Party, PartyRef, Relation
from horai.tracking.records.captures import Ideas, Inbox
from horai.tracking.records.clock import ClockEvent, ClockLog
from horai.tracking.records.events import Acknowledgement, EventName, Performer
from horai.tracking.records.outputs import Asset, Deliverable, EndeavorRecord
from horai.tracking.records.plan import Plan
from horai.tracking.records.work import (
    Bound,
    IndicatorCriterion,
    OutputToCreate,
    Overhead,
    Strictness,
    Task,
    Wait,
    WorkPackage,
)

FIXTURE = Path(__file__).parents[1] / "fixtures" / "plans" / "tracking"
ADMITTED_IMPORTS = {
    "horai.domain.time",
    "horai.issues",
    "horai.io.config",
    "horai.io.yaml_loader",
    "horai.io.schemas",
}
ADMITTED_DISTRIBUTIONS = {"anagraphe_read", "yaml"}
PARIS = timezone(timedelta(hours=1))


def _read(relative: str) -> dict[str, Any]:
    data = load_yaml((FIXTURE / relative).read_text(encoding="utf-8"))
    assert isinstance(data, dict)
    return data


def _files_of(schema: str) -> list[Path]:
    return sorted(
        path
        for path in FIXTURE.rglob("*.yml")
        if _read(str(path.relative_to(FIXTURE))).get("_schema") == schema
    )


def _keyed(entries: Mapping[str, Mapping[str, Any]], build: Any) -> dict[str, Any]:
    return {key: build(key, data) for key, data in entries.items()}


def _build_plan() -> Plan:
    """Build the plan of the fixture from every file, chosen by its `_schema`."""
    stores = [_read(str(path.relative_to(FIXTURE))) for path in _files_of("horai:actions@1")]
    outputs: dict[str, dict[str, Any]] = {"deliverable": {}, "asset": {}, "endeavor": {}}
    builders = {"deliverable": Deliverable, "asset": Asset, "endeavor": EndeavorRecord}
    for kind, records in outputs.items():
        for path in _files_of(f"horai:{kind}@1"):
            record = builders[kind].from_data(_read(str(path.relative_to(FIXTURE))))
            records[record.id] = record
    return Plan(
        work_packages={
            key: WorkPackage.from_data(key, data)
            for store in stores
            for key, data in store.get("work_packages", {}).items()
        },
        tasks={
            key: Task.from_data(key, data)
            for store in stores
            for key, data in store.get("tasks", {}).items()
        },
        waits={
            key: Wait.from_data(key, data)
            for store in stores
            for key, data in store.get("waits", {}).items()
        },
        archive=_keyed(_read("capture/archive.yml")["tasks"], Task.from_data),
        deliverables=outputs["deliverable"],
        assets=outputs["asset"],
        endeavors=outputs["endeavor"],
        parties=_keyed(_read("settings/parties.yml")["parties"], Party.from_data),
        members=_keyed(_read("settings/team.yml")["members"], Member.from_data),
        inbox=Inbox.from_data(_read("capture/inbox.yml")),
        ideas=Ideas.from_data(_read("capture/ideas.yml")),
        clock_logs=tuple(
            ClockLog.from_data(_read(str(path.relative_to(FIXTURE))))
            for path in _files_of("horai:clock-log@1")
        ),
    )


@pytest.fixture(name="plan", scope="module")
def fixture_plan() -> Plan:
    """The records of the fixture plan of tracking."""
    return _build_plan()


def test_counts_of_records_equal_the_entries_of_the_files(plan: Plan) -> None:
    """Each family holds one record per entry or file of the fixture."""
    store = _read("plan/TODO.yml")
    assert len(plan.work_packages) == len(store["work_packages"])
    assert {key: len(package.tasks) for key, package in plan.work_packages.items()} == {
        key: len(data["tasks"]) for key, data in store["work_packages"].items()
    }
    assert len(plan.tasks) == len(store["tasks"])
    assert len(plan.waits) == len(store["waits"])
    assert len(plan.archive) == len(_read("capture/archive.yml")["tasks"])
    assert len(plan.deliverables) == len(_files_of("horai:deliverable@1"))
    assert len(plan.assets) == len(_files_of("horai:asset@1"))
    assert len(plan.endeavors) == len(_files_of("horai:endeavor@1"))
    assert len(plan.parties) == len(_read("settings/parties.yml")["parties"])
    assert len(plan.members) == len(_read("settings/team.yml")["members"])
    assert len(plan.inbox.entries) == len(_read("capture/inbox.yml")["entries"])
    assert len(plan.ideas.entries) == len(_read("capture/ideas.yml")["entries"])
    assert len(plan.clock_logs[0].entries) == len(_read("log/clock/2026-12.yml")["entries"])


def test_work_identifiers_and_parsed_dates(plan: Plan) -> None:
    """The work records keep their keys, and their dates and moments are parsed."""
    assert list(plan.work_packages) == ["horai-schemas", "ctx-exploration"]
    assert list(plan.work_packages["horai-schemas"].tasks) == ["write-common", "choose-dialect"]
    assert list(plan.tasks) == ["week-planning", "request-data", "review-code"]
    assert list(plan.waits) == ["dataset-reply", "coder-delivery", "dataset-release"]
    task = plan.work_packages["horai-schemas"].tasks["write-common"]
    assert task.key == "write-common"
    assert task.ready_from == date(2026, 12, 29)
    assert task.events[2].at == datetime(2026, 12, 29, 10, 0, tzinfo=PARIS)
    assert plan.waits["dataset-reply"].received_on == date(2026, 12, 22)


def test_no_field_of_tracking_holds_a_duration_and_planning_keeps_its_strings(
    plan: Plan,
) -> None:
    """The only durations of the fixture sit in groups `planning`, which stay as written."""
    package = plan.work_packages["horai-schemas"]
    assert package.planning["budget"] == "PT6H"
    assert package.tasks["write-common"].planning["budget"] == "PT2H"
    assert plan.tasks["week-planning"].recurs == "week"


def test_recurring_task_records_its_completion_and_its_reopening(plan: Plan) -> None:
    """A recurring task keeps its events `completed` and `reopened` with their days."""
    events = plan.tasks["week-planning"].events
    assert [event.event for event in events] == [
        EventName.CREATED,
        EventName.COMPLETED,
        EventName.REOPENED,
    ]
    assert events[1].on == date(2026, 12, 21)
    assert events[2].on == date(2026, 12, 28)


def test_delegated_and_acknowledged_events_keep_their_performer_and_value(plan: Plan) -> None:
    """The keys `to`, `as` and `in` of an event reach their fields."""
    tasks = plan.work_packages["horai-schemas"].tasks
    delegated = tasks["write-common"].events[1]
    assert delegated.event is EventName.DELEGATED
    assert delegated.to == Performer(member="coder")
    assert tasks["choose-dialect"].events[1].as_ is Acknowledgement.UNDERSTOOD
    committed = plan.work_packages["horai-schemas"].events[1]
    assert committed.in_ == "2026-12-15/round"


def test_request_names_its_wait_and_its_review(plan: Plan) -> None:
    """A request keeps the target of its wait, its party and its review."""
    coordination = plan.tasks["request-data"].coordination
    assert coordination is not None and coordination.request is not None
    assert coordination.request.wait == Target(id="dataset-reply")
    assert coordination.request.party == PartyRef(key="consortium")
    assert coordination.prepares == "lab-meeting"
    review_request = plan.tasks["review-code"].coordination
    assert review_request is not None and review_request.request is not None
    assert review_request.request.party is None
    review = review_request.request.review
    assert review is not None and review.accepted_on == date(2026, 12, 28)


def test_deadline_names_a_party_or_a_resource(plan: Plan) -> None:
    """A deadline keeps its party or its resource."""
    by_party = plan.tasks["request-data"].deadline
    assert by_party is not None
    assert by_party.party == PartyRef(name="Grant agency")
    assert by_party.strictness is Strictness.HARD
    by_resource = plan.tasks["review-code"].deadline
    assert by_resource is not None
    assert by_resource.resource == "the funds of the grant" and by_resource.party is None


def test_output_is_a_target_creates_an_output_to_create_and_the_decision_group_is_kept(
    plan: Plan,
) -> None:
    """`output` holds a target, `creates` an output to create, and the group `decision` is kept."""
    tasks = plan.work_packages["horai-schemas"].tasks
    review = plan.tasks["review-code"]
    assert review.output == Target(id="common-schema") and review.creates is None
    choice = tasks["choose-dialect"]
    assert choice.output is None
    assert choice.creates == OutputToCreate(
        type="decision-note", name="Form of the conditional requirement", id="conditional-form"
    )
    assert choice.options == ("if and then", "x-rules")
    assert choice.chosen == "if and then"


def test_completes_absent_differs_from_false(plan: Plan) -> None:
    """An absent `completes` stays None, and only the property reads it as true."""
    article = plan.deliverables["ctx-geometry"]
    assert article.completes is None
    assert article.is_one_shot
    standing = plan.deliverables["horai"]
    assert standing.completes is False
    assert not standing.is_one_shot
    assert plan.deliverables["ctx-geometry-talk"].completes is True


def test_outputs_and_milestones(plan: Plan) -> None:
    """The records of output keep their criteria and their roadmaps."""
    article = plan.deliverables["ctx-geometry"]
    assert article.acceptance_criteria == (
        "Accepted by the journal",
        IndicatorCriterion(indicator="citations", bound=Bound.AT_LEAST, level=1),
    )
    draft, accepted = article.milestones
    assert (draft.id, draft.reached_on) == ("draft", date(2026, 12, 20))
    assert accepted.reached_by == "journal-x"
    assert accepted.deadline is not None and accepted.deadline.due_by == date(2027, 6, 30)
    assert plan.assets["tool-suite"].type == "tool"
    endeavor = plan.endeavors["horai-first-release"]
    assert endeavor.serves == Target(id="horai")
    assert plan.deliverables["ctx-geometry-talk"].derived_from == Target(id="ctx-geometry")
    assert [milestone.id for milestone in endeavor.milestones] == ["schemas"]


@pytest.mark.parametrize(
    ("relative", "path_in_file"),
    [
        ("plan/TODO.yml", ("work_packages", "horai-schemas", "planning")),
        ("plan/TODO.yml", ("work_packages", "horai-schemas", "tasks", "write-common", "planning")),
        ("plan/TODO.yml", ("tasks", "request-data", "planning")),
        ("settings/parties.yml", ("parties", "colleague-b", "planning")),
        ("plan/deliverables/ctx-geometry.yml", ("planning",)),
        ("plan/assets/tool-suite.yml", ("planning",)),
        ("plan/endeavors/horai-first-release.yml", ("planning",)),
    ],
)
def test_group_planning_is_carried_untouched(
    plan: Plan, relative: str, path_in_file: tuple[str, ...]
) -> None:
    """A non-empty group `planning` equals the group of the file, and is read-only."""
    expected: Any = _read(relative)
    for part in path_in_file:
        expected = expected[part]
    record: Any = {
        "plan/TODO.yml": {"work_packages": plan.work_packages, "tasks": plan.tasks},
        "settings/parties.yml": {"parties": plan.parties},
        "plan/deliverables/ctx-geometry.yml": plan.deliverables["ctx-geometry"],
        "plan/assets/tool-suite.yml": plan.assets["tool-suite"],
        "plan/endeavors/horai-first-release.yml": plan.endeavors["horai-first-release"],
    }[relative]
    for part in path_in_file[:-1]:
        record = record[part] if isinstance(record, Mapping) else getattr(record, part)
    group = record.planning
    assert expected and dict(group) == expected
    with pytest.raises(TypeError):
        group["added"] = 1


def test_milestone_planning_is_carried_and_absent_groups_are_empty(plan: Plan) -> None:
    """A milestone carries its group, and an absent group is an empty mapping."""
    accepted = plan.deliverables["ctx-geometry"].milestones[1]
    assert dict(accepted.planning) == {
        "scheduled_for": "2027-05-01",
        "predictability": "exploratory",
        "estimate": "PT20H",
        "decides": ["continue", "drop"],
    }
    assert not plan.tasks["week-planning"].planning
    assert not plan.parties["consortium"].planning


def test_actors_captures_and_clock(plan: Plan) -> None:
    """The parties, the members, the captures and the clock entries keep their fields."""
    assert plan.parties["supervisor-a"].relations == (Relation.REVIEWS, Relation.IMPOSES)
    assert plan.parties["consortium"].kind is None
    reviewer = plan.members["reviewer"]
    assert reviewer.left_at == datetime(2026, 12, 15, 18, 0, tzinfo=PARIS)
    assert plan.members["coder"].left_at is None
    assert plan.inbox.entries == ("Answer the mail of the editor",)
    assert plan.ideas.entries == ("A review article on context-dependent coding",)
    log = plan.clock_logs[0]
    assert log.month == "2026-12"
    assert [entry.event for entry in log.entries] == [ClockEvent.START, ClockEvent.STOP] * 2
    assert log.entries[0].task == Target(id="write-common")
    assert log.entries[1].task is None
    assert log.entries[0].recalled is None and log.entries[2].recalled is True
    assert list(plan.archive) == ["old-reading"]


def test_target_across_repositories_keeps_its_repository(plan: Plan) -> None:
    """A target `{repository, id}` keeps the repository that it names, and a target `{id}` has
    none, so that the repository of the citing file fills it at normalization."""
    across = plan.work_packages["ctx-exploration"].tasks["fit-model"].depends_on[0].on
    assert across == Target(repository="repo1", id="kernel-survey")
    assert across.normalized("plan") == across
    within = plan.tasks["request-data"].depends_on[0].on
    assert within == Target(id="horai-schemas")
    assert within.normalized("plan") == Target(repository="plan", id="horai-schemas")


def test_serves_holds_a_target_or_the_overhead(plan: Plan) -> None:
    """The parent of a task or of a work package is a target, or the constant `overhead`."""
    assert plan.tasks["week-planning"].serves is Overhead.OVERHEAD
    assert plan.tasks["request-data"].serves == Target(id="ctx-geometry")
    assert plan.work_packages["horai-schemas"].serves == Target(id="horai-first-release")
    assert plan.work_packages["horai-schemas"].milestone == "schemas"
    task = Task.from_data("t", {"action": "Act", "events": []})
    assert task.serves is None


def test_intermediate_output_is_named_by_the_id_that_creates_gives_it(plan: Plan) -> None:
    """`creates` gives an intermediate output its `id`, which a dependent and a later task name by
    the target `{id}`."""
    tasks = plan.work_packages["horai-schemas"].tasks
    produced = tasks["choose-dialect"].creates
    assert produced is not None and produced.id == "conditional-form"
    dependency = tasks["write-common"].depends_on[0]
    assert dependency.on == Target(id=produced.id)
    common = tasks["write-common"].creates
    assert common == OutputToCreate(type="schema-file", name="Common definitions", id=common.id)
    assert tasks["write-common"].output is None
    assert plan.tasks["review-code"].output == Target(id="common-schema")
    unnamed = Task.from_data("t", {"action": "Act", "creates": {"type": "t", "name": "N"}})
    assert unnamed.creates is not None and unnamed.creates.id is None


@pytest.mark.parametrize(
    ("task", "index", "performer"),
    [
        ("write-common", 1, Performer(member="coder")),
        ("write-common", 3, Performer()),
        ("fit-model", 1, Performer(party="colleague-b")),
    ],
)
def test_each_form_of_to_names_its_performer(
    plan: Plan, task: str, index: int, performer: Performer
) -> None:
    """The performer `to` is the user, `{member}` or `{party}`, and names one map at most."""
    tasks = {
        key: record
        for package in plan.work_packages.values()
        for key, record in package.tasks.items()
    }
    event = tasks[task].events[index]
    assert event.event is EventName.DELEGATED
    assert event.to == performer
    assert event.to is not None and event.to.is_user is (performer == Performer())


@pytest.mark.parametrize(
    ("relative", "builder"),
    [
        ("plan/deliverables/ctx-geometry.yml", Deliverable),
        ("plan/assets/tool-suite.yml", Asset),
        ("plan/endeavors/horai-first-release.yml", EndeavorRecord),
    ],
)
def test_record_of_output_takes_its_identifier_from_id_not_from_its_file(
    tmp_path: Path, relative: str, builder: Any
) -> None:
    """A record of output holds the `id` that its file states, which a rename of the file leaves
    unchanged."""
    renamed = tmp_path / "renamed-file.yml"
    shutil.copy(FIXTURE / relative, renamed)
    data = load_yaml(renamed.read_text(encoding="utf-8"))
    record = builder.from_data(data)
    assert record.id == data["id"] == Path(relative).stem
    assert record.id != renamed.stem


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


def _is_admitted(name: str) -> bool:
    """Whether an imported name lies in the standard library, in an admitted distribution, in
    `horai.tracking`, or in an admitted module of horai."""
    if name != "horai" and not name.startswith("horai."):
        top = name.partition(".")[0]
        return top in sys.stdlib_module_names or top in ADMITTED_DISTRIBUTIONS
    return any(
        name == admitted or name.startswith(f"{admitted}.")
        for admitted in ("horai.tracking", *ADMITTED_IMPORTS)
    )


def test_tracking_imports_no_other_module_of_horai() -> None:
    """The package imports, of horai, only itself and the admitted modules, and, outside horai,
    only the standard library, `anagraphe_read` and `yaml`, whose errors the loader catches."""
    root = Path(horai.tracking.__file__).parent
    offending: dict[str, set[str]] = {}
    modules = [("horai.tracking", root / "__init__.py", "horai.tracking")]
    for info in pkgutil.walk_packages([str(root)], prefix="horai.tracking."):
        relative = info.name.removeprefix("horai.tracking.").replace(".", "/")
        path = root / (f"{relative}/__init__.py" if info.ispkg else f"{relative}.py")
        modules.append((info.name, path, info.name if info.ispkg else info.name.rpartition(".")[0]))
    assert {"horai.tracking.loader", "horai.tracking.records.work"} <= {
        name for name, _, _ in modules
    }
    for name, path, package in modules:
        foreign = {
            imported for imported in _imported_names(path, package) if not _is_admitted(imported)
        }
        if foreign:
            offending[name] = foreign
    assert not offending
