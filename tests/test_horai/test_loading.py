"""Tests of the schemas, the loader and the resolution of the configuration."""

from __future__ import annotations

from datetime import date
from pathlib import Path

import pytest

from horai.cli import _load as load_as_the_command_line
from horai.io.config import ConfigurationError, RecordRoot, resolve_configuration
from horai.io.loader import FOLDERS, Discovery, load_plan, record_files
from horai.io.schemas import SchemaSet
from horai.issues import Severity


def test_every_record_type_has_a_schema(schemas: SchemaSet) -> None:
    expected = {
        "actions",
        "archive",
        "clock-log",
        "configuration",
        "cycle",
        "dates",
        "day-log",
        "decision-log",
        "deliverable",
        "deviation-log",
        "holding",
        "ideas",
        "inbox",
        "parties",
        "profile",
        "purpose",
        "review-log",
        "typical-week",
    }
    assert set(schemas.types()) == {f"horai:{name}@1" for name in expected}


def test_parties_file_holds_relations(plan_folder: Path, schemas: SchemaSet) -> None:
    path = plan_folder / "settings" / "parties.yml"
    text = path.read_text().replace(
        "supervisor: {name: Thomas Hardy}",
        "supervisor: {name: Thomas Hardy, relations: [reviews], "
        "class_of_service: {question: scheduled}}",
    )
    assert text != path.read_text()
    path.write_text(text)
    plan, issues = load_plan(plan_folder, schemas)
    assert issues == [] and plan.parties["supervisor"].relations == ("reviews",)
    assert plan.parties["supervisor"].class_of_service == {"question": "scheduled"}


def test_stream_yields_several_outcomes(plan_folder: Path, schemas: SchemaSet) -> None:
    path = plan_folder / "settings" / "profile.yml"
    original = path.read_text()
    path.write_text(original.replace("yields: [knowledge]", "yields: [knowledge, network]", 1))
    plan, issues = load_plan(plan_folder, schemas)
    assert issues == [] and plan.profile is not None
    assert plan.profile.streams["bibliography"].yields == ("knowledge", "network")
    path.write_text(original.replace("yields: [integrity]", "yields: [continuity]", 1))
    _, issues = load_plan(plan_folder, schemas)
    assert [issue.rule for issue in issues] == ["schema/invalid"]


def test_named_rule_cannot_shadow_a_default(plan_folder: Path, schemas: SchemaSet) -> None:
    path = plan_folder / "settings" / "profile.yml"
    original = path.read_text()
    path.write_text(original + "recurrences: {quarterly: P3M, strategic: P2C}\n")
    plan, issues = load_plan(plan_folder, schemas)
    assert issues == [] and plan.profile is not None
    assert plan.profile.recurrences == {"quarterly": "P3M", "strategic": "P2C"}
    path.write_text(original + "recurrences: {weekly: P2W}\n")
    _, issues = load_plan(plan_folder, schemas)
    assert [issue.rule for issue in issues] == ["schema/invalid"]


def test_store_takes_the_configured_name(plan_folder: Path, schemas: SchemaSet) -> None:
    (plan_folder / "plan" / "TODO.yml").rename(plan_folder / "plan" / "actions.yml")
    plan, issues = load_plan(plan_folder, schemas, Discovery(actions_file="actions.yml"))
    assert issues == [] and "ctx-rank-bound" in plan.items
    workspace = _workspace(plan_folder)
    (workspace / "lexicon" / "TODO.yml").rename(workspace / "lexicon" / "upkeep.yml")
    _, issues = load_plan(
        workspace, schemas, Discovery(roots=[workspace], base=workspace, actions_file="actions.yml")
    )
    assert [(i.rule, i.path) for i in issues] == [("identifier/actions-file", "lexicon/upkeep.yml")]


