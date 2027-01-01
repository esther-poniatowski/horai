"""Tests of the loader of `tracking`, on the fixture plans A, D and E and on planted defects."""

from __future__ import annotations

import shutil
from importlib.resources import files
from pathlib import Path
from typing import Any

import pytest
from anagraphe_read import Target

from horai.tracking.io.config import resolve_configuration
from horai.tracking.io.schemas import SchemaSet
from horai.tracking.io.yaml_loader import load_yaml
from horai.tracking.issues import Issue, Severity
from horai.tracking.formats import KEYED, Family
from horai.tracking.loader import LoadedPlan, formats_not_read, load_plan

PLANS = Path(__file__).parents[1] / "fixtures" / "plans"
PLAN_A = PLANS / "tracking"
PLAN_D = PLANS / "planning-files"
PLAN_E = PLANS / "repositories"

COUNTS_OF_PLAN_A = {
    "work_packages": 2,
    "tasks": 3,
    "waits": 3,
    "archive": 1,
    "deliverables": 3,
    "assets": 1,
    "endeavors": 1,
    "parties": 4,
    "members": 2,
    "clock_logs": 1,
}


def _load(root: Path, schemas: SchemaSet) -> tuple[LoadedPlan, list[Issue]]:
    """Load the plan whose configuration lies at `root`, without the variables of the shell."""
    return load_plan(resolve_configuration(root, None, {}, root), schemas)


def _counts(loaded: LoadedPlan) -> dict[str, int]:
    return {family: len(getattr(loaded.plan, family)) for family in COUNTS_OF_PLAN_A}


def _rules(issues: list[Issue]) -> list[tuple[str, str, Severity]]:
    return [(issue.rule, issue.path, issue.severity) for issue in issues]


def _plan_a(tmp_path: Path) -> Path:
    """Copy plan A beside an empty folder `repo1`, the second root of its configuration."""
    target = tmp_path / "tracking"
    shutil.copytree(PLAN_A, target)
    (tmp_path / "repo1").mkdir()
    return target


def _plan_e(tmp_path: Path) -> Path:
    """Copy plan E, and return its vault, which holds the configuration."""
    shutil.copytree(PLAN_E, tmp_path / "repositories")
    return tmp_path / "repositories" / "vault"