def test_fixture_loads_without_issue(plan_folder: Path, schemas: SchemaSet) -> None:
    plan, issues = load_plan(plan_folder, schemas)
    assert issues == []
    assert set(plan.items) == {
        "ctx-population-fit",
        "ctx-rank-bound",
        "gating-under-noise",
    }
    assert plan.items["gating-under-noise"].kind == "question"
    assert len(plan.clock) == 7


def test_invalid_entry_is_reported_and_excluded_alone(
    plan_folder: Path, schemas: SchemaSet
) -> None:
    path = plan_folder / "plan" / "TODO.yml"
    path.write_text(path.read_text().replace("budget: PT6H", "budget: 6h"))
    plan, issues = load_plan(plan_folder, schemas)
    assert [issue.rule for issue in issues] == ["schema/invalid"]
    assert "6h" in issues[0].message and issues[0].path == "plan/TODO.yml"
    assert "ctx-rank-bound" not in plan.items and "ctx-rank-bound" in plan.excluded
    assert "prove-rank-bound" in plan.excluded and "ctx-population-fit" in plan.items


@pytest.mark.parametrize(
    ("relative", "old", "new", "rule"),
    [
        ("plan/TODO.yml", "horai:actions@1", "horai:milestone@1", "schema/type"),
        ("calendar/dates/2026-11.yml", "2026-11-12:", "2026-12-12:", "calendar/month"),
        ("log/reviews/2026-11.yml", "date: 2026-11-09", "date: 2026-10-30", "calendar/month"),
        ("log/clock/2026-11.yml", "month: 2026-11", "month: 2026-10", "identifier/month"),
        ("plan/TODO.yml", "tasks:", "tasks: [", "file/unreadable"),
    ],
)
def test_file_defects_are_reported(
    plan_folder: Path, schemas: SchemaSet, relative: str, old: str, new: str, rule: str
) -> None:
    path = plan_folder / relative
    path.write_text(path.read_text().replace(old, new, 1))
    _, issues = load_plan(plan_folder, schemas)
    assert rule in {issue.rule for issue in issues}


def test_file_name_must_be_a_slug(plan_folder: Path, schemas: SchemaSet) -> None:
    folder = plan_folder / "plan" / "purposes"
    (folder / "thesis.yml").rename(folder / "My_Thesis.yml")
    _, issues = load_plan(plan_folder, schemas)
    assert "identifier/form" in {issue.rule for issue in issues}


def test_configuration_defaults_to_the_current_folder(plan_folder: Path) -> None:
    configuration = resolve_configuration(None, None, {}, plan_folder)
    assert configuration.plan == plan_folder.resolve() and configuration.path is None


def test_configuration_file_found_from_a_subfolder(plan_folder: Path) -> None:
    (plan_folder / "horai.yml").write_text(
        "_schema: horai:configuration@1\ntimezone: Europe/Paris\n"
    )
    configuration = resolve_configuration(None, None, {}, plan_folder / "plan" / "milestones")
    assert (
        configuration.root == plan_folder.resolve()
        and str(configuration.timezone) == "Europe/Paris"
    )


def test_two_configuration_files_compete(plan_folder: Path) -> None:
    (plan_folder / "horai.yml").write_text("_schema: horai:configuration@1\n")
    _configuration(plan_folder, "config")
    with pytest.raises(ConfigurationError, match="two places hold a configuration"):
        resolve_configuration(None, None, {}, plan_folder)


def _configuration(root: Path, place: str) -> Path:
    """Write a configuration that names a time zone in the folder `place` of `root`."""
    path = root / place / "horai.yml"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("_schema: horai:configuration@1\ntimezone: Europe/Paris\n")
    return path


@pytest.mark.parametrize("place", [".", ".config", "config"])
def test_each_place_of_hodegos_is_searched(plan_folder: Path, place: str) -> None:
    path = _configuration(plan_folder, place)
    configuration = resolve_configuration(None, None, {}, plan_folder / "plan")
    assert configuration.root == plan_folder.resolve() and configuration.path == path
    assert str(configuration.timezone) == "Europe/Paris"


def test_file_in_another_folder_is_not_searched(plan_folder: Path) -> None:
    _configuration(plan_folder, "settings")
    configuration = resolve_configuration(None, None, {}, plan_folder)
    assert configuration.path is None and configuration.root == plan_folder.resolve()


def test_file_in_another_folder_is_reached_by_its_name(plan_folder: Path) -> None:
    path = _configuration(plan_folder, "settings")
    relative = Path("settings/horai.yml")
    by_option = resolve_configuration(None, relative, {}, plan_folder)
    variables = {"HORAI_ROOT": str(plan_folder), "HORAI_CONFIG": str(path)}
    by_variables = resolve_configuration(None, None, variables, plan_folder / "plan")
    assert by_option == by_variables
    assert by_option.path == path and by_option.root == plan_folder.resolve()


def test_options_prevail_over_the_variables(plan_folder: Path, tmp_path: Path) -> None:
    path = _configuration(plan_folder, "settings")
    variables = {"HORAI_ROOT": str(tmp_path), "HORAI_CONFIG": str(tmp_path / "absent.yml")}
    configuration = resolve_configuration(plan_folder, path, variables, tmp_path)
    assert configuration.root == plan_folder.resolve() and configuration.path == path


def test_configuration_at_an_arbitrary_path(plan_folder: Path, tmp_path: Path) -> None:
    custom = tmp_path / "elsewhere" / "settings.yml"
    custom.parent.mkdir()
    custom.write_text(f"_schema: horai:configuration@1\nplan: {plan_folder}\n")
    by_option = resolve_configuration(None, custom, {}, tmp_path)
    by_variable = resolve_configuration(None, None, {"HORAI_CONFIG": str(custom)}, tmp_path)
    assert by_option.plan == by_variable.plan == plan_folder.resolve()


@pytest.mark.parametrize(
    "content",
    [
        "_schema: other:configuration@1\n",
        "_schema: horai:configuration@1\nbogus: 1\n",
        "_schema: horai:configuration@1\ntimezone: Mars/Olympus\n",
    ],
)
def test_invalid_configuration_is_an_error(plan_folder: Path, content: str) -> None:
    (plan_folder / "horai.yml").write_text(content)
    with pytest.raises(ConfigurationError):
        resolve_configuration(None, None, {}, plan_folder)


def test_named_configuration_must_exist(plan_folder: Path) -> None:
    with pytest.raises(ConfigurationError, match="not found.*named by --config"):
        resolve_configuration(None, plan_folder / "absent.yml", {}, plan_folder)
    with pytest.raises(ConfigurationError, match="not found.*named by HORAI_CONFIG"):
        resolve_configuration(None, None, {"HORAI_CONFIG": "absent.yml"}, plan_folder)


def test_stream_identifier_must_be_a_slug(plan_folder: Path, schemas: SchemaSet) -> None:
    path = plan_folder / "settings" / "profile.yml"
    path.write_text(path.read_text().replace("  tools: {", "  T: {"))
    _, issues = load_plan(plan_folder, schemas)
    assert [issue.rule for issue in issues] == ["schema/invalid"]
    assert "streams: 'T' is not a slug" in issues[0].message


# --- Distributed records ----------------------------------------------------------------------------

FIXTURE_LOOSE = {"chapter-3-exercises", "weekly-review", "daily-planning", "cycle-planning"}

UPKEEP = """_schema: horai:actions@1
tasks:
  glossary-skeleton:
    action: Stabilize the glossary skeleton
    stream: upkeep
    importance: high
    steps:
      - {action: Draft the fields, done: true}
      - {action: Bind the schema}
"""