def _write(path: Path, text: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


# --- Plans A, D and E --------------------------------------------------------------------------


def test_plan_a_loads_without_issue(tmp_path: Path, schemas: SchemaSet) -> None:
    """Plan A, with its two roots present, draws no issue and yields every record of S3."""
    loaded, issues = _load(_plan_a(tmp_path), schemas)
    assert issues == []
    assert _counts(loaded) == COUNTS_OF_PLAN_A
    assert loaded.plan.inbox.entries and loaded.plan.ideas.entries


def test_plan_a_in_place_warns_of_its_missing_root(schemas: SchemaSet) -> None:
    """In the fixture tree, the root `../repo1` of plan A is absent: one warning, nothing else."""
    loaded, issues = _load(PLAN_A, schemas)
    assert _rules(issues) == [("root/missing", "../repo1", Severity.WARNING)]
    assert _counts(loaded) == COUNTS_OF_PLAN_A


def test_each_format_of_tracking_is_read_at_its_place(tmp_path: Path, schemas: SchemaSet) -> None:
    """Every record of plan A comes from the file that the file layout assigns to its format."""
    loaded, _ = _load(_plan_a(tmp_path), schemas)
    places = {(family, key): origin.path for (family, key), origin in loaded.origins.items()}
    expected_folders = {
        Family.PARTY: "settings/parties.yml",
        Family.MEMBER: "settings/team.yml",
        Family.WORK_PACKAGE: "plan/TODO.yml",
        Family.TASK: "plan/TODO.yml",
        Family.WAIT: "plan/TODO.yml",
        Family.ARCHIVED_TASK: "capture/archive.yml",
        Family.INBOX: "capture/inbox.yml",
        Family.IDEAS: "capture/ideas.yml",
        Family.CLOCK_LOG: "log/clock/2026-12.yml",
        Family.INTERMEDIATE_OUTPUT: "plan/TODO.yml",
    }
    folders = {
        Family.DELIVERABLE: "deliverables",
        Family.ASSET: "assets",
        Family.ENDEAVOR: "endeavors",
    }
    for (family, key), path in places.items():
        if family in folders:
            assert path == f"plan/{folders[family]}/{key}.yml"
        else:
            assert path == expected_folders[family]
    assert {family for family, _ in places} == set(Family)
    tasks_of_packages = {key for wp in loaded.plan.work_packages.values() for key in wp.tasks}
    assert tasks_of_packages <= {key for family, key in places if family is Family.TASK}


def test_plan_d_draws_one_warning_per_file_not_read(tmp_path: Path, schemas: SchemaSet) -> None:
    """Plan A with the files of `planning` and two retired files: one warning per such file."""
    root = _plan_a(tmp_path)
    shutil.copytree(PLAN_D, root, dirs_exist_ok=True)
    loaded, issues = _load(root, schemas)
    overlay = sorted(str(path.relative_to(PLAN_D)) for path in PLAN_D.rglob("*.yml"))
    assert sorted(issue.path for issue in issues) == overlay
    assert {(issue.rule, issue.severity) for issue in issues} == {
        ("schema/not-read", Severity.WARNING)
    }
    for issue in issues:
        schema_id = (root / issue.path).read_text(encoding="utf-8").splitlines()[0].split()[1]
        phrase = {"planning": "belongs to planning", "retired": "is retired"}
        assert f"{schema_id} {phrase[formats_not_read()[schema_id]]}" in issue.message
    assert {"horai:profile@1", "horai:cycle@1"} <= {
        word for issue in issues for word in issue.message.split() if word.startswith("horai:")
    }
    assert _counts(loaded) == COUNTS_OF_PLAN_A


def test_plan_e_loads_every_root_with_the_repository_of_each_record(
    tmp_path: Path, schemas: SchemaSet
) -> None:
    """Plan E: the central folder and two roots outside it; each record states its repository."""
    loaded, issues = _load(_plan_e(tmp_path), schemas)
    assert issues == []
    repositories = {
        (Family.TASK, "plan-the-week"): "vault",
        (Family.PARTY, "journal-x"): "vault",
        (Family.WORK_PACKAGE, "survey-draft"): "lab-notes",
        (Family.TASK, "outline-survey"): "lab-notes",
        (Family.TASK, "sketch-figures"): "lab-notes",
        (Family.DELIVERABLE, "survey-article"): "lab-notes",
        (Family.TASK, "benchmark-tool"): "tool-repo",
        (Family.ASSET, "analysis-tool"): "tool-repo",
        (Family.ENDEAVOR, "tool-release"): "tool-repo",
    }
    assert {key: origin.repository for key, origin in loaded.origins.items()} == repositories
    assert loaded.repository(Family.TASK, "benchmark-tool") == "tool-repo"
    assert loaded.origins[(Family.TASK, "benchmark-tool")].path == "../tool-repo/TODO.yml"
    across = loaded.plan.tasks["benchmark-tool"].depends_on[0].on
    assert across == Target(repository="lab-notes", id="outline-survey")
    within = loaded.plan.endeavors["tool-release"].serves
    assert within == Target(repository=None, id="analysis-tool")


def test_exclusions_of_a_root_apply_under_that_root_only(
    tmp_path: Path, schemas: SchemaSet
) -> None:
    """`drafts` is excluded under `tool-repo` alone; `archive` is excluded under every root."""
    loaded, _ = _load(_plan_e(tmp_path), schemas)
    assert "sketch-figures" in loaded.plan.tasks
    assert "draft-readme" not in loaded.plan.tasks
    assert "archived-reading" not in loaded.plan.tasks


def test_nearest_folder_with_git_names_the_repository(tmp_path: Path, schemas: SchemaSet) -> None:
    """A folder that holds `.git` inside a root is the repository of the files below it."""
    vault = _plan_e(tmp_path)
    (vault.parent / "lab-notes" / "drafts" / ".git").mkdir()
    loaded, issues = _load(vault, schemas)
    assert issues == []
    assert loaded.repository(Family.TASK, "sketch-figures") == "drafts"
    assert loaded.repository(Family.TASK, "outline-survey") == "lab-notes"


# --- Planted defects ---------------------------------------------------------------------------


def test_missing_root_warns_and_the_other_roots_load(tmp_path: Path, schemas: SchemaSet) -> None:
    """A root absent on the machine draws a warning, and every other root is loaded."""
    vault = _plan_e(tmp_path)
    configuration = vault / "horai.yml"
    configuration.write_text(
        configuration.read_text(encoding="utf-8").replace("roots: [.,", "roots: [., ../absent,"),
        encoding="utf-8",
    )
    loaded, issues = _load(vault, schemas)
    assert _rules(issues) == [("root/missing", "../absent", Severity.WARNING)]
    assert {"plan-the-week", "sketch-figures", "benchmark-tool"} <= set(loaded.plan.tasks)
    assert set(loaded.plan.assets) == {"analysis-tool"}


def test_mistyped_schema_of_horai_is_an_error(tmp_path: Path, schemas: SchemaSet) -> None:
    """`horai:taks@1` names no format: an error on its file, and the other files still load."""
    root = _plan_a(tmp_path)
    _write(root / "notes" / "stray.yml", "_schema: horai:taks@1\ntasks: {}\n")
    loaded, issues = _load(root, schemas)
    assert _rules(issues) == [("schema/unknown", "notes/stray.yml", Severity.ERROR)]
    assert "horai:taks@1" in issues[0].message
    assert _counts(loaded) == COUNTS_OF_PLAN_A


def test_file_that_fails_its_schema_is_an_error_naming_its_path(
    tmp_path: Path, schemas: SchemaSet
) -> None:
    """A deliverable without `id` is an error on its file; the files read after it still load."""
    root = _plan_a(tmp_path)
    _write(
        root / "plan" / "deliverables" / "a-broken.yml",
        "_schema: horai:deliverable@1\ntitle: Broken\ntype: talk\nevents: []\n",
    )
    _write(
        root / "plan" / "assets" / "notebook.yml",
        "_schema: horai:asset@1\nid: notebook\ntitle: Notebook\ntype: tool\nevents: []\n",
    )
    loaded, issues = _load(root, schemas)
    assert {(issue.rule, issue.path) for issue in issues} == {
        ("schema/invalid", "plan/deliverables/a-broken.yml")
    }
    assert any("'id' is a required property" in issue.message for issue in issues)
    assert set(loaded.plan.assets) == {"tool-suite", "notebook"}
    counts = _counts(loaded)
    assert counts == {**COUNTS_OF_PLAN_A, "assets": 2}


def test_unreadable_file_of_horai_is_an_error(tmp_path: Path, schemas: SchemaSet) -> None:
    """A file that declares a format of horai and is no valid YAML is an error on its file."""
    root = _plan_a(tmp_path)
    _write(root / "notes" / "TODO.yml", "_schema: horai:actions@1\ntasks: [unclosed\n")
    loaded, issues = _load(root, schemas)
    assert _rules(issues) == [("file/unreadable", "notes/TODO.yml", Severity.ERROR)]
    assert _counts(loaded) == COUNTS_OF_PLAN_A


def test_file_without_schema_or_of_another_owner_is_skipped(
    tmp_path: Path, schemas: SchemaSet
) -> None:
    """Under a root, a file without `_schema`, or of another owner, draws no issue."""
    root = _plan_a(tmp_path)
    _write(root / "notes" / "readme.yml", "title: a note\n")
    _write(root / "notes" / "other.yaml", "_schema: other:record@1\ntitle: another tool\n")
    _, issues = _load(root, schemas)
    assert issues == []


def test_hidden_folder_and_other_suffixes_are_not_searched(
    tmp_path: Path, schemas: SchemaSet
) -> None:
    """Under a root, a record in a file `.yaml` is read; a record in a hidden folder, or in a file
    of another suffix, is not."""
    root = _plan_a(tmp_path)
    record = (
        "_schema: horai:asset@1\nid: {key}\ntitle: A notebook\ntype: notebook\n"
        "events: [{{event: created, 'on': 2026-12-01}}]\n"
    )
    _write(root / "notes" / "notebook.yaml", record.format(key="notebook"))
    _write(root / ".hidden" / "hidden-notebook.yml", record.format(key="hidden-notebook"))
    _write(root / "notes" / "json-notebook.json", record.format(key="json-notebook"))
    loaded, issues = _load(root, schemas)
    assert issues == []
    assert set(loaded.plan.assets) == {"tool-suite", "notebook"}


def test_clock_log_named_by_another_month_is_an_error(tmp_path: Path, schemas: SchemaSet) -> None:
    """A clock log whose file is named by another month than its key `month` is an error, and its
    entries are not loaded."""
    root = _plan_a(tmp_path)
    log = root / "log" / "clock" / "2026-12.yml"
    log.write_text(log.read_text(encoding="utf-8").replace("month: 2026-12", "month: 2026-11"))
    loaded, issues = _load(root, schemas)
    assert _rules(issues) == [("identifier/month", "log/clock/2026-12.yml", Severity.ERROR)]
    assert not loaded.plan.clock_logs


def test_central_place_holds_its_format(tmp_path: Path, schemas: SchemaSet) -> None:
    """A central place holding another format, and a central format elsewhere, are errors."""
    root = _plan_a(tmp_path)
    team = root / "settings" / "team.yml"
    team.write_text(team.read_text(encoding="utf-8").replace("team@1", "parties@1"))
    _write(root / "notes" / "inbox.yml", "_schema: horai:inbox@1\nentries: [Read]\n")
    loaded, issues = _load(root, schemas)
    assert _rules(issues) == [
        ("schema/type", "settings/team.yml", Severity.ERROR),
        ("placement/central", "notes/inbox.yml", Severity.ERROR),
    ]
    assert not loaded.plan.members and loaded.plan.inbox.entries == (
        "Answer the mail of the editor",
    )


def test_store_of_another_name_is_reported_and_loaded(tmp_path: Path, schemas: SchemaSet) -> None:
    """A store named `_todo.yml` where the configuration names `TODO.yml` is reported, and read."""
    root = _plan_a(tmp_path)
    _write(
        root / "notes" / "_todo.yml",
        "_schema: horai:actions@1\ntasks:\n  read-notes:\n    action: Read the notes\n"
        "    events: [{event: created, 'on': 2026-12-01}]\n",
    )
    loaded, issues = _load(root, schemas)
    assert _rules(issues) == [("identifier/actions-file", "notes/_todo.yml", Severity.ERROR)]
    assert "read-notes" in loaded.plan.tasks


def test_configuration_without_roots_reads_the_root_of_the_plan(
    tmp_path: Path, schemas: SchemaSet
) -> None:
    """Without the key `roots`, plan E loads what `roots: [.]` loads: the store of the vault
    outside its central folder is found, and the other repositories are not read."""
    vault = _plan_e(tmp_path)
    _write(
        vault / "notes" / "TODO.yml",
        "_schema: horai:actions@1\ntasks:\n  vault-note:\n    action: Sort the notes\n"
        "    events: [{event: created, 'on': 2026-12-01}]\n",
    )
    configuration = vault / "horai.yml"
    configuration.write_text("_schema: horai:configuration@1\nplan: planning\n", encoding="utf-8")
    without, without_issues = _load(vault, schemas)
    configuration.write_text(
        "_schema: horai:configuration@1\nplan: planning\nroots: [.]\n", encoding="utf-8"
    )
    dot, dot_issues = _load(vault, schemas)
    assert without_issues == dot_issues == []
    assert without == dot
    assert set(without.plan.tasks) == {"plan-the-week", "vault-note"}
    assert without.origins[(Family.TASK, "vault-note")].path == "notes/TODO.yml"


ANOTHER_PLANNING = (
    "_schema: horai:actions@1\ntasks:\n  week-planning:\n    action: Another planning\n"
    "    events: [{event: created, 'on': 2026-12-01}]\n"
)


def test_duplicate_key_excludes_every_holder(tmp_path: Path, schemas: SchemaSet) -> None:
    """Two loose tasks of one key in two stores: one error on each store, and neither loads."""
    root = _plan_a(tmp_path)
    _write(root / "notes" / "TODO.yml", ANOTHER_PLANNING)
    loaded, issues = _load(root, schemas)
    assert [(issue.rule, issue.path, issue.record) for issue in issues] == [
        ("identifier/duplicate", "plan/TODO.yml", "week-planning"),
        ("identifier/duplicate", "notes/TODO.yml", "week-planning"),
    ]
    assert "week-planning" not in loaded.plan.tasks
    assert (Family.TASK, "week-planning") not in loaded.origins
    assert loaded.excluded == {(Family.TASK, "week-planning")}


def test_duplicate_identifier_of_an_output_excludes_every_holder(
    tmp_path: Path, schemas: SchemaSet
) -> None:
    """Two deliverables of one `id` in two files: one error on each file, and neither loads."""
    root = _plan_a(tmp_path)
    original = root / "plan" / "deliverables" / "horai.yml"
    _write(root / "notes" / "horai-copy.yml", original.read_text(encoding="utf-8"))
    loaded, issues = _load(root, schemas)
    assert [(issue.rule, issue.path, issue.record) for issue in issues] == [
        ("identifier/duplicate", "plan/deliverables/horai.yml", "horai"),
        ("identifier/duplicate", "notes/horai-copy.yml", "horai"),
    ]
    assert set(loaded.plan.deliverables) == {"ctx-geometry", "ctx-geometry-talk"}
    assert loaded.excluded == {(Family.DELIVERABLE, "horai")}


@pytest.mark.parametrize(
    ("path", "content", "expected"),
    [
        (
            "notes/TODO.yml",
            ANOTHER_PLANNING + "    bogus: 1\n",
            {
                ("schema/invalid", "notes/TODO.yml", "week-planning"),
                ("identifier/duplicate", "plan/TODO.yml", "week-planning"),
            },
        ),
        (
            "notes/TODO.yml",
            ANOTHER_PLANNING.replace(
                "'on': 2026-12-01}", "'on': 2026-12-01, at: 2026-02-30T09:00+01:00}"
            ),
            {
                ("file/invalid-value", "notes/TODO.yml", "week-planning"),
                ("identifier/duplicate", "plan/TODO.yml", "week-planning"),
            },
        ),
        (
            "notes/horai-copy.yml",
            "_schema: horai:deliverable@1\nid: horai\ntype: talk\nevents: []\n",
            {
                ("schema/invalid", "notes/horai-copy.yml", ""),
                ("identifier/duplicate", "plan/deliverables/horai.yml", "horai"),
            },
        ),
    ],
    ids=["invalid-entry", "value-not-read", "invalid-output"],
)
def test_invalid_holder_beside_a_valid_record_excludes_both(
    tmp_path: Path,
    schemas: SchemaSet,
    path: str,
    content: str,
    expected: set[tuple[str, str, str]],
) -> None:
    """An invalid entry, an entry whose value cannot be read, or an invalid deliverable that states
    its `id` holds its key: the valid record of that key is excluded as well and draws the
    duplicate, and the invalid holder keeps the issue of its defect."""
    root = _plan_a(tmp_path)
    _write(root / path, content)
    loaded, issues = _load(root, schemas)
    family, key = (
        (Family.DELIVERABLE, "horai")
        if "deliverable" in content
        else (Family.TASK, "week-planning")
    )
    assert {(issue.rule, issue.path, issue.record) for issue in issues} == expected
    assert [issue.rule for issue in issues].count("identifier/duplicate") == 1
    assert (family, key) in loaded.excluded and (family, key) not in loaded.origins
    assert key not in loaded.plan.tasks and key not in loaded.plan.deliverables
    assert not loaded.excluded & loaded.origins.keys()


def test_task_and_wait_of_one_key_are_both_excluded(tmp_path: Path, schemas: SchemaSet) -> None:
    """A wait of the key of a loose task, in another store: one error on each store, and neither
    record loads."""
    root = _plan_a(tmp_path)
    _write(
        root / "notes" / "TODO.yml",
        "_schema: horai:actions@1\nwaits:\n  week-planning:\n    expects: The agenda\n",
    )
    loaded, issues = _load(root, schemas)
    assert [(issue.rule, issue.path, issue.record) for issue in issues] == [
        ("identifier/duplicate", "plan/TODO.yml", "week-planning"),
        ("identifier/duplicate", "notes/TODO.yml", "week-planning"),
    ]
    assert "task in plan/TODO.yml, wait in notes/TODO.yml" in issues[0].message
    assert "week-planning" not in loaded.plan.tasks and "week-planning" not in loaded.plan.waits
    assert loaded.excluded == {(Family.TASK, "week-planning"), (Family.WAIT, "week-planning")}


def test_holders_of_one_key_in_one_file_draw_one_error(tmp_path: Path, schemas: SchemaSet) -> None:
    """A task and a wait of one key in one store: one error on the store, naming both."""
    root = _plan_a(tmp_path)
    _write(
        root / "notes" / "TODO.yml",
        NOTES_STORE + "waits:\n  sort-notes:\n    expects: The notes\n",
    )
    loaded, issues = _load(root, schemas)
    assert [(issue.rule, issue.path, issue.record) for issue in issues] == [
        ("identifier/duplicate", "notes/TODO.yml", "sort-notes")
    ]
    assert loaded.excluded == {(Family.TASK, "sort-notes"), (Family.WAIT, "sort-notes")}


def test_output_to_create_of_the_key_of_a_deliverable_excludes_both(
    tmp_path: Path, schemas: SchemaSet
) -> None:
    """A deliverable `common-schema` and the intermediate output `common-schema` of `write-common`
    exclude each other; the producing task stays loaded."""
    root = _plan_a(tmp_path)
    original = (root / "plan" / "deliverables" / "horai.yml").read_text(encoding="utf-8")
    _write(
        root / "plan" / "deliverables" / "common-schema.yml",
        original.replace("id: horai\n", "id: common-schema\n"),
    )
    loaded, issues = _load(root, schemas)
    assert [(issue.rule, issue.path, issue.record) for issue in issues] == [
        ("identifier/duplicate", "plan/TODO.yml", "common-schema"),
        ("identifier/duplicate", "plan/deliverables/common-schema.yml", "common-schema"),
    ]
    assert loaded.excluded == {
        (Family.INTERMEDIATE_OUTPUT, "common-schema"),
        (Family.DELIVERABLE, "common-schema"),
    }
    assert "write-common" in loaded.plan.work_packages["horai-schemas"].tasks
    assert (Family.TASK, "write-common") in loaded.origins
    assert (Family.INTERMEDIATE_OUTPUT, "common-schema") not in loaded.origins
    assert "common-schema" not in loaded.plan.deliverables
    assert loaded.origins[(Family.INTERMEDIATE_OUTPUT, "conditional-form")].path == "plan/TODO.yml"


def test_keys_of_families_outside_the_targets_stay_apart(
    tmp_path: Path, schemas: SchemaSet
) -> None:
    """A party and a task of one key exclude neither, since a field names a party through its
    map."""
    root = _plan_a(tmp_path)
    _write(
        root / "notes" / "TODO.yml",
        NOTES_STORE.replace("sort-notes", "consortium"),
    )
    loaded, issues = _load(root, schemas)
    assert issues == []
    assert "consortium" in loaded.plan.tasks and "consortium" in loaded.plan.parties


def test_two_suffixes_of_one_name_exclude_both_files(tmp_path: Path, schemas: SchemaSet) -> None:
    """`tool-suite.yml` beside `tool-suite.yaml`: one error on each file, and neither loads."""
    root = _plan_a(tmp_path)
    original = root / "plan" / "assets" / "tool-suite.yml"
    original.with_suffix(".yaml").write_text(original.read_text(encoding="utf-8"))
    loaded, issues = _load(root, schemas)
    assert [(issue.rule, issue.path) for issue in issues] == [
        ("identifier/duplicate", "plan/assets/tool-suite.yaml"),
        ("identifier/duplicate", "plan/assets/tool-suite.yml"),
    ]
    assert not loaded.plan.assets
    assert loaded.excluded == {(Family.ASSET, "tool-suite")}


def test_record_of_exclusions_holds_every_excluded_key(tmp_path: Path, schemas: SchemaSet) -> None:
    """An invalid entry, a value that cannot be read, a duplicate held by a task of a work package,
    and an invalid deliverable that states its `id`: each key is recorded as excluded."""
    root = _plan_a(tmp_path)
    _write(
        root / "notes" / "TODO.yml",
        "_schema: horai:actions@1\ntasks:\n"
        "  bad-task:\n    action: Break it\n    bogus: 1\n"
        "    events: [{event: created, 'on': 2026-12-01}]\n"
        "  write-common:\n    action: Write it twice\n"
        "    events: [{event: created, 'on': 2026-12-01}]\n",
    )
    team = root / "settings" / "team.yml"
    team.write_text(
        team.read_text(encoding="utf-8")
        + "  no-such-day:\n    name: Dated agent\n    joined_at: 2026-02-30T09:00+01:00\n",
        encoding="utf-8",
    )
    _write(
        root / "plan" / "deliverables" / "untitled.yml",
        "_schema: horai:deliverable@1\nid: untitled\ntype: talk\nevents: []\n",
    )
    loaded, issues = _load(root, schemas)
    assert {(issue.rule, issue.path, issue.record) for issue in issues} == {
        ("file/invalid-value", "settings/team.yml", "no-such-day"),
        ("identifier/duplicate", "notes/TODO.yml", "write-common"),
        ("identifier/duplicate", "plan/TODO.yml", "write-common"),
        ("schema/invalid", "notes/TODO.yml", "bad-task"),
        ("schema/invalid", "plan/deliverables/untitled.yml", ""),
    }
    assert loaded.excluded == {
        (Family.TASK, "bad-task"),
        (Family.MEMBER, "no-such-day"),
        (Family.TASK, "write-common"),
        (Family.INTERMEDIATE_OUTPUT, "common-schema"),
        (Family.DELIVERABLE, "untitled"),
    }
    package = loaded.plan.work_packages["horai-schemas"]
    assert "write-common" not in package.tasks and "write-common" not in loaded.plan.tasks
    assert (Family.TASK, "write-common") not in loaded.origins


def test_keys_of_an_excluded_store_are_recorded(tmp_path: Path, schemas: SchemaSet) -> None:
    """An error outside every entry excludes the whole store, and each key that it states,
    the tasks of its work packages included, is recorded as excluded."""
    root = _plan_a(tmp_path)
    _write(
        root / "notes" / "TODO.yml",
        "_schema: horai:actions@1\nbogus: 1\nwork_packages:\n  notes-package:\n"
        "    output: Notes\n    events: [{event: created, 'on': 2026-12-01}]\n"
        "    tasks:\n      sort-notes:\n        action: Sort them\n"
        "        events: [{event: created, 'on': 2026-12-01}]\n",
    )
    loaded, issues = _load(root, schemas)
    assert [(issue.rule, issue.path) for issue in issues] == [("schema/invalid", "notes/TODO.yml")]
    assert loaded.excluded == {(Family.WORK_PACKAGE, "notes-package"), (Family.TASK, "sort-notes")}


# --- Detection of a file by its first key ------------------------------------------------------

NOTES_STORE = (
    "_schema: horai:actions@1\ntasks:\n  sort-notes:\n    action: Sort the notes\n"
    "    events: [{event: created, 'on': 2026-12-01}]\n"
)


@pytest.mark.parametrize(
    "header",
    [
        "# Tasks of the notes\n\n# kept by hand\n---\n",
        "".join(f"# line {number} of a long header {'.' * 60}\n" for number in range(40)),
    ],
    ids=["comments-and-marker", "header-past-2048-characters"],
)
def test_file_whose_first_key_is_schema_is_read(
    tmp_path: Path, schemas: SchemaSet, header: str
) -> None:
    """Blank lines, comment lines and the marker `---` before the first key are skipped, whatever
    the length of the header."""
    root = _plan_a(tmp_path)
    _write(root / "notes" / "TODO.yml", header + NOTES_STORE)
    loaded, issues = _load(root, schemas)
    assert issues == []
    assert loaded.origins[(Family.TASK, "sort-notes")].path == "notes/TODO.yml"


def test_file_whose_first_key_is_another_key_is_skipped(tmp_path: Path, schemas: SchemaSet) -> None:
    """A file whose first key is not `_schema` is skipped, even when `_schema` follows."""
    root = _plan_a(tmp_path)
    _write(root / "notes" / "TODO.yml", "title: Notes\n" + NOTES_STORE)
    loaded, issues = _load(root, schemas)
    assert issues == []
    assert "sort-notes" not in loaded.plan.tasks


# --- Exclusion of an entry alone ---------------------------------------------------------------

VALID_TASK = (
    "  kept-task:\n    action: Keep this task\n    events: [{event: created, 'on': 2026-12-01}]\n"
)


def _store(root: Path, entries: str, top: str = "tasks") -> Path:
    """Write a store of `notes/` whose mapping `top` holds the entries `entries`."""
    return _write(root / "notes" / "TODO.yml", f"_schema: horai:actions@1\n{top}:\n{entries}")


@pytest.mark.parametrize("key", ["bad-task", "Bad_Key"])
def test_invalid_task_is_excluded_alone(tmp_path: Path, schemas: SchemaSet, key: str) -> None:
    """One invalid loose task, under a slug or under a key that is no slug, draws one issue that
    names its key, and the valid task of the same store loads."""
    root = _plan_a(tmp_path)
    invalid = (
        f"  {key}:\n    action: Break this task\n"
        "    events: [{event: created, 'on': 2026-12-01}]\n"
    )
    if key == "bad-task":
        invalid += "    bogus: 1\n"
    _store(root, VALID_TASK + invalid)
    loaded, issues = _load(root, schemas)
    assert [(issue.rule, issue.path, issue.record) for issue in issues] == [
        ("schema/invalid", "notes/TODO.yml", key)
    ]
    assert "kept-task" in loaded.plan.tasks and key not in loaded.plan.tasks
    assert loaded.origins[(Family.TASK, "kept-task")].path == "notes/TODO.yml"


@pytest.mark.parametrize(
    ("fields", "message"),
    [
        (
            "    output: {id: common-schema}\n    creates: {type: schema-file, name: Common}\n",
            "tasks/both: a task with `output` or `creates`; specify at most one",
        ),
        (
            "    output: {id: common-schema, unit: draft}\n",
            "tasks/both/output: a reference to a record; omit the unit",
        ),
    ],
)
def test_violated_negation_is_stated_by_its_description(
    tmp_path: Path, schemas: SchemaSet, fields: str, message: str
) -> None:
    """A violated `not` draws the description of the negated schema, which names the fields."""
    root = _plan_a(tmp_path)
    _store(root, "  both:\n    action: Do both\n" + fields)
    _, issues = _load(root, schemas)
    assert [(issue.rule, issue.record) for issue in issues] == [("schema/invalid", "both")]
    assert message in issues[0].message


def test_invalid_party_leaves_the_other_parties_loaded(tmp_path: Path, schemas: SchemaSet) -> None:
    """A party without its name is excluded alone from the file of the parties."""
    root = _plan_a(tmp_path)
    parties = root / "settings" / "parties.yml"
    parties.write_text(
        parties.read_text(encoding="utf-8") + "  nameless:\n    kind: journal\n", encoding="utf-8"
    )
    loaded, issues = _load(root, schemas)
    assert [(issue.rule, issue.path, issue.record) for issue in issues] == [
        ("schema/invalid", "settings/parties.yml", "nameless")
    ]
    assert set(loaded.plan.parties) == {"supervisor-a", "journal-x", "consortium", "colleague-b"}


def test_value_that_cannot_be_read_excludes_its_entry_alone(
    tmp_path: Path, schemas: SchemaSet
) -> None:
    """A timestamp that the schema admits on a day that the calendar lacks excludes the member that
    holds it, and the other members load."""
    root = _plan_a(tmp_path)
    team = root / "settings" / "team.yml"
    team.write_text(
        team.read_text(encoding="utf-8")
        + "  no-such-day:\n    name: Dated agent\n    joined_at: 2026-02-30T09:00+01:00\n",
        encoding="utf-8",
    )
    loaded, issues = _load(root, schemas)
    assert [(issue.rule, issue.path, issue.record) for issue in issues] == [
        ("file/invalid-value", "settings/team.yml", "no-such-day")
    ]
    assert set(loaded.plan.members) == {"coder", "reviewer"}


def test_invalid_task_of_a_work_package_excludes_its_work_package(
    tmp_path: Path, schemas: SchemaSet
) -> None:
    """A task nested in a work package belongs to the entry of that work package."""
    root = _plan_a(tmp_path)
    package = (
        "  notes-package:\n    output: Notes\n    events: [{event: created, 'on': 2026-12-01}]\n"
        "    tasks:\n      broken-nested:\n        action: Break it\n        bogus: 1\n"
        "        events: [{event: created, 'on': 2026-12-01}]\n"
    )
    _store(root, package, top="work_packages")
    loaded, issues = _load(root, schemas)
    assert [(issue.rule, issue.record) for issue in issues] == [("schema/invalid", "notes-package")]
    assert "notes-package" not in loaded.plan.work_packages
    assert _counts(loaded) == COUNTS_OF_PLAN_A


def test_error_outside_every_entry_excludes_the_whole_file(
    tmp_path: Path, schemas: SchemaSet
) -> None:
    """An unknown key at the top of a store excludes the store, its valid entries included."""
    root = _plan_a(tmp_path)
    path = _store(root, VALID_TASK)
    path.write_text(path.read_text(encoding="utf-8") + "bogus: 1\n", encoding="utf-8")
    loaded, issues = _load(root, schemas)
    assert [(issue.rule, issue.path, issue.record) for issue in issues] == [
        ("schema/invalid", "notes/TODO.yml", "")
    ]
    assert "kept-task" not in loaded.plan.tasks


def _keyed_properties(document: dict[str, Any], common: dict[str, Any]) -> set[str]:
    """Return the top-level properties of a schema that are mappings keyed by identifier."""
    keyed = set()
    for name, schema in document.get("properties", {}).items():
        target = schema
        reference = schema.get("$ref", "")
        if reference.startswith("urn:horai:schema:common:1#/$defs/"):
            target = common["$defs"][reference.rpartition("/")[2]]
        if "propertyNames" in target:
            keyed.add(name)
    return keyed


def test_keyed_mappings_cover_every_keyed_property_of_the_schemas() -> None:
    """Every top-level mapping keyed by identifier in a schema of horai is listed in `KEYED`."""
    folder = files("horai").joinpath("data", "schemas")
    documents = {
        entry.name: load_yaml(entry.read_text(encoding="utf-8"))
        for entry in folder.iterdir()
        if entry.name.endswith(".schema.yml")
    }
    common = documents["common.v1.schema.yml"]
    found = {
        document["properties"]["_schema"]["const"]: keyed
        for name, document in documents.items()
        if name != "common.v1.schema.yml" and (keyed := _keyed_properties(document, common))
    }
    assert found == {schema_id: set(names) for schema_id, names in KEYED.items()}


# --- Events admitted by each kind of output ----------------------------------------------------

ASSET_WITH = "_schema: horai:asset@1\nid: notebook\ntitle: Notebook\ntype: tool\nevents:\n"
DELIVERABLE_WITH = (
    "_schema: horai:deliverable@1\nid: dataset\ntitle: Dataset\ntype: data\n{completes}events:\n"
)
ENDEAVOR_WITH = (
    "_schema: horai:endeavor@1\nid: second-release\ntitle: Second release\n"
    "serves: {{id: horai}}\nacceptance_criteria: [Published]\nevents:\n"
)


@pytest.mark.parametrize(
    ("relative", "content", "valid"),
    [
        ("assets/notebook.yml", ASSET_WITH + "  - {event: committed}\n", False),
        ("assets/notebook.yml", ASSET_WITH + "  - {event: released}\n", True),
        (
            "deliverables/dataset.yml",
            DELIVERABLE_WITH.format(completes="completes: false\n") + "  - {event: completed}\n",
            False,
        ),
        (
            "deliverables/dataset.yml",
            DELIVERABLE_WITH.format(completes="completes: false\n") + "  - {event: released}\n",
            True,
        ),
        (
            "deliverables/dataset.yml",
            DELIVERABLE_WITH.format(completes="acceptance_criteria: [Released]\n")
            + "  - {event: completed}\n",
            True,
        ),
        ("endeavors/second-release.yml", ENDEAVOR_WITH.format() + "  - {event: dropped}\n", False),
        (
            "endeavors/second-release.yml",
            ENDEAVOR_WITH.format() + "  - {event: dropped, reason: superseded}\n",
            True,
        ),
    ],
)
def test_schema_states_the_events_that_each_kind_of_output_admits(
    tmp_path: Path, schemas: SchemaSet, relative: str, content: str, valid: bool
) -> None:
    """An asset and a standing deliverable admit only the five events of a standing output, a
    one-shot deliverable admits `completed`, and an endeavor record dropped states its reason."""
    root = _plan_a(tmp_path)
    _write(root / "plan" / relative, content)
    _, issues = _load(root, schemas)
    expected = [] if valid else [("schema/invalid", f"plan/{relative}", Severity.ERROR)]
    assert _rules(issues) == expected
    assert all("events/0" in issue.message for issue in issues)


# --- Events that each record admits ------------------------------------------------------------


def _common_definition(name: str) -> dict[str, Any]:
    """Return a definition of the schema `common`, as the package ships it."""
    text = files("horai").joinpath("data", "schemas", "common.v1.schema.yml").read_text("utf-8")
    definition: dict[str, Any] = load_yaml(text)["$defs"][name]
    return definition


def _forbidden(name: str, position: int = 0) -> str:
    """Return the description of the negated schema of a rule of `common`, the message by which
    the validator states the rule: of its own `not`, or of the `not` at `position` of its
    `allOf`."""
    definition = _common_definition(name)
    negated = definition["not"] if "not" in definition else definition["allOf"][position]["not"]
    description: str = negated["description"]
    return description


STANDING_ONLY = _forbidden("no_standing_output_event")
RECURRING_ONLY = _forbidden("no_reopening")
DROP_REASON = _forbidden("drop_reason")
FIVE_EVENTS = _forbidden("standing_output_event", 0)
RETIREMENT_REASON = _forbidden("standing_output_event", 1)


def _loose_with(events: list[dict[str, Any]], **task: Any) -> dict[str, Any]:
    return {
        "_schema": "horai:actions@1",
        "tasks": {"t": {"action": "Act", **task, "events": events}},
    }


def _package_with(
    events: list[dict[str, Any]], inner: list[dict[str, Any]] | None = None
) -> dict[str, Any]:
    tasks = {"t": {"action": "Act", "events": inner or []}}
    package = {"output": "Draft", "events": events, "tasks": tasks}
    return {"_schema": "horai:actions@1", "work_packages": {"p": package}}


def _archive_with(events: list[dict[str, Any]]) -> dict[str, Any]:
    return {"_schema": "horai:archive@1", "tasks": {"t": {"action": "Act", "events": events}}}


def _endeavor_with(events: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "_schema": "horai:endeavor@1",
        "id": "e",
        "title": "E",
        "serves": {"id": "horai"},
        "acceptance_criteria": ["Published"],
        "events": events,
    }


def _deliverable_with(events: list[dict[str, Any]], standing: bool) -> dict[str, Any]:
    kind: dict[str, Any] = {"completes": False} if standing else {"acceptance_criteria": ["Done"]}
    return {
        "_schema": "horai:deliverable@1",
        "id": "d",
        "title": "D",
        "type": "t",
        **kind,
        "events": events,
    }


def _asset_with(events: list[dict[str, Any]]) -> dict[str, Any]:
    return {"_schema": "horai:asset@1", "id": "a", "title": "A", "type": "t", "events": events}


RELEASED = [{"event": "released"}]
RETIRED = [{"event": "retired"}]
REOPENED = [{"event": "reopened", "on": "2026-12-28"}]
DROPPED = [{"event": "dropped"}]
PAUSE = [{"event": "paused"}, {"event": "resumed"}]


@pytest.mark.parametrize(
    ("data", "location", "message"),
    [
        # Item 1: a task admits every event but `released` and `retired`.
        (_loose_with(PAUSE), "", ""),
        (_loose_with(RELEASED), "tasks/t/events/0", STANDING_ONLY),
        (_loose_with(RETIRED), "tasks/t/events/0", STANDING_ONLY),
        (_archive_with(RELEASED), "tasks/t/events/0", STANDING_ONLY),
        (_package_with([], RETIRED), "work_packages/p/tasks/t/events/0", STANDING_ONLY),
        # Item 1: `reopened` only on a task that states `recurs`.
        (_loose_with(REOPENED, recurs="week"), "", ""),
        (_loose_with(REOPENED), "tasks/t/events/0", RECURRING_ONLY),
        (_archive_with(REOPENED), "tasks/t/events/0", RECURRING_ONLY),
        (_package_with([], REOPENED), "work_packages/p/tasks/t/events/0", RECURRING_ONLY),
        # Item 2: a work package, an endeavor record and a one-shot deliverable.
        (_package_with(PAUSE), "", ""),
        (_package_with(REOPENED), "work_packages/p/events/0", RECURRING_ONLY),
        (_package_with(RELEASED), "work_packages/p/events/0", STANDING_ONLY),
        (_endeavor_with(PAUSE), "", ""),
        (_endeavor_with(REOPENED), "events/0", RECURRING_ONLY),
        (_endeavor_with(RETIRED), "events/0", STANDING_ONLY),
        (_deliverable_with(PAUSE, standing=False), "", ""),
        (_deliverable_with(REOPENED, standing=False), "events/0", RECURRING_ONLY),
        (_deliverable_with(RELEASED, standing=False), "events/0", STANDING_ONLY),
        # Item 3: a standing output admits five events, and its retirement states its reason.
        (
            _asset_with(
                [*PAUSE, {"event": "released"}, {"event": "retired", "reason": "handed over"}]
            ),
            "",
            "",
        ),
        (_asset_with([{"event": "committed"}]), "events/0", FIVE_EVENTS),
        (_deliverable_with([{"event": "completed"}], standing=True), "events/0", FIVE_EVENTS),
        (_asset_with(RETIRED), "events/0", RETIREMENT_REASON),
        (_deliverable_with(RETIRED, standing=True), "events/0", RETIREMENT_REASON),
        # Item 4: the drop of a work package, an endeavor record and a one-shot deliverable states
        # its reason, by the consequence on the commands `complete` and `drop`.
        (_endeavor_with([{"event": "dropped", "reason": "superseded"}]), "", ""),
        (_deliverable_with([{"event": "dropped", "reason": "superseded"}], standing=False), "", ""),
        (_endeavor_with(DROPPED), "events/0", DROP_REASON),
        (_deliverable_with(DROPPED, standing=False), "events/0", DROP_REASON),
        (_package_with([{"event": "dropped", "reason": "superseded"}]), "", ""),
        (_package_with(DROPPED), "work_packages/p/events/0", DROP_REASON),
        (_loose_with(DROPPED), "", ""),
    ],
)
def test_schema_states_the_events_that_each_record_admits(
    schemas: SchemaSet, data: dict[str, Any], location: str, message: str
) -> None:
    """Each rule on the events passes on an admitted case, and fails on a forbidden one with the
    description of its negated schema, at the event at fault."""
    expected = [f"{location}: {message}"] if message else []
    assert list(schemas.errors(data["_schema"], data)) == expected


def test_each_rule_on_the_events_is_one_definition_of_common() -> None:
    """The records name the rules on the events by reference alone: no schema of a record states
    an event name in an enumeration or a constant."""
    folder = files("horai").joinpath("data", "schemas")
    for name in ("actions", "archive", "asset", "deliverable", "endeavor"):
        text = folder.joinpath(f"{name}.v1.schema.yml").read_text(encoding="utf-8")
        assert "enum:" not in text and "const: dropped" not in text, name


# --- List of the formats not read --------------------------------------------------------------


@pytest.mark.parametrize(
    ("group", "identifiers"),
    [
        (
            "planning",
            "domain-profile agent-settings typical-week iteration planning-log "
            "request-log adjustment-log indicator-log dates decision-log deviation-log",
        ),
        (
            "retired",
            "profile cycle review-log day-log purpose holding milestone question task-list "
            "investment",
        ),
    ],
)
def test_formats_not_read_hold_each_listed_format(group: str, identifiers: str) -> None:
    """Each format of the brief is listed in its group."""
    for name in identifiers.split():
        assert formats_not_read()[f"horai:{name}@1"] == group


def test_no_format_read_by_tracking_is_listed(schemas: SchemaSet) -> None:
    """The list and the formats of `tracking` share no identifier."""
    assert not set(formats_not_read()) & set(schemas.types())