def _workspace(plan_folder: Path) -> Path:
    """A workspace holding the plan as its central folder, beside a folder that ships its own list."""
    workspace = plan_folder.parent / "workspace"
    plan_folder.rename(workspace)
    (workspace / "lexicon").mkdir()
    (workspace / "lexicon" / "TODO.yml").write_text(UPKEEP)
    (workspace / "lexicon" / "notes.yml").write_text(
        "_schema: other:record@1\ntitle: not a horai record\n"
    )
    return workspace


def test_records_are_found_beside_their_folder(plan_folder: Path, schemas: SchemaSet) -> None:
    workspace = _workspace(plan_folder)
    plan, issues = load_plan(workspace, schemas, Discovery(roots=[workspace], base=workspace))
    assert issues == []
    task = next(t for t in plan.loose if t.id == "glossary-skeleton")
    assert task.stream == "upkeep" and plan.sources[task.id] == "lexicon/TODO.yml"
    assert task.importance == "high"
    assert task.steps == (("Draft the fields", True), ("Bind the schema", False))


def test_each_folder_of_the_plan_is_read_in_both_suffixes(
    plan_folder: Path, schemas: SchemaSet
) -> None:
    expected, _ = load_plan(plan_folder, schemas)
    renamed = [path for sub in FOLDERS for path in (plan_folder / sub).glob("*.yml")]
    assert renamed
    for path in renamed:
        path.rename(path.with_suffix(".yaml"))
    plan, issues = load_plan(plan_folder, schemas)
    assert issues == []
    assert plan.deliverables == expected.deliverables and plan.purposes == expected.purposes
    assert plan.cycles == expected.cycles and plan.dates == expected.dates
    assert plan.clock == expected.clock and plan.days == expected.days


def test_store_in_yaml_is_found_under_a_root(plan_folder: Path, schemas: SchemaSet) -> None:
    workspace = _workspace(plan_folder)
    for folder in ("plan", "lexicon"):
        (workspace / folder / "TODO.yml").rename(workspace / folder / "TODO.yaml")
    discovery = Discovery(roots=[workspace], base=workspace, actions_file="TODO.yaml")
    plan, issues = load_plan(workspace, schemas, discovery)
    assert issues == [] and plan.sources["glossary-skeleton"] == "lexicon/TODO.yaml"


def test_record_files_are_sorted_whatever_their_suffix(tmp_path: Path) -> None:
    (tmp_path / "sub").mkdir()
    for name in ("c.yml", "a.yml", "b.yaml", "a.yaml", "d.json", "e.yxml", "sub/b.yaml"):
        (tmp_path / name).write_text("")
    direct = [path.name for path in record_files(tmp_path)]
    assert direct == ["a.yaml", "a.yml", "b.yaml", "c.yml"]
    nested = record_files(tmp_path, recursive=True)
    assert nested == sorted(nested) and tmp_path / "sub" / "b.yaml" in nested


def test_two_suffixes_of_one_name_are_reported(plan_folder: Path, schemas: SchemaSet) -> None:
    path = plan_folder / "plan" / "purposes" / "thesis.yml"
    path.with_suffix(".yaml").write_text(path.read_text())
    _, issues = load_plan(plan_folder, schemas)
    assert [(i.rule, i.path, i.record) for i in issues] == [
        ("identifier/duplicate", "plan/purposes/thesis.yml", "thesis")
    ]


def test_hidden_and_excluded_folders_are_skipped(plan_folder: Path, schemas: SchemaSet) -> None:
    workspace = _workspace(plan_folder)
    (workspace / ".hidden").mkdir()
    (workspace / ".hidden" / "TODO.yml").write_text(UPKEEP)
    (workspace / "lexicon" / "archive").mkdir()
    (workspace / "lexicon" / "archive" / "TODO.yml").write_text(
        UPKEEP.replace("glossary-skeleton", "old-task")
    )
    plan, issues = load_plan(
        workspace, schemas, Discovery(roots=[workspace], exclude=["archive"], base=workspace)
    )
    assert issues == [] and {t.id for t in plan.loose} == {"glossary-skeleton", *FIXTURE_LOOSE}


def test_central_record_outside_the_central_folder(plan_folder: Path, schemas: SchemaSet) -> None:
    workspace = _workspace(plan_folder)
    (workspace / "lexicon" / "2026-c7.yml").write_text(
        "_schema: horai:cycle@1\nstart: 2026-12-14\nend: 2027-01-22\n"
    )
    _, issues = load_plan(workspace, schemas, Discovery(roots=[workspace], base=workspace))
    assert [(i.rule, i.path) for i in issues] == [("placement/central", "lexicon/2026-c7.yml")]


STORE = """_schema: horai:actions@1
tasks:
  {key}:
    action: Do the work of {key}
    events: [{{event: created, on: 2026-12-01}}]
"""


def _current_workspace(tmp_path: Path, stores: dict[str, str]) -> Path:
    """A workspace that is its own central folder, in the formats that the schemas still hold,
    with one store per folder of `stores`, each holding one task under the key that it names."""
    workspace = (tmp_path / "workspace").resolve()
    workspace.mkdir()
    for folder, key in stores.items():
        (workspace / folder).mkdir(parents=True, exist_ok=True)
        (workspace / folder / "TODO.yml").write_text(STORE.format(key=key))
    return workspace


def test_configuration_without_roots_reads_the_root_of_the_plan(tmp_path: Path) -> None:
    """Without the key `roots`, the command line reads the root of the plan as its one root, so
    that the former loader finds a store beside the central folder."""
    workspace = _current_workspace(tmp_path, {"lexicon": "glossary-skeleton"})
    for content in (None, "_schema: horai:configuration@1\nexclude: [archive]\n"):
        if content is not None:
            (workspace / "horai.yml").write_text(content)
        configuration = resolve_configuration(None, None, {}, workspace)
        assert configuration.record_roots == (RecordRoot(workspace),)
        plan, _ = load_as_the_command_line(configuration)
        assert plan.sources["glossary-skeleton"] == "lexicon/TODO.yml"


def test_configuration_declares_the_roots(plan_folder: Path) -> None:
    workspace = _workspace(plan_folder)
    (workspace / "horai.yml").write_text(
        "_schema: horai:configuration@1\nroots: [lexicon]\nexclude: [archive]\n"
    )
    configuration = resolve_configuration(None, None, {}, workspace)
    assert configuration.exclude == ("archive",)
    assert configuration.record_roots == (RecordRoot((workspace / "lexicon").resolve()),)


def test_root_states_its_own_exclusions(plan_folder: Path) -> None:
    """An entry of `roots` may be a mapping `{path, exclude}`, whose patterns belong to it."""
    workspace = _workspace(plan_folder)
    (workspace / "horai.yml").write_text(
        "_schema: horai:configuration@1\nexclude: [archive]\n"
        "roots: [., {path: lexicon, exclude: [drafts, old/notes]}]\n"
    )
    configuration = resolve_configuration(None, None, {}, workspace)
    assert configuration.record_roots == (
        RecordRoot(workspace.resolve()),
        RecordRoot((workspace / "lexicon").resolve(), ("drafts", "old/notes")),
    )
    assert configuration.exclude == ("archive",)


def test_missing_root_is_kept_and_marked_missing(plan_folder: Path) -> None:
    """A root absent on the machine is no error: the configuration keeps it, marked missing."""
    workspace = _workspace(plan_folder)
    (workspace / "horai.yml").write_text(
        "_schema: horai:configuration@1\nroots: [lexicon, ../absent]\n"
    )
    configuration = resolve_configuration(None, None, {}, workspace)
    assert configuration.record_roots[1] == RecordRoot(
        (workspace.parent / "absent").resolve(), missing=True
    )
    assert configuration.record_roots[0] == RecordRoot((workspace / "lexicon").resolve())


def test_roots_resolve_from_the_root_of_the_plan(plan_folder: Path) -> None:
    """From another folder, `HORAI_ROOT` reaches the plan, and its roots resolve from that root."""
    workspace = _workspace(plan_folder)
    _configuration(workspace, "config").write_text(
        "_schema: horai:configuration@1\nroots: [., lexicon]\n"
    )
    elsewhere = workspace / "lexicon"
    configuration = resolve_configuration(None, None, {"HORAI_ROOT": str(workspace)}, elsewhere)
    assert [root.path for root in configuration.record_roots] == [
        workspace.resolve(),
        elsewhere.resolve(),
    ]


@pytest.mark.parametrize(
    "roots",
    ["[TODO.yml]", "[{path: lexicon, excluded: [drafts]}]", "[{exclude: [drafts]}]"],
)
def test_invalid_root_is_an_error(plan_folder: Path, roots: str) -> None:
    """A root that names a file, or a mapping outside `{path, exclude}`, is an error."""
    workspace = _workspace(plan_folder)
    (workspace / "TODO.yml").write_text("")
    (workspace / "horai.yml").write_text(f"_schema: horai:configuration@1\nroots: {roots}\n")
    with pytest.raises(ConfigurationError):
        resolve_configuration(None, None, {}, workspace)


def test_empty_list_of_roots_is_an_error(tmp_path: Path) -> None:
    """`roots: []` states no root, so that the central folder lies under none: an error."""
    workspace = _current_workspace(tmp_path, {})
    (workspace / "horai.yml").write_text("_schema: horai:configuration@1\nroots: []\n")
    with pytest.raises(ConfigurationError, match="should be non-empty"):
        resolve_configuration(None, None, {}, workspace)


def test_former_loader_applies_the_exclusions_of_a_root_under_that_root_only(
    tmp_path: Path,
) -> None:
    """The command line reads the patterns of a root through the former loader: `drafts` is
    excluded under `lexicon`, and the folder `drafts` of the outer root still loads."""
    stores = {"drafts": "outer-draft", "lexicon": "lexicon-task", "lexicon/drafts": "inner-draft"}
    workspace = _current_workspace(tmp_path, stores)
    (workspace / "horai.yml").write_text(
        "_schema: horai:configuration@1\nroots: [., {path: lexicon, exclude: [drafts]}]\n"
    )
    plan, issues = load_as_the_command_line(resolve_configuration(None, None, {}, workspace))
    assert {task.id for task in plan.loose} == {"outer-draft", "lexicon-task"}
    assert [issue.rule for issue in issues] == ["plan/profile-missing"]


def test_former_loader_warns_of_a_missing_root(tmp_path: Path) -> None:
    """A missing root draws the warning of the loader of `tracking`, and the other roots load."""
    workspace = _current_workspace(tmp_path, {"lexicon": "lexicon-task"})
    (workspace / "horai.yml").write_text(
        "_schema: horai:configuration@1\nroots: [., ../absent, lexicon]\n"
    )
    plan, issues = load_as_the_command_line(resolve_configuration(None, None, {}, workspace))
    assert [(issue.rule, issue.path, issue.severity) for issue in issues] == [
        ("plan/profile-missing", "settings/profile.yml", Severity.ERROR),
        ("root/missing", "../absent", Severity.WARNING),
    ]
    assert {task.id for task in plan.loose} == {"lexicon-task"}


def test_invalid_entry_of_a_keyed_store_is_excluded_alone(
    plan_folder: Path, schemas: SchemaSet
) -> None:
    path = plan_folder / "plan" / "TODO.yml"
    path.write_text(
        path.read_text().replace("  ctx-rank-bound:\n", "  Rank Bound:\n")
        + "  stray-task: {action: Stray, stream: training, held_since: 2026-11-01}\n"
    )
    plan, issues = load_plan(plan_folder, schemas)
    assert sorted(i.message.split(":")[0] for i in issues) == ["milestones", "tasks/stray-task"]
    assert "ctx-population-fit" in plan.items and "Rank Bound" not in plan.items
    assert {"prove-rank-bound", "stray-task"} <= plan.excluded


def test_held_task_states_its_date_and_day_log_is_read(
    plan_folder: Path, schemas: SchemaSet
) -> None:
    plan, issues = load_plan(plan_folder, schemas)
    assert issues == [] and plan.days[date(2026, 11, 13)].main == "fit-gating-model"
    task = plan.find_task("check-small-cases")
    assert task is not None and task[1].is_waiting and str(task[1].request.party) == "co-author A"
    path = plan_folder / "capture" / "holding.yml"
    path.write_text(path.read_text().replace(", held_since: 2026-10-20", ""))
    _, issues = load_plan(plan_folder, schemas)
    assert [(i.rule, i.path) for i in issues] == [("schema/invalid", "capture/holding.yml")]


ANSWER_AND_DECISION = """  noise-threshold:
    produces: answer
    question: Which noise level breaks the gating?
    stream: inquiry
    record: "[[noise-threshold]]"
  choose-venue:
    produces: decision
    action: Choose the venue of the article
    stream: inquiry
    options: [journal A, journal B]
    record: "[decision](_decisions/venue.md)"
"""


def test_tasks_answer_questions_and_take_decisions(plan_folder: Path, schemas: SchemaSet) -> None:
    path = plan_folder / "plan" / "TODO.yml"
    path.write_text(path.read_text() + ANSWER_AND_DECISION)
    plan, issues = load_plan(plan_folder, schemas)
    assert issues == []
    tasks = {task.id: task for task in plan.loose}
    answer, decision = tasks["noise-threshold"], tasks["choose-venue"]
    assert (answer.produces, answer.action) == ("answer", "Which noise level breaks the gating?")
    assert decision.produces == "decision" and decision.options == ("journal A", "journal B")
    assert tasks["chapter-3-exercises"].produces == "result"
    assert plan.items["gating-under-noise"].title == "Does gating survive input noise?"


@pytest.mark.parametrize(
    ("change", "message"),
    [
        (
            ("Which noise level breaks the gating?", "Which noise level breaks the gating"),
            "tasks/noise-threshold/question: 'Which noise level breaks the gating' is not the "
            "question that the task answers",
        ),
        (
            ("    question: Which", "    recurs: weekly\n    question: Which"),
            "tasks/noise-threshold: Additional properties are not allowed "
            "('recurs' was unexpected)",
        ),
        (
            ("    options: [journal A, journal B]", "    answer: journal A"),
            "tasks/choose-venue: Additional properties are not allowed ('answer' was unexpected)",
        ),
        (
            ("Does gating survive input noise?", "Gating under input noise"),
            "questions/gating-under-noise/question: 'Gating under input noise' is not the question",
        ),
    ],
)
def test_each_kind_of_task_admits_its_own_fields(
    plan_folder: Path, schemas: SchemaSet, change: tuple[str, str], message: str
) -> None:
    path = plan_folder / "plan" / "TODO.yml"
    path.write_text((path.read_text() + ANSWER_AND_DECISION).replace(*change))
    _, issues = load_plan(plan_folder, schemas)
    assert len(issues) == 1 and issues[0].message.startswith(message)


def test_milestone_states_its_objective(plan_folder: Path, schemas: SchemaSet) -> None:
    path = plan_folder / "plan" / "TODO.yml"
    path.write_text(path.read_text().replace("    objective: Rank bound", "    title: Rank bound"))
    plan, issues = load_plan(plan_folder, schemas)
    assert {i.message for i in issues} == {
        "milestones/ctx-rank-bound: Additional properties are not allowed ('title' was unexpected)",
        "milestones/ctx-rank-bound: 'objective' is a required property",
    }
    assert "ctx-rank-bound" not in plan.items and "ctx-population-fit" in plan.items
